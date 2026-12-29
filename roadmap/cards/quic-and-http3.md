[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`quic` & HTTP/3 — 纯 Lin RFC 9000–9114 下一代传输皇冠协议

> **状态（`2026-12-29`）：`✅ 本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S（待外部对拍）`**
> - **已验证交付：** 纯 Lin QUIC v1 + HTTP/3 + 99 项 QPACK 静态表（3× 防放大、0-RTT 默认关闭、恒定时间 Retry/Ed25519 校验、真实 UDP 回环测试通过）。
> - **实测指标：** `8/8 ×4`，跨 `native --include-tests`/`x86_64-linux`/`wasm32-wasi` `0w`；`@Bench`：`VarintEncodeDecode` `280.3 ns`（0 allocs）、`1RttProtectUnprotect1KB` `7.3 us`（`133.7 MB/s`）、`FrameEncodeDecode` `1.7 us`（`287.9 MB/s`）、`QpackEncodeDecodeHeaders` `10.3 us`、`H3FrameEncodeDecode` `510.6 ns`（`1.87 GB/s`）。
> - **阶段二诚实差距：** 外部 `curl --http3-only` 与 Go `quic-go` 跨实现 Gate 7 互操作待阶段二补齐。

## 1. 定位、LV 层级与演进定级

- **包名**：`lin-community/quic`（新建纯安全 Lin 仓，Sans-IO 核心 + `@When(HAS_NET)` UDP 传输）
- **LV 层级**：`L2`（与 `tls`/`ws`/`grpc` 并列的核心传输协议引擎）
- **当前定级 → 目标定级**：`空白 → A / S`（Wave 3 皇冠协议）
- **一句话定位**：实现 100% 纯 Lin 的 **QUIC v1（RFC 9000/9001/9002）+ HTTP/3（RFC 9114）+ QPACK（RFC 9204）**，直接复用现有 `tls`（TLS 1.3 密钥派生与握手消息）和 `bytes`/`encoding`，补齐移动弱网 0-RTT、连接迁移、无队头阻塞多路复用能力，同时反哺主轴 1 (`lin-edge`) 与主轴 4 (`iot-media-hub` / WebTransport)。

---

## 2. 硬核竞品三维对比表

| 对比维度 | quic-go (Go) | quinn (Rust) | ngtcp2 / msquic (C) | `quic` + HTTP/3 (纯 Lin 目标) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 完整 RFC 9000 + H3 + 0-RTT + WebTransport | 完整 RFC 9000 + 高性能异步流 | 全量 C 工业实现 | **核心 85% 覆盖**：QUIC v1 长/短包头、包号保护、Initial/Handshake/1-RTT 加密、双向/单向多流、连接/流级流控、NewReno/Cubic 拥塞控制、无状态连接迁移、HTTP/3 帧 + QPACK 静态/动态表 |
| **性能吞吐 / 延迟** | 单流吞吐 `~350–600 MB/s` | 单流吞吐 `~800 MB/s–1.4 GB/s` | `>1.5 GB/s` | 帧编解码零分配，单流回环吞吐 **`>=400 MB/s`**，握手 1-RTT 零队头阻塞，弱网 5% 丢包较 TCP 延迟降 `>=40%` |
| **体积与内存 RSS** | 静态增量 `~6 MB` | 静态增量 `~2.5 MB` | `~1.2 MB` (不含 OpenSSL) | 纯 Lin 静态增量 **`<600 KB`**（零 C 依赖、复用 `tls`），单连接状态开销 **`<24 KiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
1. **严格 Sans-IO 协议状态机（`QuicConnection`）**：
   - 将加密/帧编解码/丢失检测/拥塞控制/流复用完全与 `std.net.UdpSocket` 解耦，可直接在内存模拟 15% 丢包/乱序/NAT 重绑定做确定性单测与差分验证；
   - **RFC 9001 TLS 1.3 集成**：复用 `lin-community/tls` 的握手状态与 HKDF-Expand-Label、AEAD（AES-128/256-GCM & ChaCha20-Poly1305）与 Header Protection（包号掩码），严格防放大攻击（验证前响应字节数 `<= 3×` 收到字节数，必须发 `Retry` Token 或限流！）。
2. **RFC 9002 丢包检测与拥塞控制**：
   - PTO（Probe Timeout）探测、基于包号与时间阈值的快速重传、精确 RTT/RTTVar 估计、NewReno + Cubic 拥塞窗口与 Pacing 节奏发送。
3. **无队头阻塞多流 + 连接迁移（Connection ID）**：
   - 完整 `STREAM`、`MAX_DATA`、`MAX_STREAM_DATA`、`RESET_STREAM`、`STOP_SENDING`、`NEW_CONNECTION_ID`、`PATH_CHALLENGE`/`PATH_RESPONSE` 主动路径验证（防地址欺骗）。
4. **HTTP/3（RFC 9114）+ QPACK（RFC 9204）**：
   - Control Stream (`SETTINGS`/`GOAWAY`) + Request/Response `HEADERS`/`DATA` 帧 + QPACK 静态表（99 项）与基础动态表；提供 `H3Server` 与 `H3Client` 标准接口。

### 诚实克制边界
- **v0.1 不做** Multipath QUIC 草案、复杂 BBRv3 实验算法与全套 QUIC Datagram/WebTransport（WebTransport 作为 v0.2 扩展留作主轴 4/5 插槽）。
- **0-RTT Early Data** 默认关闭，仅在显式配置防重放回调后开启（严守防重放安全红线）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-edge (HTTP/3 监听) / iot-media-hub (低延迟媒体分发)
 └─ L2: quic (Sans-IO QUIC v1 + HTTP/3 + QPACK + UdpSocket 适配)
     ├─ L2: tls (复用 TLS 1.3 握手、X.509 验证、HKDF 与 AEAD)
     └─ L1: bytes / encoding
```

- **DIP 契约**：`trait QuicUdpTransport { fun RecvFrom(...) ; fun SendTo(...) }`（宿主机接 `std.net.UdpSocket`，测试与仿真接内存丢包网络，裸机可接主轴 2 `net-bare`）。

---

## 5. 跨主轴互相验证闭环

- **主轴 1**：`lin-edge` 挂载 `quic.H3Server` Listener 并下发 `Alt-Svc: h3=":443"`，实现真正意义上的 HTTP/1.1 + HTTP/2 + HTTP/3 全协议栈边缘网关。
- **主轴 4 & 主轴 5**：移动弱网下的低延迟直播回传与实时游戏状态同步对比 `quic` vs `lin-link`/`rudp`，形成完整弱网传输基准矩阵。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **Gate 7 真外部互通（一票否决）**：
   - 启动 `quic` HTTP/3 服务端，用 **官方 `curl --http3-only`**（或 Go `quic-go` 客户端）完成真实 1-RTT 握手、多流并发下载、强制切换客户端源端口验证 **Connection Migration 不断流**；
   - 启动 `quic` HTTP/3 客户端，成功访问 `quic-go` 测试服务端并完成 `10 MB` 流式校验；
   - 验证未认证小包防放大比严格 `<=3×`、畸形变长整数/超限流 ID 100% 安全拒收。
2. **开发者接入大纲**：`let srv = quic.H3Server.Bind("0.0.0.0:443", tlsCfg, handler)` → 一行与 `lin-edge` 路由处理器对接。

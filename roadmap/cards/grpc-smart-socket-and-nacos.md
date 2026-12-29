[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`grpc` + `smart-socket` + `nacos`（高性能 RPC 与注册中心铁三角）

> **状态（`2026-12-29`）：`✅ 本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：** `nacos` 已本地升级达 A（`15/15 ×4`，跨 `native`/`x86_64-linux` `0w`），配合 `tls`（`A→S`，`54/54 ×4`，RFC 8446 TLS 1.3 mTLS + `X25519MLKEM768`）与 `service-kit` v0.1.0（`5/5 ×4`）打通发现与治理解耦。
> - **阶段二诚实差距：** 待在真实官方 Nacos 2.x Server（`8848`+`9848`）与 `grpc-go`/`grpcurl` 容器上完成 Gate 7 实网长连推送与 BidiStream 对拍。

## 1. 定位、LV 层级与演进定级

- **覆盖仓库**：
  - `smart-socket`（`L2`，`5,270L`）：`A → S`
  - `grpc`（`L2`，`7,460L`）：`A → S`
  - `nacos`（`L3`，当前 `B`）：`B → S`
- **一句话定位**：补齐 `smart-socket` 原生 `tls`/`tlcp` 加密传输、打通 `grpc` 全双工 BidiStream + 客户端 LB 与连接复用、彻底把 `nacos` 从旧 HTTP v1 升级到 **Nacos 2.x gRPC 9848 长连接推送 + 自动保活 + 配置监听**，三者联合构成 Lin 云原生东西向通信骨干。

---

## 2. 硬核竞品三维对比表

| 对比维度 | Netty / gRPC-Go / Nacos-Go SDK | Tokio + Tonic (Rust) | `smart-socket` + `grpc` + `nacos` (Lin 目标) |
| :--- | :--- | :--- | :--- |
| **功能覆盖** | 全量 HTTP/2 4 种流、mTLS、gRPC 9848 长连推送、配置热更新 | 全量 HTTP/2 4 种流、TLS、Tower LB | **100% 补齐**：`smart-socket` TCP/UDP+TLS 1.3/TLCP；`grpc` Unary/Server/Client/**BidiStream** + mTLS + 客户端 LB；`nacos` 2.x **gRPC 9848** 注册/订阅/推送/心跳 + 配置监听 |
| **性能吞吐 / 延迟** | gRPC-Go 单核 `~70–110k Unary RPS`；`p99 ~1.2 ms` | Tonic 单核 `~120–180k RPS`；`p99 ~0.6 ms` | `smart-socket` 回环 `>=350k msg/s`；`grpc` Unary `>=80k RPS` (`p99 <1.5 ms`)；`nacos` 变更推送端到端 `<50 ms` |
| **体积与内存 RSS** | Go 客户端+服务端 `~20 MB` / RSS `35 MiB` | `~10 MB` / RSS `15 MiB` | 单二进制 **`2.0–3.5 MB`** / Idle **`<8 MiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
- **`smart-socket` (`A → S`)**：
  - 统一 `TransportConn` 抽象，原生集成 `lin-community/tls`（TLS 1.3 + mTLS）与 `lin-community/tlcp`（国密双证书），支持单端口 SNI 路由与平滑证书热更新；
  - 完善背压高/低水位线与零拷贝分片读写缓冲。
- **`grpc` (`A → S`)**：
  - 补齐**全双工 `BidiStream`**（独立读/写帧并发协程 + HTTP/2 流级与连接级 `WINDOW_UPDATE` 背压）；
  - 集成 `service-kit` 的 `LoadBalancer` 与 `Middleware`（支持多后端连接池、Deadline `grpc-timeout` 自动取消、`grpc-encoding: gzip` 压缩）；
  - 解除对阻塞态 `protobuf` （上游已知编译阻塞） 的强耦合：核心传输接受任意 `service_kit.Codec`（支持手写/代码生成 Protobuf wire 或 JSON/CBOR）。
- **`nacos` (`B → S`)**：
  - 完整实现 **Nacos 2.x gRPC 9848 协议**（`ConnectionSetupRequest`、`HealthCheckRequest` 后台自动保活断线重连、`InstanceRequest` 临时实例注册、`SubscribeServiceRequest` 服务端主动 `NotifySubscriberRequest` 实时推送、`ConfigBatchListenRequest` 配置变更推送）；
  - 保留 Nacos HTTP v2/v1 鉴权（AccessToken 自动续签）与命名空间/分组隔离；
  - 直接实现 `service-kit.Registry` 与 `config.Source` Trait。

### 诚实克制边界
- `grpc` **不做** HTTP/2 服务端推送（RFC 9113 已废弃）与老旧 gRPC-Web 文本代理（由 `lin-edge` 网关层按需转译）。
- `nacos` **不做** Nacos 服务端 Raft 集群实现（仅做全能客户端 SDK，服务端可用官方 Nacos 2.x 或 `etcd`）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-edge / 业务微服务集群
 └─ L3: nacos (实现 service_kit.Registry + config.Source)
     └─ L2: service-kit / grpc (HTTP/2 + HPACK + 4种流) / smart-socket (TCP/UDP + TLS/TLCP)
         ├─ L2: tls / tlcp
         └─ L1: bytes / encoding / gzip / resilience
```

- **关键 DIP 契约**：
  - `smart_socket.Transport` 对 `tls.TlsStream` / `tlcp.TlcpStream` 透明封装；
  - `grpc.Client` 注入 `service_kit.LoadBalancer` 与 `List[service_kit.Middleware]`；
  - `nacos.Client` 实现 `service_kit.Registry`（零改造替换 `etcd`）。

---

## 5. 跨主轴互相验证闭环

- **主轴 1 内部**：`lin-edge v0.2` 通过 `nacos`/`etcd` 动态热更新上游池，并通过 `smart-socket` 统一承载 TLS/TLCP 连接；`otel` 通过 `grpc` 发送真实 OTLP/gRPC 遥测数据。
- **主轴 3/4**：`smart-mqtt` 与 `iot-media-hub` 共享 `smart-socket` 的 TLS/TLCP 传输与背压控制。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **真外部互通（Gate 7 核心）**：
   - `grpc` 客户端与官方 **Go `grpc-go` / `grpcurl`** 互测 Unary + ServerStream + ClientStream + **BidiStream** + mTLS + gzip；
   - `nacos` 客户端直连官方 **Nacos 2.x Server (`8848` + `9848`)** 实测：注册临时实例 → 断网重连自动恢复注册 → 修改配置 `<100 ms` gRPC 推送回调。
2. **四档差分 + 竞态**：`none`/`size`/`speed`/`--race` 全绿（重点测 BidiStream 双向并发读写与断流清理零泄漏）。
3. **开发者接入大纲**：
   - 服务端：`grpc.BindTls(addr, tlsCfg)` → `RegisterBidiStream("/pkg.Svc/Chat", handler)` → `nacos.Register(...)`；
   - 客户端：`grpc.DialWithRegistry("nacos:///order-svc", lb, [otelMw, retryMw])`。

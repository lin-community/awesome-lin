[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`lin-edge` v0.2 — 补齐真 TLS/TLCP 终结、HTTP/2、WS 与流式代理

> **状态（`2026-12-29`）：`✅ 本地已达 A（v0.2.0，待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：** 已完成无环 DAG 模块化；支持 CLI TLS 1.3 + mTLS 失败关闭参数（`--tls-listen`/`--tls-cert`/`--tls-key`/`--tls-client-ca`/`--tls-require-client-cert`）、防伪造 `x-tls-client-cn`、热换证书、WS/gRPC 5B/流式 2 MiB 代理、Nacos/etcd 发现与 OTel W3C `traceparent`。
> - **实测指标：** 剥离二进制 `3.8 MiB`（`cmd/lin-edge` 含 CLI TLS），空闲 RSS `3.98 MiB` / 压测后 `18.19 MiB`；`13/13 ×4`，跨 `native`/`cmd/lin-edge`/`x86_64-linux` `0w`；`ab -n 3000 -c 16 -k` `/healthz` `50,283.26 req/s`（P99 `2 ms`）、`/fn/hello` `44,924.98 req/s`（P99 `4 ms`）。
> - **阶段二诚实差距：** `EdgeTlcpServer` 与外部 Nacos/etcd 进程尚未离线联调；gRPC 代理当前为 HTTP/1.1 + 5B 帧 + chunked trailers（H2 多路复用待 v0.3）。

## 1. 定位、LV 层级与演进定级

- **包名**：`lin-community/lin-edge`（现有 `4,191L` 非测试代码）
- **LV 层级**：`L4`（边缘网关 / 反向代理 / 2 级 CDN 旗舰）
- **当前定级 → 目标定级**：`B · 半成品 → S · 很强`
- **一句话定位**：彻底消除 v0.1「仅明文 HTTP/1.1 + 全量缓冲」的致命半成品短板，在保留 2 级缓存/Singleflight/三压缩/SSRF 防护/WAF/`lin-fn` 优势之上，接入**真 TLS 1.3 + 国密 TLCP 终结、HTTP/2、WebSocket 代理、大文件零缓冲流式透传与 `nacos`/`etcd` 动态上游发现**。

---

## 2. 硬核竞品三维对比表

| 对比维度 | Nginx (C) | Caddy (Go) | Pingora (Rust) | `lin-edge` v0.2 (纯 Lin 目标) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 极全（C 模块生态庞大） | 自动 HTTPS + H2/H3 + 反向代理 + 极简配置 | 高性能可编程代理骨架 | **对标 Caddy 85% 核心场景**：真 TLS 1.3/TLCP SNI 终结 + ACME 自动续期 + HTTP/1.1 & **HTTP/2** + **WebSocket 双向代理** + 流式透传 + 2 级 CDN/Singleflight + 限流/SSRF/安全头 + `loom-ui` 运维大盘 |
| **性能吞吐 / 延迟** | 单核反代 `~50–80k RPS` | 单核 `~30–50k RPS` | 单核 `~90–120k RPS` | 单核反代 **`>=45k RPS`**；静态命中 2 级缓存 **`>=120k RPS`**；代理额外延迟 `p99 <1.0 ms` |
| **体积与内存 RSS** | `~1.5 MB`（依赖 OpenSSL/PCRE） | `~42 MB` / Idle `25–40 MiB` | `~18 MB` / Idle `20 MiB` | 静态 ELF64 **`2.5–3.8 MB`**（零 OpenSSL）；Idle RSS **`<12 MiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（打通 `B → S` 的 5 块必补拼图）
1. **真 TLS 1.3 & 国密 TLCP 套接字终结**：
   - 将 `acme_tls.lin` 与 `lin-community/tls` (`TlsServer`) 及 `lin-community/tlcp` (`TlcpServer`) 真实接线；
   - 支持 **SNI 多域名证书热切换**（原子替换 `CertManager`，在途连接无中断）与后台 `acme` HTTP-01 自动续期循环；
   - 客户端连接同时支持 HTTP→HTTPS `308` 强制跳转与 HSTS。
2. **HTTP/2 终结与 gRPC 代理**：
   - 复用 `grpc` 中已验证的 HTTP/2 帧/HPACK/流控核心（抽离或共用），支持 ALPN `h2` 协商与前端 H2 → 后端 H1.1/H2 转换，直接透传 `grpc` 流量。
3. **WebSocket 双向全双工代理**：
   - 复用 `ws` 识别 `Upgrade: websocket`，建立客户端↔上游双工拷贝协程，透传 Close/Ping/Pong 帧并支持连接超时与最大并发连接配额（直接服务 `lin-bastion` WebSSH 与 `socket-io`）。
4. **大文件零缓冲流式转发与 `Range` 切片**：
   - 超过阈值（如 `256 KiB`）的请求/响应体禁止整包读入 `List[U8]`，切换为固定 `32 KiB` 环形块流式拷贝（Chunked / Content-Length），确保上传下载 `1 GB` 文件 RSS 增幅 `<8 MiB`。
5. **动态上游发现 + 网关侧 LB**：
   - 复用 `service-kit` 的 `EndpointPicker`（WRR / P2C / 一致性哈希）+ 可选订阅 `nacos`/`etcd` 自动刷新上游池 + 主动健康探活。

### 诚实克制边界
- **不做** Nginx 庞杂的 LuaJIT/njs 兼容层（保留自研安全沙箱 `lin-fn` 规则脚本）。
- **不做** Mail/POP3/IMAP 代理与动态 C `.so` 模块加载。
- **HTTP/3 (QUIC)** 留待 [quic-and-http3.md](quic-and-http3.md) 达 `A` 后以可插拔 Listener 挂入。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-edge v0.2
 ├─ L3: acme / prometheus / otel / chart / nacos / etcd
 ├─ L2: service-kit (EndpointPicker/Registry Trait) / loom-ui / smart-socket + tls + tlcp + ws + grpc (H2 帧核) / storage-kit (L2 缓存)
 └─ L1: bytes / gzip / brotli / zstd-pure / toml / resilience / ip-trie (SSRF/CIDR 拦截)
```

---

## 5. 跨主轴互相验证闭环

- **主轴 1**：作为 `lin-s3`、`lin-bastion`、微服务集群的统一 HTTPS/TLCP 入口网关。
- **主轴 4**：作为 `iot-media-hub` 的 HTTP-FLV / LL-HLS 边缘 CDN 节点，压测大流长连接零缓冲转发与 Singleflight 回源合并。
- **主轴 5/6**：通过 `lin-edge` 的压缩与 `Range` 分发游戏资产包与 `loom` 前端静态站点。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **Gate 7 真工具大考（必须全过）**：
   - 真 **`curl --http2 --cacert ca.pem https://127.0.0.1:8443/...`** 验 TLS 1.3 + ALPN `h2` + SNI 热换证书零丢包；
   - 真 **国密客户端 / `tlcp` 客户端** 验双证书国密握手；
   - 真 **`node` `WebSocket` 客户端** 经 `lin-edge` 代理直连后端 `ws` 服务端收发 10,000 帧零丢失；
   - 流式转发 `200 MB` 大文件验 Peak RSS `<30 MiB`；`wrk`/`hey` 实报反代与缓存命中 RPS。
2. **开发者接入大纲**：通过单份 `edge.toml` 声明 `[tls]`、`[[upstreams]]`（静态或 `nacos://`）、`[[routes]]`（反代/WS/静态/缓存/限流），单命令 `./lin-edge --config edge.toml` 启动。

[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md)

# 主轴 1：微服务 · 云原生 · 分布式存储

> **定位**：打造对标 Go-Zero / Kratos / Spring Cloud + Nginx/Caddy + RustFS/MinIO + SQLite/PG + Redis + JumpServer 的纯 Lin 云原生基础设施矩阵。单二进制、低 RSS、零 GC 抖动、原生 TLS 1.3 + 国密 TLCP 双合规。

---

## 1. 现状诊断与核心差距（说真话）

基于当前全生态生产就绪度体检，主轴 1 已有强底盘（`ws`/`smux`/`raft`/`erasure`/`mysql`/`prometheus`/`config`/`auth-extra` 为 `S`；`tls`/`tlcp`/`grpc`/`smart-socket`/`lindb`/`lin-redis`/`postgres`/`redis`/`etcd`/`otel`/`s3` 为 `A`），但距离「企业直接拿来建微服务集群」仍有 **5 个硬缺口**：

1. **缺统一的微服务治理胶水层（`service-kit`）**：注册发现、客户端负载均衡、熔断限流、链路透传目前散落在各仓，开发者无法像 Go-Zero/Kratos 那样 30 行拉起规范微服务。
2. **网关与堡垒机未打通真 TLS 终结与完整代理面**：`lin-edge`(`B`) 仅明文 HTTP/1.1，缺真 TLS/TLCP 终结、HTTP/2、WebSocket 与流式零缓冲；`lin-bastion`(`B`) 缺真 HTTPS 与 WebSocket→目标主机 SSH TCP 代理闭环。
3. **缺对标 RustFS / MinIO 的分布式对象存储服务端（`lin-s3`）**：当前仅有 `s3` 客户端（且缺 Multipart），整个生态的录像、文档、模型、备份、静态资源都缺自托管对象存储底座。
4. **核心中间件仍有 7 个 `B` 档半成品**：`nacos`(缺 gRPC 9848 与自动保活)、`kafka`(缺 SASL/CG/压缩)、`mongo`(缺 TLS/副本集)、`k8s`(缺流式 Watch/mTLS)、`db`/`orm`(缺连接池与关联预加载)、`webauthn`(受 `msgpack` 牵连需独立 `cbor`)。
5. **两大单机数据旗舰尚缺高阶生产项**：`lindb`(`A`) 缺 PG TLS / `ALTER TABLE` / 外键 / 窗口函数 / 并发写；`lin-redis`(`A`) 缺 TLS / 主从复制 (`PSYNC`) / Streams / 阻塞队列。

---

## 2. 架构设计：正面厘清两大负载均衡与全链路协同

### 2.1 网关侧 LB（`lin-edge`） vs 客户端 LB（`service-kit` + `grpc`）

许多生态混淆两层负载，导致南北向与东西向职责不清。Lin 生态明确分工、共用健康检查与权重算法：

| 维度 | 网关侧负载均衡（南北向：`lin-edge`） | 客户端负载均衡（东西向：`service-kit` + `grpc`） |
| :--- | :--- | :--- |
| **部署位置** | 集群入口边缘节点（单二进制进程） | 嵌入每个微服务调用方进程内（零额外一跳） |
| **协议覆盖** | HTTP/1.1、HTTPS (TLS 1.3 / TLCP)、HTTP/2、HTTP/3 (QUIC)、WebSocket、gRPC 透传 | gRPC (HTTP/2)、内部 HTTP、自定义 `smart-socket` RPC |
| **发现源** | 静态 TOML + 动态订阅 `nacos`/`etcd` 上游池 | 通过 `service-kit.Registry` Trait 动态订阅 `nacos` / `etcd` / DNS |
| **核心策略** | WRR、P2C (Power of Two Choices)、一致性哈希（粘性会话/CDN 缓存亲和）、主动+被动健康摘除 | P2C + EWMA 延迟感知、熔断慢启动、区域亲和 (Zone-Aware)、基于 `resilience` 的重试预算 |
| **共享底座** | 复用 `service-kit` 导出的无状态 `EndpointPicker` 算法，保证东西/南北算法一致且零重复代码 | 直接调用 `EndpointPicker` + `otel` Span 注入 |

### 2.2 统一服务发现（`nacos` + `etcd` 双引擎）与全链路观测/零信任闭环

```mermaid
flowchart LR
    Client["外部客户端 / aws-cli / psql / redis-cli / 浏览器"]
    Edge["lin-edge v0.2 (TLS/TLCP + H2/H3 + WS + WAF + CDN)"]
    SvcA["业务微服务 A (grove + service-kit)"]
    SvcB["业务微服务 B (grpc + smart-socket + service-kit)"]
    Disc["服务发现: nacos (gRPC 9848) / etcd (Lease+Watch)"]
    S3["lin-s3 (对标 RustFS/MinIO · 纠删码 + loom-ui Console)"]
    DB["lindb v0.2 / postgres / mysql"]
    Cache["lin-redis v0.2 / redis"]
    Bastion["lin-bastion v0.2 (HTTPS + WebSSH代理 + 零知识远控)"]
    Obs["otel (W3C Trace + OTLP/gRPC) + prometheus"]
    Auth["auth-extra (2FA) + webauthn (Passkey/cbor) + oauth2 + jwt"]

    Client --> Edge
    Edge --> SvcA
    Edge --> S3
    SvcA <-->|"客户端 LB + mTLS + W3C Trace"| SvcB
    Edge -.-> Disc
    SvcA -.-> Disc
    SvcB -.-> Disc
    SvcA --> DB
    SvcA --> Cache
    SvcB --> S3
    SvcA --> Obs
    SvcB --> Obs
    Edge --> Auth
    Bastion --> Auth
    Bastion --> DB
```

---

## 3. 核心系统演进与深度设计卡索引

| 子域 | 对应深度设计卡 | 核心攻关点 |
| :--- | :--- | :--- |
| **微服务治理 & LB** | [service-kit-and-lb.md](cards/service-kit-and-lb.md) | 5 大 Trait (`Registry`/`LoadBalancer`/`Middleware`/`Codec`/`HealthProbe`) + P2C/EWMA + 优雅停机 |
| **RPC & 服务发现** | [grpc-smart-socket-and-nacos.md](cards/grpc-smart-socket-and-nacos.md) | `smart-socket` 原生 `tls`/`tlcp`、`grpc` BidiStream + 客户端 LB、`nacos` gRPC 9848 + 心跳保活 |
| **分布式对象存储** | [lin-s3-rustfs-minio.md](cards/lin-s3-rustfs-minio.md) | 对标 RustFS/MinIO：S3 核心 + Multipart + `erasure` 纠删码 Bit-rot 自愈 + `loom-ui` Web Console + IAM + Webhook |
| **边缘网关 v0.2** | [lin-edge-v02.md](cards/lin-edge-v02.md) | 接入 `tls`/`tlcp` 真 TLS 终结、HTTP/2、WebSocket 代理、流式零缓冲转发、ACME 自动续期守护 |
| **数据库与缓存 v0.2** | [lindb-and-lin-redis-v02.md](cards/lindb-and-lin-redis-v02.md) | `lindb` PG TLS + DDL/FK/窗口/CTE/细粒度锁；`lin-redis` TLS + 主从复制 + Streams + `BLPOP` + ACL |
| **零信任堡垒机 v0.2** | [lin-bastion-v02.md](cards/lin-bastion-v02.md) | 真 HTTPS + WebSocket↔目标 SSH TCP 代理 + SFTP 通道 + 桌面真录屏/输入注入 |
| **认证/观测/CBOR** | [auth-otel-cbor-stack.md](cards/auth-otel-cbor-stack.md) | `otel` OTLP/gRPC + Logs、独立 L1 `cbor` 解绑 `webauthn`、2FA/Passkey/OIDC 一站式打通 |
| **下一代传输协议** | [quic-and-http3.md](cards/quic-and-http3.md) | 纯 Lin RFC 9000–9114 `quic` + HTTP/3（QPACK/0-RTT/连接迁移），反哺 `lin-edge` 与主轴 4 |
| **中间件 B→A 批升** | [middleware-b-to-a-batch.md](cards/middleware-b-to-a-batch.md) | `kafka`/`mongo`/`k8s`/`s3`/`llm`/`agent`/`git`/`db`/`orm` 批量补齐生产短板 |
| **全栈 Web 框架** | [lin-on-rails-framework.md](cards/lin-on-rails-framework.md) | `lin-rails`（AI-Native 纵向切片 + `@Embed` 滚动迁移 + 双模视图 + `starter`/`pro`/`gov-pqc` + 9 大护栏） |

---

## 4. 开发者全栈接入指南大纲（对标 Spring Cloud / Go-Zero / Kratos）

在 Wave 2 收官时同步发布《Lin 云原生微服务全栈开发手册》，覆盖 6 章零踩坑实战路径：

1. **10 分钟脚手架 (`create-lin --template microservice`)**：目录规范（`cmd/` + `src/service/` + `src/repo/` + `config.toml`）、强类型配置热重载（`config`）、依赖注入与优雅停机钩子。
2. **契约与通信层**：对外 REST/SSE（`grove`）与对内高性能 RPC（`grpc` + `smart-socket` + `service-kit` Middleware 链：超时/熔断/限流/重试预算）。
3. **服务发现与双向安全**：一键切换 `nacos`（gRPC 9848）或 `etcd`（Lease+Watch），开启 `tls` mTLS / 国密 `tlcp` 与 `auth-extra`+`jwt`+`webauthn` 零信任鉴权。
4. **数据与对象存储**：`db` 连接池 + `sql-builder`/`orm` 接入 `lindb`/`postgres`/`mysql`；缓存与分布式锁接入 `lin-redis`；大文件/导出件流式直传 `lin-s3`（预签名 URL + Multipart）。
5. **可观测性三支柱**：`otel` 自动注入 `traceparent` 跨 HTTP/gRPC/MQ 透传 + `prometheus` `/metrics` 暴露 + 结构化脱敏日志 + `lin-edge` 网关仪表盘联动。
6. **单二进制部署与 MicroVM 隔离**：`--no-libc --opt speed --strip` 生成 `<3 MB` 静态 ELF64，一键部署至 `k8s` 或主轴 2 的 `lin-vmm`/`lin-ctr` 沙箱。

---

## 5. L4 → L3 → L2 → L1 分层依赖矩阵

| LV 层级 | 核心库与系统 | 向下依赖（严格单向） |
| :---: | :--- | :--- |
| **L4（旗舰与系统）** | `lin-edge`, `lin-s3`, `lindb`, `lin-redis`, `lin-bastion`, `grove` | `nacos`, `etcd`, `otel`, `prometheus`, `chart`, `xlsx`, `lin-link`, `service-kit`, `grpc`, `loom-ui`, `storage-kit`, `tls`, `tlcp`, `ws`, `quic`, `erasure` |
| **L3（治理与协议中间件）** | `nacos`, `etcd`, `kafka`, `mongo`, `k8s`, `s3`, `postgres`, `mysql`, `redis`, `nats`, `amqp`, `otel`, `prometheus`, `jwt`, `oauth2`, `webauthn`, `auth-extra`, `acme`, `ssh`, `lin-link`, `config`, `migrate`, `job-queue`, `webhook` | `service-kit`, `grpc`, `smart-socket`, `tls`, `tlcp`, `ws`, `db`, `sql-builder`, `raft`, `storage-kit`, `erasure`, `resilience`, `cache`, `cbor`, `asn1`, `rsa`, `argon2` |
| **L2（引擎与传输核）** | `service-kit`, `smart-socket`, `tls`, `tlcp`, `grpc`, `ws`, `smux`, `quic`, `storage-kit`, `raft`, `db`, `orm`, `sql-builder`, `kv`, `loom-ui`, `vt100` | `bytes`, `encoding`, `erasure`, `resilience`, `gzip`/`lz4`/`brotli`/`zstd-pure`, `toml`, `yaml`, `url`, `router`, `ip-trie`, `gm`, `pqc`, `hpke`, `blake3` |
| **L1（零依赖基础算法）** | `bytes`, `encoding`, `erasure`, `cbor`, `toml`, `yaml`, `url`, `router`, `resilience`, `cache`, `argon2`, `blake3`, `gm`, `rsa`, `asn1`, `ip-trie`, `gzip`/`lz4`/`brotli`/`zstd-pure` | 仅 `std` / `core` |

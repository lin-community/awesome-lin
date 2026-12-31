<div align="center">

# Lin 生态路线图

对齐 [README.zh-CN.md](README.zh-CN.md) 全部 **12 个标准行业领域**，整理 Lin 社区生态的自下而上分层现状与**客观待补能力清单**。

[English](ROADMAP.md) | 简体中文 | [生态清单](README.zh-CN.md) | [包索引](https://linlang-dev.github.io/packages/) | [贡献指南](CONTRIBUTING.md)

</div>

> **收录原则（与 [README.zh-CN.md](README.zh-CN.md) 一致）：**
> **「待补能力」**仅用**行业通用专业术语**列出客观缺失的能力，不预占未建仓项目名，也不混入独立操作系统发行版规划；待对应库或工具开发完成并发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，再将实际仓库名移入「已有」。

## 路线图总览

依赖严格单向向下（`L4 → L3 → L2 → L1 → L0`），纯 Lin 底座与 FFI 及上层应用解耦。

```text
          ┌───────────────────────────────────────────────────────────────────────┐
          │                   L4 · FFI 绑定 · 独立服务 · 工具链                   │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │     原生 FFI 绑定     │    独立服务与 CLI     │    开发工具与 IDE     │
          │   GPU / 窗口 / 音频   │    代理 / DB / S3     │   脚手架 / 安全审计   │
          │    数据库 / 虚拟化    │  缓存 / 归档 / 沙盒   │   LSP / 编辑器插件    │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │                    L3 · 领域协议与中间件（纯 Lin）                    │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │   数据 · 云 · 消息    │   安全 · Web · 文档   │   工业 · 物联 · AI    │
          │   SQL / Redis / S3    │  JWT / OAuth2 / RBAC  │    Modbus / OPC-UA    │
          │  Kafka / K8s / OTel   │   OpenAPI / Office    │   LLM / MCP / Agent   │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │                   L2 · 核心引擎与统一抽象（纯 Lin）                   │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │     传输与存储核      │    图形与音视频核     │    裸机与多端桥接     │
          │   HTTP / TLS / QUIC   │    2D / 3D / 字体     │   RTOS / VMM / 裸机   │
          │    gRPC / ORM / KV    │   GUI / 音频 / 视频   │   Web / 移动端桥接    │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │          L1 · 基础原语与纯算法（零或极简依赖 · @NoGC 优先）           │
          │        字节文本 · 数据格式 · 压缩归档 · 密码原语 · 数学 · 并发        │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │               L0 · 官方核心与标准库（linlang-dev/lin）                │
          │        lin 编译器与工具链 · packages 索引 · core（零 OS）· std        │
          └───────────────────────────────────────────────────────────────────────┘
```

<p align="center">**快速跳转**：[L4 绑定与服务](#l4ffi-绑定独立服务与工具链) · [L3 协议与中间件](#l3领域协议与中间件) · [L2 核心引擎](#l2核心引擎与统一抽象) · [L1 基础原语](#l1基础原语与纯算法) · [L0 官方底座](#l0官方核心与标准库)</p>

## 1. 十二大行业领域：关键待补能力总览

与 [README.zh-CN.md](README.zh-CN.md) 的 12 个标准软件行业领域一一对应，汇总当前社区尚未覆盖或有待打穿生产实测的通用能力：

| 行业领域 | 当前客观待补能力（通用专业术语） |
| :--- | :--- |
| **1. CLI 与开发工具** | 跨平台打包与自动补全规范化、大型终端应用长时性能基准 |
| **2. 编辑器与工具链** | 生产级在线剖析工具（`pprof` 级 CPU/堆内存/协程采样）、DWARF 崩溃堆栈符号化、MCU SWD/JTAG/OpenOCD 烧录调试辅助 |
| **3. Web 与后端服务** | 开箱即用企业 CRUD 后台与迁移/审计工程模板、ACME 实网证书热轮换、真实外部客户端（`h2load`/`curl`）24h 混沌压测与协议 TCK |
| **4. 数据库与存储** | 纯 Lin DuckDB 客户端、开放表目录协议（Iceberg/Catalog）、时序存储引擎、列式 OLAP 分析引擎、真实数据库客户端（`psql`/`redis-cli`/`aws-cli`）兼容性 TCK |
| **5. 云原生与分布式系统** | Kubernetes Gateway API / Envoy xDS 控制面适配、Linux 命名空间/seccomp 容器隔离运行时、数据包捕获（PCAP）、mDNS 服务发现、分布式工作流编排、内网穿透隧道、可编程软路由数据面 |
| **6. Web 前端与 WebAssembly** | 中大型 SPA 路由/状态管理与 SSR 完整实战案例、浏览器 WebGPU 交互示例 |
| **7. 移动应用开发** | Android / iOS / OpenHarmony 原生 UI 绑定与端到端跨平台应用示例 |
| **8. 桌面应用与 GUI** | 纯 Lin 原生窗口后端、三端原生中文 IME（macOS/Windows/Wayland）、无障碍 A11y 焦点树、复杂文本塑形（HarfBuzz 级）、GPU MSDF 锐利字体、硬件 GPU SwapChain 端到端集成 |
| **9. 游戏、图形与音频** | 纯 Lin 视频编解码器（H.264/VP9/AV1）、KTX2/BCn/ASTC 纹理压缩、glTF 骨骼蒙皮动画、物理 CCD 与关节约束、实时帧剖析 HUD、资产热重载、零 GC 无锁实时音频长时压测、Godot 4 实机场景验证 |
| **10. 嵌入式、物联网与工业** | 纯 Lin BLE 与常见传感器驱动、配置化点表与物模型引擎、断网本地缓存与断点续传（Store-and-Forward）、完整 OPC-UA X.509 安全信道、RS-485 DE/RE 精确时序与硬件 DMA、真实 MCU/PLC 硬件在环（HIL）验证 |
| **11. 数据、AI 与科学计算** | GPU 张量加速、分布式批流计算引擎、金融 FIX 协议、复式记账引擎、Agent 评测框架 |
| **12. 安全与密码学** | 第三方密码安全审计、HSM / PKCS#11 硬件安全接口、SAML 2.0 |

---

## 2. 自下而上生态分层总表（`L0`–`L4`）

依赖方向严格自上而下（`L4 → L3 → L2 → L1 → L0`），跨层扩展统一通过 Trait 注入。已退役旧仓不计入下表。

### L0：官方核心与标准库

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 编译器与工具链 | `lin`（编译器、运行时、`lsp`、`fmt`、`test`、`bench`、`doc`）、`packages`（包索引） | 在线 CPU/堆内存/协程剖析器（`pprof` 级）、DWARF 崩溃堆栈符号化 |
| 核心与标准库 | `core`（零 OS 原语）、`std`（IO、网络、HTTP、JSON、加密、并发、FFI、代码生成） | Linux 分片 `epoll`/`io_uring`/`sendfile`、GC 内存软上限背压 |

### L1：基础原语与纯算法

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 文本、标识与时间 | `bytes`, `encoding`, `url`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| 数据格式 | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | — |
| 压缩与归档 | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| 密码学原语 | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke` | 第三方密码安全审计、HSM / PKCS#11 接口 |
| 数学、网络与算法 | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | — |
| 并发、终端与元编程 | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2：核心引擎与统一抽象

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 传输与连接 | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | 真实外部客户端 24h 混沌压测与协议 TCK |
| 存储与数据 | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| 图形、字体与 GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | 复杂文本塑形（HarfBuzz 级）、GPU MSDF 字体、无障碍 A11y、硬件 GPU SwapChain 接入 |
| 3D、物理与计算 | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC 纹理压缩、glTF 骨骼动画、物理 CCD 与关节、GPU 张量加速 |
| 音视频核心 | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | 纯 Lin 视频编解码器（H.264/VP9/AV1）、零 GC 无锁实时音频验证 |
| 嵌入式与本地化基础 | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | 嵌入式网络完整 TCP 拥塞控制、MCU 实板硬件定时器与中断验证 |
| Web 与多端桥接 | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | 移动端原生 UI 绑定与端到端应用示例 |

### L3：领域协议与中间件

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 数据库、缓存与对象存储 | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | 纯 Lin DuckDB 客户端、开放表目录协议（Iceberg/Catalog）、时序存储引擎 |
| 消息与实时流媒体 | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P 文件与状态同步协议 |
| 微服务、云原生与网络 | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS 适配、数据包捕获（PCAP）、mDNS 服务发现、分布式工作流编排 |
| 身份与安全 | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0 |
| Web 框架与文档报表 | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | 复式记账引擎、开箱即用 CRUD 后台与审计模板 |
| 工业、物联网与硬件协议 | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | 配置化点表/物模型引擎、断网断点续传（Store-and-Forward）、完整 OPC-UA X.509 安全信道、纯 Lin BLE 与传感器驱动、工业 HIL 测试套 |
| AI、规则与金融协议 | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | 金融 FIX 协议、Agent 评测框架 |
| CLI、TUI 与代码生成 | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| 游戏辅助 | `anim`, `input`, `tilemap`, `replay` | 实时帧剖析 HUD、资产热重载 |

### L4：FFI 绑定、独立服务与工具链

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| FFI：数据库、压缩与动态加载 | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| FFI：图形、窗口与音频 | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | 纯 Lin 原生窗口后端、三端原生中文 IME（macOS/Windows/Wayland） |
| FFI：媒体、引擎与推理 | `ffmpeg`, `video-hw`, `jpeg`, `webp`, `godot`, `llama`, `onnxruntime` | Godot 4 GDExtension 实机场景验证 |
| FFI：虚拟化与外设 | `kvm`, `hvf`, `pcsc`, `serial`, `ble`, `lin-tls`, `lin-grpc` | RS-485 DE/RE 时序与硬件 DMA、真实硬件 CI 验证 |
| 独立服务与工具 | `edge`, `arbor`, `bastion`, `breeze`, `lindb`, `lin-redis`, `lin-s3`, `media-hub`, `acorn`, `oakbox`, `oci` | 内网穿透隧道、可编程软路由、列式 OLAP 引擎、分布式批流计算、Linux 命名空间/seccomp 容器运行时、自托管邮件/网盘服务 |
| 开发工具、IDE 与 Showcase | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin`, `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` 及社区 Showcase | 生产级在线剖析 CLI、MCU 烧录调试工具 |

---

## 3. 如何参与补全

1. 从上表**「待补能力」**挑选方向，或在 [认领 / 提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 发起讨论（协同维护已有仓库与发布独立替代方案同样欢迎）。
2. 遵循自上而下单向分层依赖（`L4 → L3 → L2 → L1 → L0`）：纯 Lin 包不含 C FFI，原生绑定通过 L2 Trait 隔离。
3. 通过 `lin fmt --check`、`lin check --deny-warnings`、`lin test --no-cache`（适用时加 `--race` 及真实外部工具或硬件互操作测试）。
4. 通过 `lin publish` 发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，提 PR 将对应包名加入 `README.md`、`README.zh-CN.md`、`ROADMAP.md` 与 `ROADMAP.zh-CN.md` 的**「已有」**列（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

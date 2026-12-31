<div align="center">

# Lin 生态路线图

对齐 [README.zh-CN.md](README.zh-CN.md) 全部 **12 个标准行业领域**与 **7 大远期垂直孵化方向**，梳理 Lin 社区自下而上的分层现状与**客观待补能力全景清单**。

[English](ROADMAP.md) | 简体中文 | [生态清单](README.zh-CN.md) | [包索引](https://linlang-dev.github.io/packages/) | [贡献指南](CONTRIBUTING.md)

</div>

> **收录原则（与 [README.zh-CN.md](README.zh-CN.md) 一致）：**
> **「待补能力」**仅用**行业通用专业术语**列出客观缺失的能力，不预占未建仓项目名，也不混入私有操作系统发行版规划；待对应库或工具开发完成并发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，再将实际仓库名移入「已有」。

## 路线图总览

顶层覆盖全行业 19 个领域需求，底层依赖严格单向向下（`L4 → L3 → L2 → L1 → L0`），纯 Lin 底座与 FFI 及独立应用解耦。

```text
          ┌───────────────────────────────────────────────────────────────────────┐
          │            12 大行业领域 + 7 大远期垂直孵化（全生态全景）             │
          ├─────────────────┬─────────────────┬─────────────────┬─────────────────┤
          │ CLI 与开发工具  │ 编辑器与工具链  │ Web 前端与 WASM │  移动跨端开发   │
          │ Web 与后端服务  │ 云原生与分布式  │ 桌面应用与 GUI  │  嵌入式与工业   │
          │  数据库与存储   │  安全与密码学   │ 游戏图形与音频  │ 数据与 AI 科学  │
          │ 湖仓与批流计算  │  软路由与抓包   │ 离线地图与导航  │  机器人与仿真   │
          │  自托管与协同   │  金融与账务核   │ 浏览器与模拟器  │ 医疗 / CAD 开放 │
          └────────┬────────┴────────┬────────┴────────┬────────┴────────┬────────┘
                   │                 │                 │                 │
                   ▼                 ▼                 ▼                 ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │      L4 · FFI 绑定 / 独立服务与工具链（隔离原生绑定与完整系统）       │
          │     窗口·GPU·音频·DB·虚拟化 FFI  |  网关·数据库·S3·归档·IDE 插件      │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │       L3 · 领域协议与中间件（纯 Lin · 面向 19 大领域业务协议）        │
          │    SQL/Redis/S3 · Kafka/MQTT · K8s/OTel · Auth · 工业/金融/AI SDK     │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │         L2 · 核心引擎与统一抽象（纯 Lin · L3 唯一稳定契约面）         │
          │      HTTP/TLS/QUIC/gRPC · 存储/ORM · 2D/3D/GUI/音视频 · RTOS/VMM      │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │           L1 · 基础原语与纯算法（零/极简依赖 · @NoGC 优先）           │
          │     字节文本 · JSON/YAML/Proto · 压缩归档 · 国密/PQC · 数学/并发      │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │               L0 · 官方核心与标准库（linlang-dev/lin）                │
          │       lin 编译器与工具链 · packages 包索引 · core（零 OS）· std       │
          └───────────────────────────────────────────────────────────────────────┘
```

<p align="center"><strong>快速跳转</strong>：<a href="#1-十二大标准行业领域待补能力清单">12 行业领域</a> · <a href="#2-七大远期垂直孵化方向开放认领">7 垂直孵化</a> · <a href="#l4ffi-绑定独立服务与工具链">L4</a> · <a href="#l3领域协议与中间件">L3</a> · <a href="#l2核心引擎与统一抽象">L2</a> · <a href="#l1基础原语与纯算法">L1</a> · <a href="#l0官方核心与标准库">L0</a></p>

---

## 1. 十二大标准行业领域：待补能力清单

与 [README.zh-CN.md](README.zh-CN.md) 12 个标准行业领域一一对应，逐项列出当前尚未覆盖或缺少真实外部环境/硬件实证的通用能力：

| # | 行业领域 | 当前客观待补能力（通用专业术语） |
| :-: | :--- | :--- |
| **1** | **CLI 与开发工具** | 跨平台安装包/Shell 自动补全规范、大文件流式处理基准、大型 TUI 长时间稳定性基准 |
| **2** | **编辑器与工具链** | 生产级在线剖析器（`pprof` 级 CPU/堆内存/协程采样与火焰图）、DWARF 崩溃堆栈符号化、MCU SWD/JTAG/OpenOCD 烧录调试工具、二进制体积与依赖审计报告 |
| **3** | **Web 与后端服务** | 开箱即用企业 CRUD 后台与迁移/审计工程模板、ACME 实网证书热轮换、WAF 规则引擎、真实外部客户端（`h2load`/`curl`）24h 混沌浸泡与协议 TCK |
| **4** | **数据库与存储** | 纯 Lin DuckDB 客户端、开放湖仓表目录协议（Iceberg/Catalog）、专用时序存储引擎、列式 OLAP 分析引擎、真实数据库客户端（`psql`/`redis-cli`/`aws-cli`）兼容 TCK 与断电崩溃恢复演练 |
| **5** | **云原生与分布式系统** | Kubernetes Gateway API / Envoy xDS 控制面适配器、Linux 命名空间/seccomp 容器隔离运行时、分布式工作流编排（Temporal/DAG 级）、数据包捕获（PCAP）、mDNS 服务发现、内网穿透隧道、可编程软路由数据面（WireGuard/Mesh） |
| **6** | **Web 前端与 WebAssembly** | 中大型 SPA 路由/状态管理与 SSR 完整实战案例、浏览器 WebGPU 交互示例、轻量静态文档级 HTML/CSS 排版渲染核 |
| **7** | **移动应用开发** | Android（Jetpack Compose）/ iOS（SwiftUI）/ OpenHarmony（ArkUI）原生 UI 绑定与端到端跨平台实战应用示例 |
| **8** | **桌面应用与 GUI** | 纯 Lin 原生窗口后端（免 C 窗口库）、三端原生中文 IME（macOS `NSTextInputClient` / Windows TSF / Wayland `text-input-v3`）、无障碍 A11y 焦点树、复杂文本塑形（HarfBuzz 级连字/BiDi/Emoji）、GPU MSDF 锐利字体、硬件 GPU SwapChain 端到端集成 |
| **9** | **游戏、图形与音频** | 纯 Lin 视频编解码器（H.264/VP9/AV1）、KTX2/BCn/ASTC 纹理压缩、glTF 骨骼蒙皮动画、物理 CCD 与关节约束、实时帧剖析 HUD、资产与逻辑热重载、零 GC 无锁实时音频长时压测、SRT/NDI 专业推流、Godot 4 实机场景验证 |
| **10** | **嵌入式、物联网与工业** | 纯 Lin BLE 与常见传感器驱动、配置化设备点表与物模型引擎、断网本地压缩缓存与有序断点续传（Store-and-Forward）、完整 OPC-UA X.509 安全信道、RS-485 DE/RE 精确时序与硬件 DMA、现场总线抓包/Web 配网诊断台、双区防变砖 OTA Bootloader、真实 MCU/PLC 硬件在环（HIL）实测 |
| **11** | **数据、AI 与科学计算** | 免全量 DOM 的高性能 JSON 路径查询与局部改写（JSONPath / JSON Patch / SIMD Tape / 流式 NDJSON / JSON5）、GPU 张量加速、分布式批流计算引擎、Agent 评测框架、符号计算与有限元/数值仿真 |
| **12** | **安全与密码学** | 第三方独立密码安全审计、HSM / PKCS#11 硬件安全接口、SAML 2.0（SP Metadata/XML-DSig）、硬件安全密钥与 FIPS/国密合规验证套 |

---

## 2. 七大远期垂直孵化方向（开放认领）

除上述 12 个通用软件行业领域外，以下 **7 大垂直应用与前沿方向**长期开放社区自由认领（严守 `L4 → L0` 单向分层，绝不预占未建仓包名）：

| # | 垂直孵化方向 | 细分需求与待补能力（通用行业术语） | 可复用的社区底座 |
| :-: | :--- | :--- | :--- |
| **1** | **AI Agent 编排、工作流与机器人仿真** | 有状态 DAG 工作流引擎、Agent 评测与回放框架、机器人运动学与 ROS2/DDS 互操作、轻量物理仿真环境 | `llm`, `mcp`, `agent`, `vmm`, `oci`, `lindb`, `physics3d`, `pointcloud`, `diagram` |
| **2** | **金融协议与账务清结算核** | 金融 FIX / SBE 低延迟协议编解码、复式记账与不可变账本内核、资金对账与风控规则引擎（仅限技术内核，不含持牌通道） | `decimal`, `orderbook`, `lindb`, `expr`, `xlsx`, `report` |
| **3** | **离线/在线地图导航与 LBS 空间计算** | OSM/MVT 矢量瓦片解析与渲染、离线道路图最短路径导航引擎、电子围栏与空间调度核 | `geo`, `mmdb`, `ip-trie`, `pathfinding`, `gui`, `wgpu`, `lindb` |
| **4** | **自托管协同、邮件与网盘服务** | 自托管邮件服务端（MTA + IMAP4rev2/JMAP + SPF/DKIM/DMARC）、自托管云盘与 P2P 文件同步协议、CalDAV/CardDAV 日历通讯录、实时协同文档 | `lin-s3`, `lindb`, `smtp`, `imap`, `crdt`, `magic-mime`, `sanitize`, `edge` |
| **5** | **轻量浏览器核与硬件/复古模拟器** | 静态文档级 HTML/CSS 布局排版引擎、确定性复古掌机/经典 ISA 模拟器（NES/GBA/RISC-V）、轻量内嵌脚本虚拟机 | `window`, `wgpu`, `miniaudio`, `gui`, `font`, `text`, `image`, `tls`, `expr` |
| **6** | **零 JVM 列式湖仓与实时批流分析** | 开放表目录协议（Iceberg/Catalog）、列式 OLAP 查询引擎、分布式批流计算与窗口聚合、边缘到云端统一时序库 | `arrow`, `dataframe`, `tsdb-ring`, `lin-s3`, `storage`, `erasure`, `raft` |
| **7** | **网络诊断、软路由与行业专有扩展** | 抓包与协议分析（PCAP）、局域网 mDNS 服务发现、内网穿透隧道、可编程软路由数据面；以及医疗（HL7/FHIR/DICOM）、CAD/STEP/BIM 等长尾垂直协议 | `net-pkt`, `ip-trie`, `lin-link`, `smux`, `rudp`, `edge`, `asn1`, `xml` |

---

## 3. 自下而上生态分层总表（`L0`–`L4`）

依赖方向严格自上而下（`L4 → L3 → L2 → L1 → L0`），跨层扩展统一通过 Trait 注入。已退役旧仓不计入下表。

### L0：官方核心与标准库

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 编译器与工具链 | `lin`（编译器、运行时、`lsp`、`fmt`、`test`、`bench`、`doc`）、`packages`（包索引） | 在线 CPU/堆内存/协程剖析器（`pprof` 级）、DWARF 崩溃堆栈符号化、裸机完整中断现场 ABI |
| 核心与标准库 | `core`（零 OS 原语）、`std`（IO、网络、HTTP、JSON、加密、并发、FFI、代码生成） | Linux 分片 `epoll`/`io_uring`/`sendfile`、非 GC 页对齐 `mmap`/大页、GC 内存软上限背压 |

### L1：基础原语与纯算法

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 文本、标识与时间 | `bytes`, `encoding`, `url`, `router`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| 数据格式与高性能 JSON | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | 免全量 DOM 路径查询与改写（JSONPath / JSON Patch / SIMD Tape）、O(1) 流式 NDJSON、JSON5/JSONC 解析 |
| 压缩与归档 | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| 密码学原语 | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke`, `rsa` | 第三方密码安全审计、HSM / PKCS#11 硬件安全接口 |
| 数学、网络与算法 | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | 符号计算与有限元数值内核 |
| 并发、终端与元编程 | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2：核心引擎与统一抽象

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 传输与连接 | `smart-socket`, `smart-http`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | 真实外部客户端 24h 混沌压测与协议 TCK（`h2load`/`curl`） |
| 存储与数据 | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| 图形、字体与 GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | 复杂文本塑形（HarfBuzz 级）、GPU MSDF 锐利字体、无障碍 A11y 焦点树、硬件 GPU SwapChain 接入 |
| 3D、物理与计算 | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC 纹理压缩、glTF 骨骼动画、物理 CCD 与关节、GPU 张量加速、CAD/STEP 几何解析 |
| 音视频核心 | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | 纯 Lin 视频编解码器（H.264/VP9/AV1）、零 GC 无锁实时音频压测、SRT/NDI 专业流传输 |
| 嵌入式与本地化基础 | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | 大容量掉电一致 COW 文件系统、完整 TCP 拥塞控制、非 GC `mmap` 客户机内存、MCU 实板中断压测 |
| Web 与多端桥接 | `web`, `loom`, `loom-ui`, `android-bridge`, `ios-bridge`, `ohos-bridge` | 移动端原生 UI 绑定（Compose/SwiftUI/ArkUI）与端到端应用示例 |

### L3：领域协议与中间件

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 数据库、缓存与湖仓 | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | 纯 Lin DuckDB 客户端、开放表目录协议（Iceberg/Catalog）、时序存储引擎、真实客户端兼容 TCK |
| 消息、同步与实时媒体 | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P 文件与状态同步协议、CalDAV/CardDAV 协同协议 |
| 微服务、云原生与网络 | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS 适配、数据包捕获（PCAP）、mDNS 服务发现、分布式工作流编排、WAF 规则引擎 |
| 身份与安全 | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0（SP Metadata/XML-DSig） |
| Web 框架与文档报表 | `grove`, `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | 开箱即用企业 CRUD 后台与迁移/审计模板 |
| 工业、物联网与硬件协议 | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | 配置化点表/物模型引擎、断网断点续传（Store-and-Forward）、完整 OPC-UA X.509 安全信道、纯 Lin BLE 与传感器驱动、工业 HIL 与总线抓包诊断台 |
| AI、金融、机器人与垂直协议 | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | 金融 FIX/SBE 协议、复式记账引擎、Agent 评测框架、机器人运动学与 ROS2/DDS、医疗 HL7/FHIR/DICOM |
| CLI、TUI 与代码生成 | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| 游戏辅助 | `anim`, `input`, `tilemap`, `replay` | 实时帧剖析 HUD、资产与逻辑热重载 |

### L4：FFI 绑定、独立服务与工具链

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| FFI：数据库、压缩与动态加载 | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| FFI：图形、窗口与音频 | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | 纯 Lin 原生窗口后端、三端原生中文 IME（macOS/Windows/Wayland） |
| FFI：媒体、引擎与推理 | `ffmpeg`, `video-hw`, `jpeg`, `webp`, `godot`, `llama`, `onnxruntime` | Godot 4 GDExtension 实机场景验证 |
| FFI：虚拟化与外设 | `kvm`, `hvf`, `pcsc`, `serial`, `ble`, `lin-tls`, `lin-grpc` | RS-485 DE/RE 精确时序与硬件 DMA、真实硬件与 KVM/HVF CI 验证 |
| 独立服务与系统 | `edge`, `arbor`, `bastion`, `breeze`, `lindb`, `lin-redis`, `lin-s3`, `media-hub`, `acorn`, `oakbox`, `oci` | 内网穿透隧道、可编程软路由数据面、列式 OLAP 引擎、分布式批流计算、Linux 命名空间/seccomp 容器运行时、双区防变砖 OTA Bootloader、自托管邮件与网盘服务、离线地图导航引擎、静态文档级浏览器核、复古掌机/ISA 模拟器 |
| 开发工具、IDE 与 Showcase | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin`, `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` 及社区 Showcase | 生产级在线剖析 CLI（`pprof` 级）、MCU SWD/JTAG/OpenOCD 烧录调试工具 |

---

## 4. 如何参与补全

1. 从上表 **12 大行业领域**、**7 大远期垂直孵化方向**或 **L0–L4 待补能力**中挑选方向，在 [认领 / 提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 发起讨论（协同维护已有仓库与发布独立替代方案同样欢迎）。
2. 遵循自上而下单向分层依赖（`L4 → L3 → L2 → L1 → L0`）：纯 Lin 包不含 C FFI，原生绑定通过 L2 Trait 隔离。
3. 通过 `lin fmt --check`、`lin check --deny-warnings`、`lin test --no-cache`（适用时加 `--race` 及真实外部工具或硬件互操作测试）。
4. 通过 `lin publish` 发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，提 PR 将对应包名加入 `README.md`、`README.zh-CN.md`、`ROADMAP.md` 与 `ROADMAP.zh-CN.md` 的**「已有」**列（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

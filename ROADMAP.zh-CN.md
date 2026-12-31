# Lin 生态路线图

Lin 社区包、独立系统与工具链的自下而上分层现状与规划。

[English](ROADMAP.md) | 简体中文 | [生态清单](README.zh-CN.md) | [包索引](https://linlang-dev.github.io/packages/) | [贡献指南](CONTRIBUTING.md)

## 路线图总览

<img src="roadmap/ecosystem-pyramid.zh-CN.svg" alt="Lin 生态分层金字塔" width="100%">

## 0. 演进策略：打牢地基 + 精装核心标杆 + 其余毛坯交社区

为了避免核心团队精力被分散到全部垂直领域，Lin 社区采用清晰的三层生态策略——已有八条主线是开放导航地图，而非生态上限或官方包办清单：

| 层级 | 范围 | 核心维护策略 |
| :--- | :--- | :--- |
| **1. 共享地基（Foundation）** | `lin` 工具链 + 约 15–20 个核心底座（`bytes`、`blake3`、`zstd-pure`、`tls`/`tlcp`、`smart-socket`、`smart-http`、`quic`、`storage`、`erasure`、`raft`、`sysinfo`、`ssh`、`vmm`、`lin-os`、`window`/`wgpu`/`gui`） | **官方长期死保**——优先保障性能、安全与 API 稳定性。 |
| **2. 精装核心标杆（每次 1–2 个）** | 短期云边/开发者工具标杆（`arbor`、`edge`、`breeze`、`acorn`、`oakbox`）与长期 `EveronOS` 最小垂直内核/MicroVM 破冰 | **先深度、再广度**——集中资源打穿真实压测与真机/实测闭环，不做面面俱到的浅层铺开。 |
| **3. 社区「毛坯房」/ 参考样板** | 其余约 6 条垂直主线与 ~200 个参考仓（工业/IoT、音视频/RTC、游戏/3D、Office/BI、长尾应用） | **开放认领**——仅维持基础编译与 CI 绿灯，欢迎社区直接接盘维护、二开或独立重写更好的替代品。 |

## 1. 自下而上生态分层总表

依赖方向严格自上而下（`L4 → L3 → L2 → L1 → L0`），跨层扩展统一通过 Trait 注入。已退役旧仓不计入下表，独立系统与纯 Lin 库均以最终短命名列出。

### L0：官方核心与标准库

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 编译器与工具链 | `lin`（编译器、运行时、`lsp`、`fmt`、`test`、`bench`、`doc`）、`packages`（包索引） | — |
| 核心与标准库 | `core`（零 OS 原语）、`std`（IO、网络、HTTP、JSON、加密、并发、FFI、代码生成） | — |

### L1：基础原语与纯算法

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 文本、标识与时间 | `bytes`, `encoding`, `url`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| 数据格式 | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | — |
| 压缩与归档 | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| 密码学原语 | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke` | — |
| 数学、网络与算法 | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | — |
| 并发、终端与元编程 | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2：核心引擎与统一抽象

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 传输与连接 | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | — |
| 存储与数据 | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| 图形、字体与 GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | — |
| 3D、物理与计算 | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | — |
| 音视频核心 | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | — |
| 裸机内核与语言 | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | — |
| Web 与多端桥接 | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | — |

### L3：领域协议与中间件

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 数据库、缓存与对象存储 | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | `table-catalog`, `lin-tsdb` |
| 消息与实时流媒体 | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | `p2p-sync`, 纯 Lin 视频编解码器（H.264/VP9/AV1） |
| 微服务、云原生与网络 | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | `pcap`, `mdns`, `workflow` |
| 身份与安全 | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | `saml` |
| Web 框架与文档报表 | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | `ledger` |
| 工业、物联网与硬件协议 | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | `robotics`, `sim-env` |
| AI、规则与金融协议 | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | `agent-harness`, `fix-proto` |
| CLI、TUI 与代码生成 | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| 游戏辅助 | `anim`, `input`, `tilemap`, `replay` | — |

### L4：FFI 绑定

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 动态加载、数据库与压缩 | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| 图形、窗口与音频 | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | — |
| 媒体与图像编解码 | `ffmpeg`, `video-hw`, `jpeg`, `webp` | — |
| 游戏引擎与 AI 推理 | `godot`, `llama`, `onnxruntime` | — |
| 虚拟化与硬件外设 | `kvm`, `hvf`, `pcsc`, `serial`, `ble` | — |
| 外部社区绑定 | `lin-tls`, `lin-grpc` | — |

### L4：独立系统与服务

> **说明**：下方「社区创意 / 开放提案」列**并非**官方承诺交付清单，而是向社区开放探索、认领或自由重构的方向。

| 分类 | 已有 | 社区创意 / 开放提案 |
| :--- | :--- | :--- |
| 网关、应用框架与安全 | `edge`, `arbor`, `bastion`, `breeze` | `lin-tunnel`, `lin-router` |
| 数据库、缓存与对象存储 | `lindb`, `lin-redis`, `lin-s3` | `lin-olap`, `lin-compute` |
| 音视频、归档与沙盒工具 | `media-hub`, `acorn`, `oakbox` | — |
| 内核与容器运行时 | `lin-os`, `oci` | — |
| 协同、地图与终端应用 | — | `lin-mail`, `lin-drive`, `lin-maps-nav`, `lin-commerce-lbs`, `lin-emu`, `lin-browser-core` |

### 工具链、IDE 与 Showcase

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 开发工具与代码生成 | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin` | — |
| 编辑器、模板与文档仓库 | `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` | — |
| 社区自维护 Showcase | `api-gateway-example`, `ruoyi-lin`, `local-ai-desk`, `ops-tui`, `grove-pulse`, `secure-core-multiplatform`, `edge-aiot-replay`, `voxel-craft`, `stage3d-sandbox`, `iron-bastion`, `jump-quest`, `media-pdf-studio`, `neon-survivor-2d` | — |
| 外部 Showcase | `arena`, `synth`, `pixel`, `lin-godot`, `tower`, `scope`, `rv32`, `type` | — |

## 2. 近期工作重点

- 全部 **243+ 个活跃 `lin-community/*` 包**已基于 **`Lin 0.22.0-rc.2`** 基线按依赖拓扑顺序发布并上架 `linlang-dev/packages`（先发底层 `dynload` 与基础库，再发上层协议与独立系统）；待 `Lin 0.22.0` 正式版发布后完成兼容性复验。
- **聚焦深度、收敛战线**：保持共享地基稳固，同一时期集中打穿 **1–2 个精装核心方向**的真实压测与真机/实测闭环（如 `smart-http`/`arbor`/`edge`/`breeze`、`acorn`/`oakbox` 与 `EveronOS` 最小垂直启动），不再并行精装全部 8 条垂直主线。
- **毛坯参考仓全面交社区**：其余垂直领域的参考仓保持基础可编译与 CI 健康，欢迎社区认领维护、二开或独立发布全新竞品（见 [CONTRIBUTING.md](CONTRIBUTING.md)）。
- 落实三轨仓库分工约定：独立基础库、独立系统与 Showcase 职责分离，不混合发布边界，跨层依赖保持严格单向无环。

## 3. 详细设计文档与参与

- **清单与贡献**：[README.zh-CN.md](README.zh-CN.md) · [README.md](README.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [认领 / 提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)
- **领域规划（`roadmap/`）**：
  - [01 微服务、云原生与分布式存储](roadmap/01-microservices-cloud.md)
  - [02 Lin-OS、RTOS 与虚拟化](roadmap/02-lin-os-virtualization.md)
  - [03 工业、能源、海洋与车控](roadmap/03-industrial-iot-edge.md)
  - [04 音视频、直播、GB28181 与 RTC](roadmap/04-av-live-rtc.md)
  - [05 游戏、3D、GPU 与窗口](roadmap/05-games-3d-creative.md)
  - [06 Office、BI 与报表](roadmap/06-office-bi-workspace.md)
  - [07 长尾孵化池与远期垂直方向](roadmap/07-longtail-incubator.md)
- **单库与系统设计卡（`roadmap/cards/`）**：
  - 微服务与框架：[service-kit-and-lb](roadmap/cards/service-kit-and-lb.md) · [grpc-smart-socket-and-nacos](roadmap/cards/grpc-smart-socket-and-nacos.md) · [tram-framework](roadmap/cards/tram-framework.md) · [quic-and-http3](roadmap/cards/quic-and-http3.md) · [middleware-b-to-a-batch](roadmap/cards/middleware-b-to-a-batch.md) · [auth-otel-cbor-stack](roadmap/cards/auth-otel-cbor-stack.md) · [c-tier-clearance-and-l1-b-upgrade](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md)
  - 独立系统：[lin-edge-v02](roadmap/cards/lin-edge-v02.md) · [lin-s3-rustfs-minio](roadmap/cards/lin-s3-rustfs-minio.md) · [lindb-and-lin-redis-v02](roadmap/cards/lindb-and-lin-redis-v02.md) · [lin-bastion-v02](roadmap/cards/lin-bastion-v02.md) · [lin-os-rtos-and-vmm](roadmap/cards/lin-os-rtos-and-vmm.md) · [iot-media-hub-v02-and-webrtc](roadmap/cards/iot-media-hub-v02-and-webrtc.md)
  - 工业、音视频、图形与办公：[industrial-protocols-stack](roadmap/cards/industrial-protocols-stack.md) · [gb28181-full-stack](roadmap/cards/gb28181-full-stack.md) · [game-gpu-window-stack](roadmap/cards/game-gpu-window-stack.md) · [xlsx-v02-enterprise](roadmap/cards/xlsx-v02-enterprise.md) · [chart-svg-icons-report](roadmap/cards/chart-svg-icons-report.md) · [office-docx-pptx-crdt-diagram](roadmap/cards/office-docx-pptx-crdt-diagram.md)

# Lin 生态路线图

Lin 社区包、独立系统与工具链的自下而上分层现状与规划。

[English](ROADMAP.md) | 简体中文 | [生态清单](README.zh-CN.md) | [包索引](https://linlang-dev.github.io/packages/) | [贡献指南](CONTRIBUTING.md)

## 路线图总览

```mermaid
flowchart TD
    subgraph L4["L4 Showcase & 独立旗舰系统"]
        S4["edge/tram/bastion/lindb/lin-redis/lin-s3/media-hub/lin-os/oci"]
        F4["L4 FFI: dynload/wgpu/window/raylib/sdl3/ffmpeg/kvm/hvf/sqlite"]
        P4["计划中: lin-olap/lin-tunnel/lin-mail/lin-drive/lin-emu"]
        S4 ~~~ F4 ~~~ P4
    end
    subgraph L3["L3 领域协议与中间件"]
        direction LR
        M3A["DB/MQ/云原生/安全/工业/AI/办公"]
        P3["计划中: workflow/ledger/saml/pcap/robotics"]
    end
    subgraph L2["L2 核心引擎与统一抽象"]
        E2["smart-socket/smart-http/tls/tlcp/grpc/quic/ws · storage/db/orm/gui-kit/loom/grove/vmm/rtos"]
        P2["计划中: arrow/geo/tensor/orderbook"]
        E2 ~~~ P2
    end
    subgraph L1["L1 基础原语与纯算法"]
        direction LR
        B1A["bytes/formats"]; B1B["compress/crypto"]; B1C["math/erasure/raft"]; B1D["cache/resilience"]
    end
    subgraph L0["L0 官方底座 (lin 编译器 / core / std / packages)"]
        direction LR
        O1["lin 编译器与运行时"]; O2["core 零 OS 原语"]; O3["std 标准库 (IO/网络/并发)"]; O4["packages 官方包索引"]
    end
    L4 --> L3 --> L2 --> L1 --> L0
    P4 -.-> L3
    P2 -.-> L1
    classDef planned stroke-dasharray: 5 5
    class P4,P3,P2 planned
```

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
| 存储与数据 | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt` | `arrow`, `orderbook` |
| 图形、字体与 GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime` | `geo` |
| 3D、物理与计算 | `gltf`, `render3d`, `physics2d`, `physics3d` | `tensor`, `pointcloud` |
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

| 分类 | 已有 | 计划中 |
| :--- | :--- | :--- |
| 网关、应用框架与安全 | `edge`, `tram`, `bastion` | `lin-tunnel`, `lin-router` |
| 数据库、缓存与对象存储 | `lindb`, `lin-redis`, `lin-s3` | `lin-olap`, `lin-compute` |
| 音视频与物联网中枢 | `media-hub` | — |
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

- 跟随 `Lin 0.22.0` 正式版完成兼容性复验，按依赖拓扑顺序将待发包与更新包发布并上架 `linlang-dev/packages`（先发底层 `dynload` 与基础库，再发上层协议与独立系统）。
- 补齐真实外部工具与运行环境互操作验证（`curl`、`psql`、`redis-cli`、`aws-cli`、`ffmpeg`、LibreOffice、QEMU/KVM/HVF、真实 GPU/窗口后端与硬件外设）。
- 按 `L2 → L3 → L4` 顺序推进待建方向，先冻结列式、空间、张量与撮合等底层契约，再推进上层协议与独立系统。
- 落实三轨仓库分工约定：独立基础库、独立系统与 Showcase 职责分离，不混合发布边界，跨层依赖保持严格单向无环。
- 基于 `ssg` 建设统一文档门户，集中托管生态分层索引、API 参考文档与示例说明。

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

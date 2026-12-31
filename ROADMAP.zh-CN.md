# Lin 生态路线图

Lin 社区包、独立系统与工具链的自下而上分层现状与**待补能力清单**。

[English](ROADMAP.md) | 简体中文 | [生态清单](README.zh-CN.md) | [包索引](https://linlang-dev.github.io/packages/) | [贡献指南](CONTRIBUTING.md)

> **收录原则（与 [README.zh-CN.md](README.zh-CN.md) 一致）：**
> **「待补能力」**列仅使用**通用行业专业术语**列出客观缺失的能力，绝不预先占位或写入未建仓的私有项目名；仅当实际包开发完成并发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，才将对应仓库名移入**「已有」**列。

## 路线图总览

<img src="roadmap/ecosystem-pyramid.zh-CN.svg" alt="Lin 生态分层金字塔" width="100%">

## 1. 自下而上生态分层总表

依赖方向严格自上而下（`L4 → L3 → L2 → L1 → L0`），跨层扩展统一通过 Trait 注入。已退役旧仓不计入下表。

### L0：官方核心与标准库

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 编译器与工具链 | `lin`（编译器、运行时、`lsp`、`fmt`、`test`、`bench`、`doc`）、`packages`（包索引） | 在线 CPU/堆内存/协程剖析器（`pprof` 级）、DWARF 崩溃堆栈符号化、裸机链接脚本与完整中断现场 ABI |
| 核心与标准库 | `core`（零 OS 原语）、`std`（IO、网络、HTTP、JSON、加密、并发、FFI、代码生成） | Linux 分片 `epoll`/`io_uring`/`sendfile`、非 GC 页对齐 `mmap`/大页、GC 内存软上限背压 |

### L1：基础原语与纯算法

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 文本、标识与时间 | `bytes`, `encoding`, `url`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| 数据格式 | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | — |
| 压缩与归档 | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| 密码学原语 | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke` | 第三方密码安全审计、HSM / PKCS#11 硬件安全接口 |
| 数学、网络与算法 | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | — |
| 并发、终端与元编程 | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2：核心引擎与统一抽象

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 传输与连接 | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | 真实外部客户端 24h 混沌压测与协议 TCK（`h2load`/`curl`） |
| 存储与数据 | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| 图形、字体与 GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | 复杂文本塑形（HarfBuzz 级）、GPU MSDF 锐利字体、无障碍 A11y 焦点树、硬件 GPU SwapChain 接入 |
| 3D、物理与计算 | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC 纹理压缩、glTF 骨骼蒙皮动画、物理 CCD 与关节约束、GPU 张量加速 |
| 音视频核心 | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | 纯 Lin 视频编解码器（H.264/VP9/AV1）、零 GC 无锁实时音频长时压测验证 |
| 裸机内核与语言 | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | 大容量掉电一致 COW 文件系统、裸机完整 TCP 拥塞控制（Window Scale/SACK/BBR）、非 GC `mmap` 客户机内存 |
| Web 与多端桥接 | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | 移动端原生 UI 绑定与端到端应用示例 |

### L3：领域协议与中间件

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 数据库、缓存与对象存储 | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | 纯 Lin DuckDB 客户端、开放表目录协议（Iceberg/Catalog）、时序存储引擎 |
| 消息与实时流媒体 | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P 文件与状态同步协议 |
| 微服务、云原生与网络 | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS 适配器、数据包捕获（PCAP）、mDNS 服务发现、分布式工作流编排 |
| 身份与安全 | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0 |
| Web 框架与文档报表 | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | 复式记账引擎、开箱即用 CRUD 后台与审计工程模板 |
| 工业、物联网与硬件协议 | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | 配置化点表与物模型引擎、断网断点续传（Store-and-Forward）、完整 OPC-UA X.509 安全信道、纯 Lin BLE 与传感器驱动、机器人/现场总线 HIL 测试套 |
| AI、规则与金融协议 | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | 金融 FIX 协议、Agent 评测框架 |
| CLI、TUI 与代码生成 | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| 游戏辅助 | `anim`, `input`, `tilemap`, `replay` | 实时帧剖析 HUD、资产热重载 |

### L4：FFI 绑定

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 动态加载、数据库与压缩 | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| 图形、窗口与音频 | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | 纯 Lin 原生窗口后端、三端原生中文 IME（macOS/Windows/Wayland） |
| 媒体与图像编解码 | `ffmpeg`, `video-hw`, `jpeg`, `webp` | — |
| 游戏引擎与 AI 推理 | `godot`, `llama`, `onnxruntime` | Godot 4 GDExtension 真机场景验证 |
| 虚拟化与硬件外设 | `kvm`, `hvf`, `pcsc`, `serial`, `ble` | 真实 `/dev/kvm` 与签名 Apple HVF 引导 CI、RS-485 DE/RE 精确时序与硬件 DMA |
| 外部社区绑定 | `lin-tls`, `lin-grpc` | — |

### L4：独立系统与服务

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 网关、应用框架与安全 | `edge`, `arbor`, `bastion`, `breeze` | 内网穿透与隧道代理、可编程软路由数据面 |
| 数据库、缓存与对象存储 | `lindb`, `lin-redis`, `lin-s3` | 列式 OLAP 分析引擎、分布式批流计算引擎 |
| 音视频、归档与沙盒工具 | `media-hub`, `acorn`, `oakbox` | — |
| 内核与容器运行时 | `lin-os`, `oci` | Linux 命名空间/seccomp 容器运行时、防变砖 A/B OTA Bootloader、真实硬件/QEMU 串口引导 |
| 协同、地图与终端应用 | — | 自托管邮件与网盘服务、离线地图与路径规划引擎、浏览器排版渲染内核 |

### 工具链、IDE 与 Showcase

| 分类 | 已有 | 待补能力 |
| :--- | :--- | :--- |
| 开发工具与代码生成 | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin` | 生产级在线剖析 CLI（`pprof` 级）、MCU SWD/JTAG/OpenOCD 烧录调试工具 |
| 编辑器、模板与文档仓库 | `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` | — |
| 社区自维护 Showcase | `api-gateway-example`, `ruoyi-lin`, `local-ai-desk`, `ops-tui`, `grove-pulse`, `secure-core-multiplatform`, `edge-aiot-replay`, `voxel-craft`, `stage3d-sandbox`, `iron-bastion`, `jump-quest`, `media-pdf-studio`, `neon-survivor-2d` | — |
| 外部 Showcase | `arena`, `synth`, `pixel`, `lin-godot`, `tower`, `scope`, `rv32`, `type` | — |

## 2. 如何参与补全

1. 从上表**「待补能力」**挑选方向，或在 [认领 / 提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 发起讨论（协同维护已有仓库与发布独立替代方案同样欢迎）。
2. 遵循自上而下单向分层依赖（`L4 → L3 → L2 → L1 → L0`）：纯 Lin 包不含 C FFI，原生绑定通过 L2 Trait 隔离。
3. 通过 `lin fmt --check`、`lin check --deny-warnings`、`lin test --no-cache`（适用时加 `--race` 及真实外部工具或硬件互操作测试）。
4. 通过 `lin publish` 发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后，提 PR 将对应包名加入 `README.md`、`README.zh-CN.md`、`ROADMAP.md` 与 `ROADMAP.zh-CN.md` 的**「已有」**列（详见 [CONTRIBUTING.md](CONTRIBUTING.md)）。

## 3. 相关链接与贡献

- **清单与贡献**：[README.zh-CN.md](README.zh-CN.md) · [README.md](README.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [包索引](https://linlang-dev.github.io/packages/) · [认领 / 提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)

<div align="center">

# Awesome Lin

精选的 **Lin** 生态清单：涵盖社区包、开发工具、实战案例与**当前缺失的生态项**——将经典的 `awesome` 导航与覆盖全行业的 *Are We Ready Yet?* 进度总览合二为一。

[![Lin](https://img.shields.io/badge/Lin-linlang--dev%2Flin-007ACC?style=flat-square)](https://github.com/linlang-dev/lin)
[![Package Index](https://img.shields.io/badge/Packages-linlang--dev%2Fpackages-2E8B57?style=flat-square)](https://linlang-dev.github.io/packages/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue?style=flat-square)](LICENSE)

[**官网**](https://linlang-dev.github.io/lin/) · [**用户手册**](https://linlang-dev.github.io/lin/guide/) · [**API 文档**](https://linlang-dev.github.io/lin/docs/) · [**包索引**](https://linlang-dev.github.io/packages/) · [**双维蓝图**](ROADMAP.zh-CN.md) · [**缺失项 / 认领**](https://github.com/lin-community/awesome-lin/issues)

[English](README.md) | 简体中文

</div>

---

> **与 `packages` 的区别：**
> [`packages`](https://linlang-dev.github.io/packages/) 是官方全量静态包索引与版本真相源（驱动 `lin search` / `lin add` / `lin publish`）。
> **本仓库**按**标准软件行业领域**组织，以匹配 Lin 的全栈定位——同时展示已有能力与**当前缺失（包括尚属空白的领域）**，方便各方向开发者直观找到切入点。

## 生态目标与验收标准

Lin 的定位是**「一套简洁语言，通吃全栈原生开发」**：默认 GC + 值语义、快编译、单一纯 Native 后端、零外部工具链、多目标交叉编译，并以 `unsafe` / `@NoGC` / `bare` / FFI 作为按需逃生舱。本清单的领域划分与缺失项优先级围绕这一目标组织，不追求语言能力面面俱到。

- **主线可跑通**：能用纯 Lin 完成并部署一条真实全栈链路——服务端 HTTP 网关/API（`std.http`、`router`）、前端（`web`、`loom`）、实时连接（`ws`）、数据库（`postgres`、`mysql`、`mongo`、`redis`、`s3`）、序列化（`std.json`、`protobuf`、`yaml`、`toml`、`csv`、`msgpack`）、安全与压缩（`std.crypto`、`std.tls`、`jwt`、`gzip`、`tar`）、可观测性（`prometheus`、`otel`）。验收以可运行的端到端示例为准，而不是「包能编译」。
- **覆盖对齐定位**：优先补全与 Lin 强项直接相关的缺失项（Web/后端、数据库、协议、序列化、压缩、可观测性、嵌入式、跨端桥接），不追求大而全，不重复 `std` 已提供的能力。
- **质量门槛统一**：对外可用的包须通过 `lin fmt --check`、`lin check --deny-warnings`、`lin test --no-cache`，保持纯 Lin 边界（FFI 包同时保留对应纯 Lin 目标），并提供清晰的 README、示例与测试；版本与发布以 [`packages`](https://linlang-dev.github.io/packages/) 为准。
- **开放共建**：已具备可用能力的包先完成发布与稳定化，优先复用共享基础包，同时欢迎社区协同维护或直接在 [`packages`](https://linlang-dev.github.io/packages/) 发布独立替代方案。

**不做什么**：`std` 只保留足够通用、覆盖必要 syscall/API 的最小集合，让纯 Lin 成为主流；不引入 HKT、类型级计算、宏系统、类继承、多轨所有权或 RAII `Drop` 等复杂机制（见 [Lin 设计决策与否决记录](https://github.com/linlang-dev/lin/blob/main/docs/decisions.md)）。

---

## 生态就绪度（Are We Ready Yet?）

按**生态成熟度**（而非仅按编译器目标支持度）给出保守评估。点击任意领域可直接跳转到对应章节的已有项与缺失表：

| 行业领域 | 状态 | 当前可用 | 关键缺失 |
| :--- | :---: | :--- | :--- |
| [**CLI 与开发工具**](#cli-与开发工具) | 🟢 可用 | 单文件原生可执行文件、`std.cli`/`fs`/`path`/`json`/`log`、`stdio`、`console`、`cli-gen`、`ansi`、`table`、`progress`、`prompt`、`tui`、`vt100`、`repl`、`git`、`acorn`、`create-lin`、`ssg`、`faker`、`dotenv`、`config`、`toml`、`yaml`、`csv`、`cbor`、`glob`、`regex`、`semver`、`uuid`、`ulid` | — |
| [**编辑器与工具链**](#编辑器与工具链) | 🟢 可用 | 内置 `lin lsp`、`fmt`、`test`、`bench`、`doc`、`lint`、`audit`、`fix`、`spec`、`semver-check`、`toolchain`、`self update`、`packages`（`--pure`）、`derive`、`gen-kit`、`bridge-core`、`bindgen`、`lin-audit`、`cdp`、`tree-sitter-lin`、`lin-pkg-template`、`skills`、`lin.nvim`、`zed-lin`、`intellij-lin`、DWARF 调试与 VS Code 插件 | — |
| [**Web 与后端服务**](#web-与后端服务) | 🟢 可用 | `std.http`/`net`/`tls`（原生 HTTPS/SSE/Hijack）、M:N 协程、IOCP/epoll/kqueue、零 libc 静态 Linux、`router`、`url`、`ws`、`engine-io`、`socket-io`、`rudp`、`smart-socket`、`smart-http`、`smart-mqtt`、`quic`、`webrtc`、`lin-link`、`ua`、`webhook`、`jwt`、`grove`（32 个纯 Lin 模块）、`web-kit`、`arbor`、`edge`、`openapi`、`graphql`、`tls`（纯 Lin TLS 1.3）、`grpc`（纯 Lin HTTP/2 与 gRPC）、`lin-tls`/`lin-grpc`（FFI） | — |
| [**Web 前端与 WebAssembly**](#web-前端与-webassembly) | 🟢 可用 | WASM32 与 ES Module JS（`.mjs`）产物直出、`vite-plugin-lin`、`dts`（TS `.d.ts` 生成器）、`web`（DOM/Canvas/Fetch/Audio 与无头 SSR）、`loom`（类 Vue 3 Vapor 零 VDOM 响应式 UI 框架与 `.loom` SFC）、`loom-ui`（响应式 Web UI 组件库）、在线案例（`Lin Arena`、`Lin Synth`、`Pixel Studio`） | — |
| [**游戏、图形与音频**](#游戏图形与音频) | 🟢 可用 | `--shared`/`--static`、零 JIT `.lbc` 热更、`std.ffi`、`std.gen`、`vecmath`、`draw2d`、`image`、`barcode`、`geo`、`gltf`、`render3d`、`physics3d`、`pointcloud`、`media`、`video`（VP8 与 H.264 解析）、`player`、`rtsp`、`gb28181`、`media-hub`、`ecs`、`physics2d`、`pathfinding`、`noise`、`tilemap`、`anim`、`input`、`replay`、`audio`、`mp3`、`audio-mixer`、`raylib`、`sdl3`、`wgpu`、`gfx-ffi`、`ffmpeg`、`video-hw`、`godot`、`webp`、`jpeg`、`openal`、`miniaudio`（见 `Parcel Shift`、`苔光防线`） | 纯 Lin 视频编解码器（H.264/VP9/AV1） |
| [**嵌入式、物联网与裸机**](#嵌入式物联网与裸机) | 🟢 可用 | `bare` 模式、`core.*`、RV32/64 与 Cortex-M 固件、`draw2d`（`@NoGC`）、`mcu-hal`、`fs-bare`、`net-bare`、`rtos`、`vmm`、`kvm`/`hvf`（FFI）、`lin-os`、`mqtt`、`coap`、`modbus`、`can`、`opcua`、`s7comm`、`energy`、`nmea`、`uds`、`iso7816`、`pcsc`/`serial`/`ble`（FFI）、`tsdb-ring`（见 `edge-aiot-replay`、`LinScope`） | 纯 Lin BLE / 传感器驱动 |
| [**安全与密码学**](#安全与密码学) | 🟢 可用 | 内置 `std.crypto`/`std.tls`/`std.hash`、`jwt`、`oauth2`、`auth-extra`、`authz`、`ldap`、`captcha`、`webauthn`、`argon2`、`keyring`、`asn1`、`rsa`、`gm`、`tlcp`、`pqc`、`tls`、`acme`、`bastion`（零信任堡垒机） | 第三方密码审计、HSM/PKCS#11 |
| [**云原生与分布式系统**](#云原生与分布式系统) | 🟢 可用 | 零 libc `FROM scratch` Linux 单文件、M:N 并发、`std.log`、`prometheus`、`otel`、`nats`、`kafka`、`amqp`、`queue`、`cache`、`resilience`、`cron`、`smtp`、`imap`、`dns`、`ssh`、`raft`、`service`、`flags`、`erasure`、`net-pkt`、`oci`、`breeze`、`etcd`、`nacos`、`k8s`、`aws`、`fsnotify`、`supervisor`、`cmdkit`、`sysinfo`、`protobuf`、`grpc` | — |
| [**移动应用开发**](#移动应用开发) | 🟡 早期 | 零 NDK/Xcode 直出 Android（16KB `.so`）、OHOS、iOS 与模拟器（`.a`/`.dylib`）、`bridge-core`、`android-bridge`（JNI/Kotlin）、`ios-bridge`（Swift/XCFramework）、`ohos-bridge`（ArkTS/NAPI）生成器与起始模板（见 `secure-core-multiplatform`） | 移动端 UI 绑定 / 应用示例 |
| [**桌面应用与 GUI**](#桌面应用与-gui) | 🟡 早期 | 原生可执行文件、C FFI 宿主互操作、`grove.webview`、`grove-webview`（FFI 原生 WebView）、`window`（FFI）、`glfw`、`dialogs`、`gui`、`gui-kit`、`ime`、`svg`、`icons`、`diagram`、`font`、`text`（见 `local-ai-desk`、`星际打字员`） | 纯 Lin 原生窗口后端、复杂文本塑形 |
| [**数据、AI 与科学计算**](#数据ai-与科学计算) | 🟢 可用 | `core.math`、`decimal`（BigInt 与 Decimal）、`orderbook`（确定性 L2/L3 撮合引擎）、`linalg`（向量/矩阵/张量、LU/QR/Cholesky/特征值）、`tensor`（步长 N 维张量、GEMM、Safetensors/NPY）、`dataframe`（DataFrame/Series、CSV/NDJSON、Parquet Pro）、`arrow`（列式 IPC 与计算内核）、`chart`（SVG/PNG 图表）、`report`（声明式 BI 报表引擎）、`tiktoken`（BPE 分词器）、`vec-index`（Flat/HNSW/SQ8 RAG）、`expr`（安全规则引擎）、`mcp`（MCP SDK）、`agent`（AI Agent 编排）、`csv`、`std.json`、`std.rand`、`llm`（OpenAI 兼容客户端）、`llama`（`llama.cpp`）、`onnxruntime` | GPU 张量加速 |
| [**数据库与存储**](#数据库与存储) | 🟢 可用 | `db`、`orm`、`storage`、`migrate`、`crdt`、`postgres`、`mysql`、`mongo`、`sqlite`（FFI）、`duckdb`（FFI）、`kv`、`lindb`、`sql-builder`、`redis`、`lin-redis`、`memcached`、`clickhouse`、`search`、`s3`、`lin-s3` | 纯 Lin DuckDB 客户端 |

**图例**

- **就绪度：** `🟢 可用`（可直接用于实用项目） · `🟡 早期`（核心能力或真实案例已跑通，关键包仍在补齐） · `🟠 实验阶段`（具备编译器/FFI/基础原语，缺少高层库） · `⚪ 空白`（暂无公开生态包，欢迎填补）
- **条目状态：** `⚪ 待认领`（开放认领） · `🟡 开发中`（已有人推进） · `🔴 受阻`（等待编译器/`std` 能力）
- **归属：** `std`（内置标准库） · `pkg`（`packages` 第三方包） · `gen`（Source Generator 插件） · `ffi`（C/原生绑定） · `tool`（编辑器/CLI 工具）

---

## 生态分层

为避免重复造轮子并保持长期兼容，社区生态按五层架构（`L0`–`L4`）协同演进。`L1` 纯底层保持对齐 `std` 风格，既可长期独立维护，也可按需吸纳进 `std` / `grove`；`L3` 上层一律基于 `L0` + `L2` 兼容接口构建：

```text
L0  官方底座（core / std）
    ── core.{alloc,simd,bits,audit} / std.{io,net,crypto,tls,http,json,serde,testing}
    ═══ 兼容 Trait 契约墙（std.io.Reader/Writer、Codec、DbDriver、ImageCodec、Compressor）═══

L1  准标准纯底层（零/极简依赖、纯 Lin、优先 @NoGC、API 对齐 std 风格）
    • 标识/数值/时间/文本：url, uuid, ulid, semver, decimal, tzdb, cron, glob, regex, diff, encoding, bytes, router, stdio, table, progress, vt100, json-schema, text-rope, ua, validator, sanitize, magic-mime
    • 数据格式与压缩：toml, yaml, csv, xml, msgpack, protobuf, cbor, gzip, lz4, brotli, zstd-pure, tar, zip
    • 密码扩展与算法：asn1, pqc, argon2, gm, blake3, hpke, rsa, ip-trie, erasure, net-pkt, raft, vecmath, linalg, noise, pathfinding, ecs
    • 并发与元编程基础：cache, resilience, supervisor, gen-kit, bridge-core

L2  核心引擎与统一抽象层（L3 唯一稳定依赖面，下层可热插拔 纯Lin / std / FFI）
    • 连接与传输引擎：smart-socket, smart-http, tls, tlcp, ws, grpc (HTTP/2), quic, rudp, smux, lin-link, webrtc
    • 数据存储门面：storage, db (DbDriver 契约), sql-builder, orm, kv, vec-index, dataframe, crdt, arrow, orderbook
    • 多媒体/图形/UI 门面：image (ImageCodec 契约), audio (AudioCodec 契约), audio-mixer, media, mp3, video, player, draw2d, font, text, gui, gui-kit, svg, icons, diagram, ime, geo, gltf, render3d, physics2d, physics3d, tensor, pointcloud
    • 裸机内核与语言：fs-bare, net-bare, rtos, vmm, i18n, pinyin
    • 前端与端侧桥接：web -> loom; loom-ui, ios-bridge, android-bridge, ohos-bridge (实现 bridge-core)

L3  纯上层领域协议与应用库（严格基于 L0 + L2 兼容接口）
    • 数据库/中间件/云：redis, postgres, mysql, mongo, memcached, clickhouse, migrate, kafka, nats, mqtt, amqp, queue, webhook, etcd, k8s, nacos, aws, s3, search, smtp, imap, dns, ssh, acme, git, service, config, flags, oauth2, jwt, webauthn, auth-extra, authz, ldap, captcha, keyring, otel, prometheus, cdp, coap, modbus, can, opcua, s7comm, energy, nmea, uds, iso7816, rtsp, gb28181, graphql, engine-io, socket-io, mmdb
    • 文档/终端/AI/Web 应用：markdown, highlight, ssg, xlsx, docx, pptx, pdf, pdf-gen, barcode, chart, report, ansi, prompt, console, tui, repl, llm, mcp, agent, tiktoken, openapi, expr, faker, fsnotify, cmdkit, sysinfo, dotenv, cli-gen, derive, web-kit
    • 游戏/边缘与单机服务：anim, input, tilemap, replay, tsdb-ring, mcu-hal, smart-mqtt
    • 开箱扩展套件（统一门面）：grove

L4  FFI 底层绑定 & 工具链/IDE（与纯 Lin 严格隔离，实现 L2 Trait 供上层可选加速）
    • FFI 绑定（统一走 dynload）：dynload, bindgen, sqlite, duckdb, zstd, jpeg, webp, ffmpeg, video-hw, miniaudio, openal, raylib, sdl3, glfw, window, gfx-ffi, wgpu, dialogs, grove-webview, godot, llama, onnxruntime, kvm, hvf, pcsc, serial, ble, dts, lin-tls, lin-grpc
    • 独立系统与服务：edge, arbor, bastion, lindb, lin-redis, lin-s3, media-hub, acorn, breeze, lin-os, oci, oakbox
    • 工具/插件/生态仓：tree-sitter-lin, zed-lin, intellij-lin, lin.nvim, vite-plugin-lin, lin-audit, create-lin, lin-pkg-template, awesome-lin, skills, .github
```

> **FFI 扫描豁免与同层依赖铁律**：`web` 使用 `@Extern("__lin_web_*")` 做 JS/WASM 宿主互操作，不属于 C 动态库 FFI；`bindgen` 与 `lin-audit` 仅在代码生成模板或审计规则字符串中包含 FFI 关键字，二者均保持纯 Lin。同层模块严禁双向互引或成环，共享逻辑必须下沉至更低层底座，单向同层边须严格遵循「高抽象 → 低抽象」（可通过 `python3 scripts/check_lv.py --root ..` 校验）。

---

## 目录

- [生态目标与验收标准](#生态目标与验收标准)
- [生态分层](#生态分层)
- [官方与核心](#官方与核心)
- **行业领域**
  - [CLI 与开发工具](#cli-与开发工具)
  - [编辑器与工具链](#编辑器与工具链)
  - [Web 与后端服务](#web-与后端服务)
  - [数据库与存储](#数据库与存储)
  - [云原生与分布式系统](#云原生与分布式系统)
  - [Web 前端与 WebAssembly](#web-前端与-webassembly)
  - [移动应用开发](#移动应用开发)
  - [桌面应用与 GUI](#桌面应用与-gui)
  - [游戏、图形与音频](#游戏图形与音频)
  - [嵌入式、物联网与裸机](#嵌入式物联网与裸机)
  - [数据、AI 与科学计算](#数据ai-与科学计算)
  - [安全与密码学](#安全与密码学)
- **跨领域基础库**
  - [配置与序列化](#配置与序列化)
  - [文本、解析与标识符](#文本解析与标识符)
  - [压缩与归档](#压缩与归档)
  - [Source Generator](#source-generator)
  - [FFI 与动态加载](#ffi-与动态加载)
- [实战案例](#实战案例)
- [如何参与贡献](#如何参与贡献)

---

## 官方与核心

- [linlang-dev/lin](https://github.com/linlang-dev/lin) — 自举的 Lin 编译器、运行时、`core` 与 `std` 标准库及 CLI 工具链（22 个目标平台，零外部链接器）。
- [linlang-dev/packages](https://github.com/linlang-dev/packages) — 官方静态包索引，驱动 `lin search`、`lin info`、`lin add` 与 `lin publish`。
- **标准库（`std`）** — 内置 `alloc`、`cli`、`encoding`、`ffi`、`fs`、`gen`、`hash`、`hot`、`http`、`json`、`log`、`net`、`os`、`path`、`rand`、`runtime`、`strings`、`sync`、`testing`、`time`。（[API 文档](https://linlang-dev.github.io/lin/docs/)）
- **零 OS 核心库（`core`）** — 内置 `arch`、`atomic`、`bits`、`buf`、`embed`、`fmt`、`math`、`mem`、`mmio`、`sync`，面向 `bare` 与 `@NoGC` 场景。

---

## CLI 与开发工具

### 已有

- **`std.cli`** `(std)` — 内置命令行参数解析。
- **`std.log`** `(std)` — 内置结构化日志。
- [lin-community/stdio](https://github.com/lin-community/stdio) `(pkg)` — 零依赖纯 Lin 高人体工学控制台 I/O 库，提供流式 `Scanner`、类型安全 `Formatter`、缓冲 `Writer` 与可测试交互提示。`lin add lin-community/stdio`
- [lin-community/console](https://github.com/lin-community/console) `(pkg)` — 纯 Lin 富终端统一输入输出门面：整合 `stdio`、`ansi`、`prompt`、`table` 与 `progress`，支持 `NO_COLOR`/非 TTY 自动降级与无头 `Memory` 单测。`lin add lin-community/console`
- [lin-community/ansi](https://github.com/lin-community/ansi) `(pkg)` — 零依赖 ANSI 终端颜色、24 位真彩色与转义序列剥离。`lin add lin-community/ansi`
- [lin-community/table](https://github.com/lin-community/table) `(pkg)` — 零依赖终端表格与列对齐排版库，支持 ANSI 颜色序列、中日韩宽字符对齐与多种边框样式。`lin add lin-community/table`
- [lin-community/progress](https://github.com/lin-community/progress) `(pkg)` — 零依赖终端进度条、高精度平滑进度渲染、吞吐率/剩余时间估算与加载动画（Spinner）库。`lin add lin-community/progress`
- [lin-community/prompt](https://github.com/lin-community/prompt) `(pkg)` — 纯 Lin 交互式 CLI 提示与 TUI 组件库（Input、Password、Confirm、Select、MultiSelect、FuzzySelect），支持 VT100/ANSI 按键解码与无头测试。`lin add lin-community/prompt`
- [lin-community/tui](https://github.com/lin-community/tui) `(pkg)` — 零依赖纯 Lin 全屏终端 UI 框架：Elm 单向数据流、2D `ScreenBuffer` ANSI 差分渲染与 Sans-IO VT100/SGR 鼠标输入解码。`lin add lin-community/tui`
- [lin-community/vt100](https://github.com/lin-community/vt100) `(pkg)` — 纯 Lin 零依赖 VT100/xterm-256color/24-bit 真彩终端仿真核，支持流式 UTF-8、CJK 宽字符、备用屏、滚动区域与有界回滚环。`lin add lin-community/vt100`
- [lin-community/repl](https://github.com/lin-community/repl) `(pkg)` — 纯 Lin 双模式可嵌入 REPL：支持持久化 `expr` 求值、多行括号/引号配平、元命令、历史检索与隔离临时模块 `:lin` 增量代码片执行。`lin add lin-community/repl`
- [lin-community/git](https://github.com/lin-community/git) `(pkg)` — 纯 Lin 实现的 Git 核心引擎：SHA-1 对象存储、zlib 编解码、Packfile v2 与 `.idx` v2（含 `OFS_DELTA`/`REF_DELTA` 还原）、DIRC index v2/v3、引用与 rev-parse、树差异对比及 Smart HTTP pkt-line 协议。`lin add lin-community/git`
- [lin-community/create-lin](https://github.com/lin-community/create-lin) `(tool)` — 零依赖离线 Lin 项目脚手架 CLI，内置 `api`、`crud`、`fullstack`、`desktop`、`tui` 与 `mcp` 预设模板。`lin install lin-community/create-lin`
- [lin-community/ssg](https://github.com/lin-community/ssg) `(pkg)` — 纯 Lin 静态站点生成器，整合 `markdown` 与 `highlight`，支持 sitemap/RSS 与防符号链接穿越静态复制。`lin add lin-community/ssg`
- [lin-community/faker](https://github.com/lin-community/faker) `(pkg)` — 确定性的零依赖假数据生成库（支持 `en` / `zh-CN`），使用注入式 RNG。`lin add lin-community/faker`

---

## 编辑器与工具链

### 已有

- **`lin lsp` 与 VS Code 插件** `(tool)` — 内置语言服务器（跳转定义、引用、重命名、补全、`@When` 灰显）与 `.vsix` 插件，随 [Lin Releases](https://github.com/linlang-dev/lin/releases/latest) 发布。
- **`lin fmt` / `lin test` / `lin bench` / `lin doc`** `(tool)` — 格式化、并行缓存测试运行器、基准测试与离线 HTML/Markdown API 文档生成。
- **`lin toolchain` / `lin self update` / `lin search --pure`** `(tool)` — 内置多版本工具链管理（支持 `[package].lin` 透明委派）、SHA-256 校验原地自更新与纯 Lin 包检索。
- [lin-community/tree-sitter-lin](https://github.com/lin-community/tree-sitter-lin) `(tool)` — `.lin` 与 `.lins` 契约（`grammars/lins`）双 Tree-sitter 语法定义及编辑器查询文件（`highlights`、`folds`、`indents`、`locals`、`tags`），已通过编译器与标准库源码解析验证。
- [lin-community/lin-pkg-template](https://github.com/lin-community/lin-pkg-template) `(tool)` — 用于创建、测试与发布 Lin 社区包的官方 GitHub 模板仓库。
- [lin-community/bindgen](https://github.com/lin-community/bindgen) `(tool)` — 纯 Lin 实现的 C 头文件到 `std.ffi` 绑定生成器，支持内置 C 解析器与 Clang AST JSON 双前端及静态 `@Extern` / 动态 `CFunc` 双输出模式。`lin add lin-community/bindgen`
- [lin-community/skills](https://github.com/lin-community/skills) `(tool)` — 官方社区 Agent Skills（`SKILL.md`）集合，帮助 AI 编程助手遵循 Lin 包发布（`packages`）与生态收录（`awesome-lin`）流程。
- [lin-community/lin.nvim](https://github.com/lin-community/lin.nvim) `(tool)` — 官方社区 Neovim 插件（内置 `lin lsp`、Tree-sitter 查询、文件类型默认配置与 CLI 命令）。
- [lin-community/zed-lin](https://github.com/lin-community/zed-lin) `(tool)` — Zed 编辑器 Lin 与 Lin Spec（`.lins`）语言扩展（双 Tree-sitter 语法高亮与 `lin lsp`）。
- [lin-community/intellij-lin](https://github.com/lin-community/intellij-lin) `(tool)` — JetBrains IDE 的 Lin 与 Lin Spec（`.lins`）语言插件（原生语法与语法糖高亮、基于 LSP4IJ 的 `lin lsp` 集成、`lin.toml`/`import`/`@Embed`/`prelude` 跳转、已使用/未使用与 `var` 可变变量区分以及 Gutter 运行/测试/`lin spec verify` 入口）。
- [lin-community/lin-audit](https://github.com/lin-community/lin-audit) `(pkg, tool)` — 纯 Lin 工作区清单、纯 Lin 边界、密钥泄漏与行为差分（`diff`）审计工具（支持 JSON/SARIF 输出）。`lin install lin-community/lin-audit`
- [lin-community/cdp](https://github.com/lin-community/cdp) `(pkg)` — 纯 Lin Chrome DevTools Protocol（CDP）客户端，支持环回 HTTP Target 发现与 WebSocket JSON-RPC 通信。`lin add lin-community/cdp`
- [lin-community/oakbox](https://github.com/lin-community/oakbox) `(pkg, tool)` — 100% 纯 Lin 确定性验证沙盒：BLAKE3+SHA-256 世界快照、零 FFI SQLite3+WAL 与 `bplist00` 差分、HTTP/TCP 故障代理、差分缩减与二分、19 工具 stdio MCP Server、`oakbox.toml` 编排、出站 Mesh 与[官方站点](https://lin-community.github.io/oakbox/)。`lin install lin-community/oakbox`

---

## Web 与后端服务

### 已有

- **`std.net`** `(std)` — TCP/UDP 套接字与纯 Lin DNS，基于异步 IOCP/epoll/kqueue。
- **`std.http`** `(std)` — 轻量 HTTP 客户端与服务端。
- [lin-community/router](https://github.com/lin-community/router) `(pkg)` — 面向 `std.http` 的零依赖 HTTP 路由器与中间件库，支持路径参数、通配符与路由分组。`lin add lin-community/router`
- [lin-community/url](https://github.com/lin-community/url) `(pkg)` — 纯 Lin 实现的 RFC 3986 URL、Query 参数、百分号编解码与表单解析库。`lin add lin-community/url`
- [lin-community/ws](https://github.com/lin-community/ws) `(pkg)` — 纯 Lin 实现的 RFC 6455 WebSocket 帧编解码、握手校验、分片重组与客户端/服务端库。`lin add lin-community/ws`
- [lin-community/tls](https://github.com/lin-community/tls) `(pkg)` — 可编程纯 Lin RFC 8446 TLS 1.3 客户端/服务端、X.509 v3 证书校验、X25519MLKEM768 后量子混合密钥交换与 HTTPS/1.1 客户端。`lin add lin-community/tls`
- [lin-community/grpc](https://github.com/lin-community/grpc) `(pkg)` — 纯 Lin RFC 9113 HTTP/2、RFC 7541 HPACK（含 Huffman 编码）与基于 h2c 的 gRPC 客户端/服务端。`lin add lin-community/grpc`
- [lin-community/grove](https://github.com/lin-community/grove) `(pkg)` — 纯 Lin 一站式高层开发套件（32 个模块）：HTTP/HTTPS 客户端、Web 框架（原生 HTTPS/SSE/WS）、轮转/异步日志、WebView 壳核（`grove.webview`）、统一配置与 CLI 工具箱、日期时间、HTML DOM/选择器、模板、校验、CSV、任务/弹性容错、Cron 调度、JSON Schema、ID、安全文件、密码学、归档、正则、WebSocket、TLS 策略、十进制高精度与嵌入式 KV（`grove.kv`）。`lin add lin-community/grove`
- [lin-community/web-kit](https://github.com/lin-community/web-kit) `(pkg)` — 架在 `grove.web` 之上的纯 Lin 零反射、白盒抗扫描企业级应用骨架框架。`lin add lin-community/web-kit`
- [lin-community/openapi](https://github.com/lin-community/openapi) `(pkg)` — 纯 Lin 零依赖 OpenAPI 3.1 文档构建器：支持严格校验、确定性 JSON 序列化与防 XSS Swagger UI 页面渲染。`lin add lin-community/openapi`
- [lin-community/graphql](https://github.com/lin-community/graphql) `(pkg)` — 零依赖纯 Lin GraphQL 解析器、校验器、扁平 Arena AST 执行器，内置严格深度/别名/复杂度限制。`lin add lin-community/graphql`
- [lin-community/engine-io](https://github.com/lin-community/engine-io) `(pkg)` — 纯 Lin 实现的 Engine.IO v4 服务端传输层：HTTP 长轮询、WebSocket、心跳、二进制消息与 polling 到 WebSocket 升级。`lin add lin-community/engine-io`
- [lin-community/socket-io](https://github.com/lin-community/socket-io) `(pkg)` — 纯 Lin 实现的 Socket.IO v5 服务端事件层：命名空间、房间、事件、确认回调、二进制事件与确定性 Sans-IO 核心。`lin add lin-community/socket-io`
- [lin-community/rudp](https://github.com/lin-community/rudp) `(pkg)` — 纯 Lin 可靠 UDP 会话层：无状态 cookie 握手、包确认、可靠/不可靠通道、RTT/RTO、保活、限速与确定性链路模拟器。`lin add lin-community/rudp`
- [lin-community/smart-socket](https://github.com/lin-community/smart-socket) `(pkg)` — 纯 Lin 高性能 TCP/TLS/UDP 会话引擎：不可变 `SharedBytes` 零拷贝广播、SIMD `ReadBuffer` 扫描、分片有序 UDP 虚拟会话、类型安全 `SwitchableProtocol` 动态协议升级、COW `SessionHub` 快照与原子指标快照。`lin add lin-community/smart-socket`
- [lin-community/smart-http](https://github.com/lin-community/smart-http) `(pkg)` — 纯 Lin 高性能 HTTP/1.1 服务端，基于 `smart-socket`、TLS 1.3/mTLS 与可选国密 TLCP 双证书传输层，内置严格 RFC 9112 请求走私防御、池化 `RequestCtx`、基数树路由与 `SwitchableProtocol` 协议热升级。`lin add lin-community/smart-http`
- [lin-community/quic](https://github.com/lin-community/quic) `(pkg)` — 纯 Lin RFC 9000/9001/9002 QUIC v1、RFC 9114 HTTP/3 与 RFC 9204 QPACK 传输引擎，提供严格 Sans-IO 状态机、包号保护、防放大 Retry、连接迁移与原生 UDP 适配器。`lin add lin-community/quic`
- [lin-community/webrtc](https://github.com/lin-community/webrtc) `(pkg)` — 纯 Lin WebRTC WHIP/WHEP 与 SFU 核心协议库：STUN/ICE-Lite、SDP 协商、DTLS 1.2/1.3、SRTP/SRTCP、RTCP NACK/PLI/FIR 及 RS-FEC 抗丢包恢复。`lin add lin-community/webrtc`
- [lin-community/lin-link](https://github.com/lin-community/lin-link) `(pkg)` — 纯 Lin 弱网打洞与加密传输核心库：零拷贝帧头、X25519 + AES-256-GCM 端到端加密、自适应 RS/XOR FEC、STUN/ICE-lite 无状态防放大 Cookie 及无队头阻塞多路流复用与 AIMD 拥塞控制。`lin add lin-community/lin-link`
- [lin-community/ua](https://github.com/lin-community/ua) `(pkg)` — 零 ReDoS、线性时间 O(n) 的纯 Lin User-Agent 解析库，识别浏览器、内核、操作系统、设备类型、命令行 HTTP 客户端与爬虫，并强制执行输入上限。`lin add lin-community/ua`
- [lin-community/webhook](https://github.com/lin-community/webhook) `(pkg)` — 纯 Lin Standard Webhooks / Svix 兼容签名验签与出站分发库，内置 fail-closed SSRF 防线、指数退避、熔断器与死信队列回调。`lin add lin-community/webhook`
- [lin-community/edge](https://github.com/lin-community/edge) `(pkg, tool)` — 纯 Lin 一体化边缘代理，集成 `smart-http`、`quic` HTTP/3、TLS 1.3/mTLS 与国密 TLCP、WebSocket/gRPC/流式转发、Nacos/etcd 动态上游、OTel 链路追踪、二级 CDN 与 Singleflight 及 Prometheus 指标。`lin add lin-community/edge`
- [lin-community/arbor](https://github.com/lin-community/arbor) `(pkg, tool)` — 根植 Lin 原生的官方全栈 Web 框架（纯 Lin 核心，与 `grove` 一脉相承）：内置单端口四合一（HTTP+WS+SSE+MCP）、编译期零反射 `@Attribute` + `std.gen`、`std.hot` Ed25519 签名热更新、`@Embed` 单二进制 SPA 与滚动迁移、纵向切片、可选三级等保/国密 TLCP/抗量子合规栈与[开发者门户](https://lin-community.github.io/arbor/)。`lin add lin-community/arbor`
- [lin-community/smux](https://github.com/lin-community/smux) `(pkg)` — 纯 Lin 实现的流多路复用协议库，线格式严格兼容 `xtaci/smux` v1/v2，支持 `std.io` 流契约、心跳保活与 v2 窗口流控。`lin add lin-community/smux`
- [lin-community/ip-trie](https://github.com/lin-community/ip-trie) `(pkg)` — 基于扁平 Arena 的纯 Lin 双栈 IPv4/IPv6 CIDR 最长前缀匹配树，查询路径零堆分配。`lin add lin-community/ip-trie`
- [lin-community/mmdb](https://github.com/lin-community/mmdb) `(pkg)` — 纯 Lin MaxMind DB（`.mmdb`）GeoIP 解析器，支持 24/28/32 位记录、IPv6 树内 IPv4 查询与防环限深指针解码。`lin add lin-community/mmdb`
- [lin-community/smart-mqtt](https://github.com/lin-community/smart-mqtt) `(pkg)` — 纯 Lin 单二进制轻量 MQTT 3.1.1/5.0 Broker（Mosquitto 平替 + 可内嵌库）：通配符订阅树、`$SYS` 隔离、Retain/遗嘱、TLS 1.3 与 `SharedBytes` 零拷贝扇出。`lin add lin-community/smart-mqtt`
- [izouxv/lin-tls](https://github.com/izouxv/lin-tls) `(ffi)` — 基于 OpenSSL 3 与 `std.net` 的 TLS 1.2/1.3 客户端与服务端流，支持证书/主机名校验与 ALPN。`lin add izouxv/lin-tls --as tls`
- [izouxv/lin-grpc](https://github.com/izouxv/lin-grpc) `(ffi)` — 基于 OpenSSL 3 与 `nghttp2` 的 HTTP/2 与 gRPC（一元及流式）客户端/服务端库，附带 `protoc-gen-lin` 代码生成器。`lin add izouxv/lin-grpc --as grpc`

---

## 数据库与存储

### 已有

- [lin-community/postgres](https://github.com/lin-community/postgres) `(pkg)` — 纯 Lin PostgreSQL v3.0 协议客户端，支持 SCRAM-SHA-256/MD5 认证、扩展参数化查询、预处理语句、事务与连接池。`lin add lin-community/postgres`
- [lin-community/mysql](https://github.com/lin-community/mysql) `(pkg)` — 纯 Lin MySQL 协议客户端，支持 `mysql_native_password`、`caching_sha2_password`、预处理语句、事务与连接池。`lin add lin-community/mysql`
- [lin-community/mongo](https://github.com/lin-community/mongo) `(pkg)` — 纯 Lin 实现的 MongoDB 8.0+ 驱动，内置 BSON 编解码、SCRAM-SHA-256 认证、有界连接池、CRUD、跨集合批写与快照事务。`lin add lin-community/mongo`
- [lin-community/sqlite](https://github.com/lin-community/sqlite) `(ffi)` — 基于 `std.ffi` 动态加载的 SQLite3 绑定库，支持预处理语句、类型化绑定与事务。`lin add lin-community/sqlite`
- [lin-community/redis](https://github.com/lin-community/redis) `(pkg)` — 基于 `std.net` 的纯 Lin RESP2/RESP3 Redis 客户端库，支持流式编解码、常用命令封装与有界连接池。`lin add lin-community/redis`
- [lin-community/s3](https://github.com/lin-community/s3) `(pkg)` — 纯 Lin S3 兼容对象存储客户端，支持 AWS Signature Version 4 签名、预签名 URL 与 XML 响应解析。`lin add lin-community/s3`
- [lin-community/kv](https://github.com/lin-community/kv) `(pkg)` — 纯 Lin 零依赖嵌入式单文件持久化键值存储（Bitcask 追加日志、WAL、内存哈希索引、在线压缩与 CRC32C 校验）。`lin add lin-community/kv`
- [lin-community/sql-builder](https://github.com/lin-community/sql-builder) `(pkg)` — 纯 Lin 零依赖的类型安全 SQL 查询构建器与确定性版本化迁移规划器，对齐 PostgreSQL、MySQL 与 SQLite 三种方言。`lin add lin-community/sql-builder`
- [lin-community/db](https://github.com/lin-community/db) `(pkg)` — 零 FFI 纯 Lin 统一数据库驱动抽象、连接池与事务管理器（支持 `WithTx` 自动回滚保护）。`lin add lin-community/db`
- [lin-community/orm](https://github.com/lin-community/orm) `(pkg)` — 基于 `db` 的纯 Lin 轻量查询映射与代码生成友好 ORM，支持命名参数绑定与 Fail-Closed 变更保护。`lin add lin-community/orm`
- [lin-community/memcached](https://github.com/lin-community/memcached) `(pkg)` — 零依赖纯 Lin Memcached 文本与二进制协议客户端，内置严格 key/CRLF 校验。`lin add lin-community/memcached`
- [lin-community/clickhouse](https://github.com/lin-community/clickhouse) `(pkg)` — 纯 Lin ClickHouse HTTP 客户端，支持参数化查询、`JSONEachRow`/TSV 编解码与 gzip 批量写入。`lin add lin-community/clickhouse`
- [lin-community/search](https://github.com/lin-community/search) `(pkg)` — 纯 Lin 统一全文检索客户端，覆盖 Meilisearch v1 与 Elasticsearch 8.x，内置严格索引/ID 安全校验。`lin add lin-community/search`
- [lin-community/storage](https://github.com/lin-community/storage) `(pkg)` — 纯 Lin 零依赖存储引擎底座库：`PageIo`/`BlockStore` 跨端 DIP 契约、Clock 缓冲池、CRC32C WAL 与崩溃恢复、零 GC 扁平字节 Arena 以及不可变有序 Segment 与归并压缩。`lin add lin-community/storage`
- [lin-community/migrate](https://github.com/lin-community/migrate) `(pkg)` — 零依赖纯 Lin 数据库滚动迁移引擎，原生支持 `@Embed` `core.embed.Fs`、SHA-256 校验和、分布式迁移锁、脏状态自锁保护与零停机 DDL 静态安检。`lin add lin-community/migrate`
- [lin-community/crdt](https://github.com/lin-community/crdt) `(pkg)` — 纯 Lin 无冲突复制数据类型（CRDT）库：基于 `text-rope` 的 RGA/YATA `TextDoc`、`LwwRegister`、`LwwMap`、`OrSet`、`VectorClock`、二进制 Delta/快照编解码、墓碑 GC 压缩与 `CrdtTransport` 抽象。`lin add lin-community/crdt`
- [lin-community/lindb](https://github.com/lin-community/lindb) `(pkg, tool)` — 纯 Lin 可嵌入单文件关系型数据库与 PostgreSQL v3.0 服务端：基于 `smart-socket`、TLS 1.3/mTLS、槽页 B+Tree、复合索引、外键、子查询、CRC32C WAL 崩溃恢复、MVCC 与 SCRAM-SHA-256。`lin add lin-community/lindb`
- [lin-community/lin-redis](https://github.com/lin-community/lin-redis) `(pkg, tool)` — 纯 Lin 可嵌入内存缓存引擎与独立 RESP2/RESP3 Redis 兼容服务端：基于 `smart-socket`、TLS 1.3/mTLS 复制链路、跳表 ZSet、Streams、PSYNC 故障切换、TTL/LRU 淘汰、AOF、LZ4+CRC32C RDB 快照与 Prometheus/OTel 指标。`lin add lin-community/lin-redis`
- [lin-community/lin-s3](https://github.com/lin-community/lin-s3) `(pkg, tool)` — 纯 Lin S3 兼容对象存储系统：集成 `smart-http` 接入层、流式分段上传、Reed-Solomon 纠删码与 Bit-rot 自愈、AWS SigV4、WORM 对象锁、TLS 1.3/mTLS 与国密 TLCP、Argon2id/TOTP IAM 及内嵌管理后台。`lin add lin-community/lin-s3`
- [lin-community/duckdb](https://github.com/lin-community/duckdb) `(pkg, ffi)` — 基于 `dynload` 动态加载的 DuckDB C API 绑定库，支持预处理语句、Appender 批量写入、事务与 `db.DbConn` 统一适配。`lin add lin-community/duckdb`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 纯 Lin DuckDB 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DuckDB+client) |

---

## 云原生与分布式系统

### 已有

- [lin-community/prometheus](https://github.com/lin-community/prometheus) `(pkg)` — 零依赖 Prometheus 指标收集与文本导出库，支持 `Counter`、`Gauge`、`Histogram`、`Summary`、多维标签与 `std.http` 端点导出。`lin add lin-community/prometheus`
- [lin-community/otel](https://github.com/lin-community/otel) `(pkg)` — 纯 Lin OpenTelemetry SDK（W3C Trace Context、Tracing、Metrics）与 OTLP/HTTP JSON v1.3 导出器。`lin add lin-community/otel`
- [lin-community/nats](https://github.com/lin-community/nats) `(pkg)` — 基于 `std.net` 的纯 Lin NATS 文本协议客户端库，提供解耦的流式编解码器与消息头支持。`lin add lin-community/nats`
- [lin-community/kafka](https://github.com/lin-community/kafka) `(pkg)` — 纯 Lin Apache Kafka 二进制协议客户端，支持 CRC32C、RecordBatch v2、Produce/Fetch/Metadata/Admin/Consumer Group API 与生产者/消费者封装。`lin add lin-community/kafka`
- [lin-community/amqp](https://github.com/lin-community/amqp) `(pkg)` — 纯 Lin AMQP 0-9-1（RabbitMQ）协议编解码与 TCP 客户端，支持字段表、发布确认与消费者。`lin add lin-community/amqp`
- [lin-community/cache](https://github.com/lin-community/cache) `(pkg)` — 纯 Lin 零依赖并发缓存：支持 LRU 与 W-TinyLFU 准入、确定性 TTL、容量硬上限与 Singleflight 请求合并。`lin add lin-community/cache`
- [lin-community/resilience](https://github.com/lin-community/resilience) `(pkg)` — 纯 Lin 零依赖弹性容错原语：确定性重试退避与 FullJitter、三态熔断器、令牌桶与滑动窗口限流器，以及基于 Channel 的并发舱壁。`lin add lin-community/resilience`
- [lin-community/cron](https://github.com/lin-community/cron) `(pkg)` — 纯 Lin 零依赖 Sans-IO Cron 表达式解析器、确定性下一次触发计算与带显式处理器白名单的轻量协程调度器。`lin add lin-community/cron`
- [lin-community/smtp](https://github.com/lin-community/smtp) `(pkg)` — 纯 Lin 实现的 SMTP 客户端：Sans-IO 协议状态机、基于 `tls` 的明文/SMTPS/STARTTLS 传输、PLAIN/LOGIN 认证与 RFC 5322 MIME 构建器。`lin add lin-community/smtp`
- [lin-community/dns](https://github.com/lin-community/dns) `(pkg)` — 纯 Lin 实现的 RFC 1035 DNS 报文编解码库（Sans-IO）及客户端，支持 UDP（EDNS0 与 TC=1 自动回退 TCP）、DoT（RFC 7858）与 DoH（RFC 8484）。`lin add lin-community/dns`
- [lin-community/etcd](https://github.com/lin-community/etcd) `(pkg)` — 纯 Lin etcd v3 gRPC/HTTP2 客户端：KV（`Range`/`Put`/`Delete`/`Txn`）、Lease 租约、长连增量 `WatchStream` 及基于 Lease+Txn CAS 的分布式原子锁。`lin add lin-community/etcd`
- [lin-community/nacos](https://github.com/lin-community/nacos) `(pkg)` — 纯 Lin 服务发现与配置中心客户端，支持 Nacos v2 与 Consul HTTP API、MD5 校验与加权路由。`lin add lin-community/nacos`
- [lin-community/k8s](https://github.com/lin-community/k8s) `(pkg)` — 纯 Lin Kubernetes API 客户端，支持 DNS-1123 校验、有界 NDJSON Watch 流与禁重定向 Bearer 鉴权。`lin add lin-community/k8s`
- [lin-community/aws](https://github.com/lin-community/aws) `(pkg)` — 纯 Lin AWS 核心 SDK，内置通过官方向量对拍的 SigV4 签名与 SQS / DynamoDB / SES 客户端。`lin add lin-community/aws`
- [lin-community/imap](https://github.com/lin-community/imap) `(pkg)` — 纯 Lin IMAP4rev1 Sans-IO 编解码器与客户端，采用扁平 Arena 解析、字面量预算防护与 STARTTLS 缓冲清空。`lin add lin-community/imap`
- [lin-community/fsnotify](https://github.com/lin-community/fsnotify) `(pkg)` — 零依赖纯 Lin 跨平台文件监听库，支持流式 FNV-1a 内容哈希与符号链接阻断防护。`lin add lin-community/fsnotify`
- [lin-community/supervisor](https://github.com/lin-community/supervisor) `(pkg)` — 纯 Lin 进程/任务守护器，支持退避重启策略、锁外生命周期回调与确定性 LIFO 优雅停机。`lin add lin-community/supervisor`
- [lin-community/cmdkit](https://github.com/lin-community/cmdkit) `(pkg)` — 零依赖纯 Lin 命令执行器（参数数组防注入、白名单与 Mock）、端口探测/就绪等待、Sans-IO 监听解析与本地服务启停辅助库。`lin add lin-community/cmdkit`
- [lin-community/sysinfo](https://github.com/lin-community/sysinfo) `(pkg)` — 零依赖纯 Lin 系统监控库，提供有界 Sans-IO `/proc` 解析器与 macOS/Windows 诚实降级。`lin add lin-community/sysinfo`
- [lin-community/raft](https://github.com/lin-community/raft) `(pkg)` — 纯 Lin 零依赖 Sans-IO Raft 共识状态机引擎，支持 PreVote、快速冲突回退、快照压缩与安装、单节点成员变更、`ReadIndex` 与 CRC32C 二进制 RPC 编解码。`lin add lin-community/raft`
- [lin-community/ssh](https://github.com/lin-community/ssh) `(pkg)` — 纯 Lin RFC 4251-4254 SSH-2 客户端库，支持 `mlkem768x25519-sha256` 混合后量子密钥交换与 `curve25519-sha256`、AEAD 加密传输、默认 Fail-Closed `known_hosts`、多路复用会话通道与 SFTP v3。`lin add lin-community/ssh`
- [lin-community/service](https://github.com/lin-community/service) `(pkg)` — 纯 Lin 统一微服务运行时底座：提供 `ServiceChassis` 生命周期、Nacos/etcd 服务发现与客户端负载均衡、熔断/限流/重试治理、Prometheus/OTel 可观测性与零信任 mTLS 策略。`lin add lin-community/service`
- [lin-community/flags](https://github.com/lin-community/flags) `(pkg)` — 纯 Lin 确定性特性开关引擎：集成 `expr` 规则求值、`blake3` 一致性百分比/AB 分桶、前置依赖环检测、`config` 快照与完整求值审计原因。`lin add lin-community/flags`
- [lin-community/queue](https://github.com/lin-community/queue) `(pkg)` — 纯 Lin 分布式后台任务队列：提供 `JobBroker` DIP（Memory/Redis/SQL）、优先级调度、延迟与 Cron 任务、`UniqueKey` 去重、指数退避重试、死信队列、有界工作池与 Prometheus 指标。`lin add lin-community/queue`
- [lin-community/erasure](https://github.com/lin-community/erasure) `(pkg)` — 纯 Lin 零 GC SIMD GF(2^8) Reed-Solomon 纠删码与低延迟包级前向纠错（FEC）单库。`lin add lin-community/erasure`
- [lin-community/net-pkt](https://github.com/lin-community/net-pkt) `(pkg)` — 零 GC 纯 Lin L2-L4 网络数据包解析器、构造器、流五元组检查与 RFC 校验和核心库。`lin add lin-community/net-pkt`
- [lin-community/oci](https://github.com/lin-community/oci) `(pkg)` — 纯 Lin 轻量级 OCI / microVM 容器运行时与镜像解包器，基于 `vmm`、`tar`、`gzip`、`zstd-pure`、`s3`、`fs-bare`、`net-bare` 与 `bytes` 构建。`lin add lin-community/oci`
- [lin-community/breeze](https://github.com/lin-community/breeze) `(tool)` — 超轻量纯 Lin 多协议代理核心，支持 SS2022、Trojan-TLS、SOCKS5、HTTP CONNECT 与后量子 `breeze-mux` 帧多路复用传输，提供单二进制守护进程与 C99 FFI SDK。

---

## Web 前端与 WebAssembly

### 已有

- **WASM32 与 ES Module JS 后端** `(tool)` — 内置 `--target wasm32-wasi`、`wasm32-none` 及 `js` / `js-web` / `js-none`（`.mjs`），支持 `@Export` 与 `@Extern` `globalThis` 互操作。
- [lin-community/dts](https://github.com/lin-community/dts) `(gen)` — 基于 `std.gen` 的纯 Lin TypeScript `.d.ts` 类型声明生成器，面向 WebAssembly 与 ES Module JS 导出。`lin add lin-community/dts`
- [lin-community/vite-plugin-lin](https://github.com/lin-community/vite-plugin-lin) `(tool)` — TypeScript Vite 插件（npm/Node），支持将 Lin 模块编译为 `js-web`、`js-none`、`wasm32-wasi` 与 `wasm32-none`，内置 HMR 与 `.d.ts` 集成。
- [lin-community/web](https://github.com/lin-community/web) `(pkg)` — 零依赖浏览器 Web API 绑定（DOM、事件、Window、Canvas、Fetch、WebSocket、Audio、URL）与原生无头 DOM/SSR 运行时。`lin add lin-community/web`
- [lin-community/loom](https://github.com/lin-community/loom) `(pkg)` — 灵感源自 Vue 3 Vapor Mode 的零 VDOM 细粒度响应式 Web UI 框架，内置 Signals、keyed `For`、`Router`、`.loom` 单文件组件编译器（`loomc`）与热刷新开发服务器。`lin add lin-community/loom`
- [lin-community/loom-ui](https://github.com/lin-community/loom-ui) `(pkg)` — 纯 Lin 零依赖响应式 Web UI 组件库，内置 Lin Cyan 亮/暗双主题 Token、零信任 SSR 转义与运维大盘组件。`lin add lin-community/loom-ui`

---

## 移动应用开发

### 已有

- **零工具链移动端目标** `(tool)` — 内置交叉编译至 Android（`aarch64`/`x86_64`，16KB 对齐 `.so`）、OpenHarmony（`aarch64`/`riscv64`/`loongarch64`）以及 iOS / 模拟器（`.a`/`.dylib`）。
- [lin-community/android-bridge](https://github.com/lin-community/android-bridge) `(gen)` — 基于 `std.gen` 的纯 Lin Android JNI 与 Kotlin 桥接代码生成器，附带 16KB 对齐 `.so` 的 Gradle/NDK 工程模板。`lin add lin-community/android-bridge`
- [lin-community/ios-bridge](https://github.com/lin-community/ios-bridge) `(gen)` — 基于 `std.gen` 的纯 Lin iOS C 头文件、Clang modulemap 与 Swift 桥接代码生成器，附带 SwiftPM 与 XCFramework 工程模板。`lin add lin-community/ios-bridge`
- [lin-community/ohos-bridge](https://github.com/lin-community/ohos-bridge) `(gen)` — 基于 `std.gen` 的纯 Lin OpenHarmony（ArkTS / Node-API）原生桥接代码生成器，附带 HAR 工程模板。`lin add lin-community/ohos-bridge`

---

## 桌面应用与 GUI

### 已有

- [lin-community/window](https://github.com/lin-community/window) `(ffi)` — 基于 `dynload` 动态加载的跨平台原生窗口、事件队列、RGBA8888 软件呈现与渲染表面句柄库（零第三方 C DLL），内置确定性 `MockWindow` 无头后端。`lin add lin-community/window`
- [lin-community/glfw](https://github.com/lin-community/glfw) `(ffi)` — 基于 `std.ffi` 动态加载的 GLFW 3.4 绑定与惯用封装，覆盖跨平台窗口管理、输入回调、剪贴板、多显示器查询与高精度计时。`lin add lin-community/glfw`
- [lin-community/dialogs](https://github.com/lin-community/dialogs) `(ffi)` — 基于 `std.ffi` 动态加载的跨平台原生文件对话框、消息框、桌面通知与系统托盘绑定库。`lin add lin-community/dialogs`
- [lin-community/grove-webview](https://github.com/lin-community/grove-webview) `(ffi)` — 面向 `grove.webview` 的跨平台轻量原生 WebView FFI 插件（WebView2 / WKWebView / WebKit2GTK），基于 `dynload` 动态加载。`lin add lin-community/grove-webview`
- [lin-community/gui](https://github.com/lin-community/gui) `(pkg)` — 纯 Lin 渲染器无关的即时模式跨平台 GUI 库，内置弹性/网格布局引擎、明暗主题、完整控件集、DrawList 命令流与软件 RGBA 光栅化器。`lin add lin-community/gui`
- [lin-community/font](https://github.com/lin-community/font) `(pkg)` — 纯 Lin 实现的 TrueType（`glyf`/`loca`）字体解析、字形轮廓提取与确定性抗锯齿软件光栅化库，支持 `cmap` format 4/12 与严格校验。`lin add lin-community/font`
- [lin-community/text](https://github.com/lin-community/text) `(pkg)` — 纯 Lin 实现的 2D 文本布局与 Skyline 字形图集底座（自动换行、对齐、富文本 span、quad/UV 渲染列表），基于 `font` 包构建。`lin add lin-community/text`
- [lin-community/gui-kit](https://github.com/lin-community/gui-kit) `(pkg)` — 纯 Lin 零依赖原生桌面复合 UI 组件库，内置 `UiSurface` 依赖倒置 Trait 与确定性无头 `SoftwareSurface` 光栅后端。`lin add lin-community/gui-kit`
- [lin-community/ime](https://github.com/lin-community/ime) `(pkg)` — 零依赖纯 Lin 输入法（IME）组合态状态机：严格 UTF-8 字符边界校验、候选词分页导航、死键组合、失焦提交/取消策略与 `ImeHostBridge` 依赖倒置接口。`lin add lin-community/ime`
- [lin-community/svg](https://github.com/lin-community/svg) `(pkg)` — 纯 Lin SVG 1.1/Tiny 解析与序列化库（复用 `xml`）：含 XSS/SSRF 净化器、完整 Path `d` 解析、2D 仿射变换、线性/径向渐变以及 `draw2d`/`image` 光栅化。`lin add lin-community/svg`
- [lin-community/icons](https://github.com/lin-community/icons) `(pkg)` — 纯 Lin 几何矢量图标库（覆盖 8 大分类共 208+ 枚 `.rodata` 图标），提供 `IconProvider` Trait、安全内联 SVG 生成、原始 Path `d` 读取与 `draw2d` 光栅化。`lin add lin-community/icons`
- [lin-community/diagram](https://github.com/lin-community/diagram) `(pkg)` — 纯 Lin 图表与 DAG 自动布局引擎：Sugiyama 分层布局、正交避障连线路由、交互式拾取、流程图/状态机/架构图构建器与 SVG/RGBA 导出。`lin add lin-community/diagram`

---

## 游戏、图形与音频

### 已有

- **`std.hot`** `(std)` — 零 JIT `.lbc` 混合热更新运行时钩子（`LoadPatch`、`OnReload`、`RevertAll`）。
- **`std.ffi`** `(std)` — C ABI 互操作、`@Extern`、`@Export`、`@ReprC` 与 `GcHandle`。
- [lin-community/vecmath](https://github.com/lin-community/vecmath) `(pkg)` — 纯 Lin 实现的 2D/3D/4D 向量、3x3/4x4 变换矩阵、四元数与包围盒几何数学库。`lin add lin-community/vecmath`
- [lin-community/geo](https://github.com/lin-community/geo) `(pkg)` — 纯 Lin GIS 几何模型、WGS84 大地测量、计算几何算法、WKT/GeoJSON/WKB 编解码与 STR R-Tree 空间索引库。`lin add lin-community/geo`
- [lin-community/image](https://github.com/lin-community/image) `(pkg)` — 纯 Lin 多格式图像编解码库（PNG、基线 JPEG 与无损 WebP VP8L）及 RGBA8 像素缓冲处理。`lin add lin-community/image`
- [lin-community/barcode](https://github.com/lin-community/barcode) `(pkg)` — 零依赖纯 Lin ZXing 级二维码（V1-40）与 1D 条码（EAN/UPC/Code128/GS1-128/Code39/Code93/ITF/Codabar）编解码引擎，含 SIMD 自适应二值化、透视畸变定位纠错、业务载荷协议与安全 SVG/ASCII/RGBA 渲染器。`lin add lin-community/barcode`
- [lin-community/gltf](https://github.com/lin-community/gltf) `(pkg)` — 纯 Lin 实现的 glTF 2.0 / GLB 加载器，内置安全上限、访问器解码、节点变换、材质纹理、骨骼蒙皮、关键帧动画、相机与 GPU 无关输出。`lin add lin-community/gltf`
- [lin-community/render3d](https://github.com/lin-community/render3d) `(pkg)` — 纯 Lin 3D 场景图、glTF 蒙皮、BVH 射线拾取、2x2 Quad SIMD 软件光栅化器与 LWG3 WebGPU 二进制命令流编码器。`lin add lin-community/render3d`
- [lin-community/physics3d](https://github.com/lin-community/physics3d) `(pkg)` — 纯 Lin 确定性 3D 刚体物理引擎：动态 SAH BVH 宽相、GJK+EPA 凸体窄相、4 点接触流形裁剪、`@NoGC` SoA 顺序冲量求解器、睡眠岛与空间查询。`lin add lin-community/physics3d`
- [lin-community/pointcloud](https://github.com/lin-community/pointcloud) `(pkg)` — 纯 Lin 3D 点云处理库，内置 KD-Tree/Octree 空间索引、体素降采样、统计离群点去除、Jacobi 法线估计、RANSAC 平面拟合及 PLY/PCD/LAS 编解码器。`lin add lin-community/pointcloud`
- [lin-community/media](https://github.com/lin-community/media) `(pkg)` — 纯 Lin 无 IO 媒体容器解复用/复用库（MP4、WebM、FLV、MPEG-TS、GIF、APNG），内置 SIMD 色彩空间互转（YUV420p/NV12/RGBA）与像素滤镜链。`lin add lin-community/media`
- [lin-community/video](https://github.com/lin-community/video) `(pkg)` — 纯 Lin 零依赖视频编解码核心：IVF/Y4M/MJPEG、BT.601/709 YUV420p/RGBA 互转、RFC 6386 VP8 I/P 帧运动补偿编解码与 H.264 Annex-B NAL/SPS/PPS/Slice 解析器。`lin add lin-community/video`
- [lin-community/player](https://github.com/lin-community/player) `(pkg)` — 纯 Lin 零依赖跨端音视频播放器核，定义 `VideoCodec`/`AudioCodec` 依赖倒置 Trait，内置音频主时钟音画同步、YUV420 转 RGBA8888、三段 EQ 与 LRC 歌词同步。`lin add lin-community/player`
- [lin-community/rtsp](https://github.com/lin-community/rtsp) `(pkg)` — 纯 Lin 零依赖 RTSP 1.0 / RTMP 1.0 / RTP / RTCP / SDP / H.264 FU-A / HTTP-FLV / GB28181 / ONVIF 流媒体与安防推拉流协议核。`lin add lin-community/rtsp`
- [lin-community/gb28181](https://github.com/lin-community/gb28181) `(pkg)` — 纯 Lin GB/T 28181-2016/2022 与 GB 35114 视频监控信令与媒体协议库：Sans-IO SIP、MD5/SHA-256/SM3 Digest 认证、MANSCDP XML、PTZ 编解码、MPEG-PS over RTP 与 `smart-socket` TCP/TLS/TLCP 传输适配器。`lin add lin-community/gb28181`
- [lin-community/media-hub](https://github.com/lin-community/media-hub) `(pkg, tool)` — 纯 Lin 音视频与工业物联网融合中枢，集成 `gb28181`、`webrtc`、HLS MPEG-TS、UDP RTP/RTCP、内嵌 `smart-mqtt`、HTTPS/RTMPS TLS 1.3/mTLS、RTMP/RTSP/HTTP-FLV/LL-HLS、FEC 连麦与 Modbus/TSDB 控制台。`lin add lin-community/media-hub`
- [lin-community/ecs](https://github.com/lin-community/ecs) `(pkg)` — 纯 Lin 零依赖实体组件系统，提供带代际校验的稀疏集组件存储、延迟 `CommandBuffer` 与确定性查询。`lin add lin-community/ecs`
- [lin-community/physics2d](https://github.com/lin-community/physics2d) `(pkg)` — 纯 Lin 确定性 2D 物理库：固定步长推进、O(N) 空间哈希宽相、凸形状窄相与 `@NoGC` 顺序冲量求解器。`lin add lin-community/physics2d`
- [lin-community/pathfinding](https://github.com/lin-community/pathfinding) `(pkg)` — 纯 Lin 网格寻路与导航库（Dijkstra、A*、JPS、Flow Field），内置零分配可复用工作区。`lin add lin-community/pathfinding`
- [lin-community/noise](https://github.com/lin-community/noise) `(pkg)` — 纯 Lin 确定性程序化噪声生成库（Perlin、Simplex、Worley、FBM、Ridged 与域扭曲）。`lin add lin-community/noise`
- [lin-community/tilemap](https://github.com/lin-community/tilemap) `(pkg)` — 纯 Lin 瓦片地图数据模型、Tiled JSON 加载器、位掩码自动拼接与负坐标安全视口裁剪。`lin add lin-community/tilemap`
- [lin-community/anim](https://github.com/lin-community/anim) `(pkg)` — 纯 Lin 缓动函数（`@NoGC`）、关键帧轨道采样与确定性动画事件时间线。`lin add lin-community/anim`
- [lin-community/input](https://github.com/lin-community/input) `(pkg)` — 纯 Lin 渲染器无关的输入状态、动作映射、输入缓冲、土狼时间与标准 `InputEvent` 模型。`lin add lin-community/input`
- [lin-community/replay](https://github.com/lin-community/replay) `(pkg)` — 纯 Lin 确定性 LREP 帧输入二进制录制与回放库，支持 CRC32 校验、可选状态哈希与严格预分配上限防护。`lin add lin-community/replay`
- [lin-community/audio](https://github.com/lin-community/audio) `(pkg)` — 纯 Lin 实现的音频缓冲区、RIFF WAVE、FLAC 无损编解码器、Ogg 容器与 DSP 信号处理管线（滤波、重采样、FFT 与效果器）。`lin add lin-community/audio`
- [lin-community/audio-mixer](https://github.com/lin-community/audio-mixer) `(pkg)` — 纯 Lin 软件混音器，支持多声部复音混音、增益/声像总线、淡入淡出包络与软削波。`lin add lin-community/audio-mixer`
- [lin-community/mp3](https://github.com/lin-community/mp3) `(pkg)` — 基于 `audio` 构建的纯 Lin MPEG-1 Layer III（MP3）音频解码器，内置 `@NoGC` 合成滤波组。`lin add lin-community/mp3`
- [lin-community/raylib](https://github.com/lin-community/raylib) `(ffi)` — 基于 `std.ffi` 动态加载的 Raylib 5 绑定与惯用 2D/3D 图形、输入及音频封装库。`lin add lin-community/raylib`
- [lin-community/sdl3](https://github.com/lin-community/sdl3) `(ffi)` — 基于 `std.ffi` 动态加载的 SDL3 核心绑定与惯用封装，覆盖窗口、事件、2D 渲染、音频与定时器。`lin add lin-community/sdl3`
- [lin-community/wgpu](https://github.com/lin-community/wgpu) `(ffi)` — 基于 `std.ffi` 动态加载的 WebGPU（`wgpu-native`）C API 绑定与惯用 GPU 计算/渲染封装。`lin add lin-community/wgpu`
- [lin-community/gfx-ffi](https://github.com/lin-community/gfx-ffi) `(ffi)` — 基于 `core.ffi` + `std.ffi` 动态加载的跨平台 Vulkan 1.3 与 OpenGL 3.3 Core / 4.6 绑定库，内置纯 Lin 顶点布局、4x4 矩阵工具与高层 GPU 对象封装。`lin add lin-community/gfx-ffi`
- [lin-community/ffmpeg](https://github.com/lin-community/ffmpeg) `(ffi)` — 基于 `dynload` 动态加载的跨平台 FFmpeg（`libavformat`、`libavcodec`、`libavutil`、`libswscale`、`libswresample`）绑定库，内置无头 CI 离线 Mock 后端。`lin add lin-community/ffmpeg`
- [lin-community/video-hw](https://github.com/lin-community/video-hw) `(pkg, ffi)` — 跨平台硬件视频编解码桥接库，基于 `dynload` 动态探测 VideoToolbox、VA-API（`libva`）、NVENC/NVDEC 与 MediaCodec 并实现 `player.VideoCodec`。`lin add lin-community/video-hw`
- [lin-community/webp](https://github.com/lin-community/webp) `(ffi)` — 基于动态加载的 WebP（`libwebp`）图像编解码绑定与惯用封装。`lin add lin-community/webp`
- [lin-community/jpeg](https://github.com/lin-community/jpeg) `(ffi)` — 基于动态加载的 JPEG（`libjpeg-turbo` / TurboJPEG）图像编解码绑定与惯用封装。`lin add lin-community/jpeg`
- [lin-community/openal](https://github.com/lin-community/openal) `(ffi)` — 基于 `std.ffi` 动态加载的 OpenAL 1.1（`OpenAL Soft`）绑定与惯用 3D 空间音频封装。`lin add lin-community/openal`
- [lin-community/miniaudio](https://github.com/lin-community/miniaudio) `(ffi)` — 基于 `std.ffi` 动态加载的 `miniaudio` 绑定与惯用封装，覆盖高阶音频引擎/播放/空间化与低阶音频设备。`lin add lin-community/miniaudio`
- [lin-community/godot](https://github.com/lin-community/godot) `(ffi, gen)` — Godot 4 GDExtension 4.2–4.4 C ABI 开发套件、数学与 Variant 值类型、扩展注册表以及基于 `std.gen` 的绑定与 `.gdextension` 清单生成器。`lin add lin-community/godot`
- [mogud/lin-godot](https://github.com/mogud/lin-godot) — Parcel Shift 实战案例，演示 Godot 4 GDExtension 绑定、代码生成与运行时热更。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 纯 Lin 视频编解码器（H.264/VP9/AV1） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Pure-Lin+video+codecs) |

---

## 嵌入式、物联网与裸机

### 已有

- **`core.arch` / `core.mmio` / `core.sync`** `(std)` — 面向 RV32IMFD、RV64IMFD 与 ARM Cortex-M 的裸机寄存器访问、中断、原子操作与 `@NoGC` 原语。
- [lin-community/draw2d](https://github.com/lin-community/draw2d) `(pkg)` — 零依赖极简 2D 帧缓冲与 `@NoGC` 绘图辅助库，支持 RGB565/RGBA8888/单色位图、裁剪、几何光栅化与内置点阵字体。`lin add lin-community/draw2d`
- [lin-community/mcu-hal](https://github.com/lin-community/mcu-hal) `(pkg)` — 纯 Lin 零 GC 裸机微控制器与开发板硬件抽象层（HAL），内置 STM32F4、ESP32-C3 与 RP2040 驱动及开发板预设。`lin add lin-community/mcu-hal`
- [lin-community/mqtt](https://github.com/lin-community/mqtt) `(pkg)` — 基于 `std.net` 的纯 Lin MQTT 3.1.1 与 MQTT 5.0 协议编解码及客户端库。`lin add lin-community/mqtt`
- [lin-community/coap](https://github.com/lin-community/coap) `(pkg)` — 纯 Lin RFC 7252 CoAP 物联网二进制编解码、RFC 7959 Block1/Block2 选项与 `std.net` UDP 客户端/服务端。`lin add lin-community/coap`
- [lin-community/modbus](https://github.com/lin-community/modbus) `(pkg)` — 零依赖纯 Lin Sans-IO Modbus RTU/TCP 编解码库，核心 CRC-16/MODBUS 与 PDU 标注 `@NoGC`（支持 FC01–FC06、FC15–FC16），并提供可选 `ModbusTcpClient`。`lin add lin-community/modbus`
- [lin-community/can](https://github.com/lin-community/can) `(pkg)` — 纯 Lin `@NoGC` CAN 2.0A/2.0B/CAN-FD 帧编解码与 DBC 信号解析/编码库。`lin add lin-community/can`
- [lin-community/tsdb-ring](https://github.com/lin-community/tsdb-ring) `(pkg)` — 纯 Lin 零依赖 `@NoGC` 边缘时序定长环形压缩缓冲库（Gorilla XOR F64 与 Delta-of-Delta 时间戳变长编码）。`lin add lin-community/tsdb-ring`
- [lin-community/fs-bare](https://github.com/lin-community/fs-bare) `(pkg)` — 零 GC 纯 Lin 裸机写时复制（COW）块文件系统：双槽位原子超级块、CRC32C 校验、坏块跳过表与可选 `storage` `PageIo` 适配。`lin add lin-community/fs-bare`
- [lin-community/net-bare](https://github.com/lin-community/net-bare) `(pkg)` — 基于 `net-pkt` 的零 GC 纯 Lin 裸机 TCP/IP 协议栈：`NetDevice` DIP、ARP 缓存、IPv4/IPv6/ICMP/ICMPv6、UDP 套接字、RFC 9293 TCP 状态机与 DHCPv4 编解码。`lin add lin-community/net-bare`
- [lin-community/rtos](https://github.com/lin-community/rtos) `(pkg)` — 零 GC 确定性纯 Lin 实时操作系统（RTOS）内核核心：O(1) 优先级位图调度器、优先级继承互斥锁、无滴答增量时间轮、有界静态 IPC 原语与软件看门狗。`lin add lin-community/rtos`
- [lin-community/vmm](https://github.com/lin-community/vmm) `(pkg)` — 平台无关纯 Lin 微型虚拟机（microVM）编排器，冻结 `HypervisorBackend` DIP 契约，内置 `GuestMemory`、ELF64/裸内核加载器、VirtIO MMIO v2 设备与离线 `MockHypervisorBackend`。`lin add lin-community/vmm`
- [lin-community/lin-os](https://github.com/lin-community/lin-os) `(pkg)` — 纯 Lin 零 GC 微内核操作系统与 Unikernel 骨架，包含 UEFI/x86_64/AArch64/RISC-V 引导与陷阱抽象、4 级/Sv39 虚拟页表、挂载 `fs-bare` 的 VFS、`net-bare`、`rtos` 调度器、系统调用与交互式 Shell。`lin add lin-community/lin-os`
- [lin-community/opcua](https://github.com/lin-community/opcua) `(pkg)` — 纯 Lin OPC UA 二进制协议（IEC 62541）Sans-IO 编解码器、SecureChannel/Session/Subscription 状态机与 `smart-socket` TCP 传输适配器。`lin add lin-community/opcua`
- [lin-community/s7comm](https://github.com/lin-community/s7comm) `(pkg)` — 纯 Lin 西门子 S7comm / ISO-on-TCP（RFC 1006 TPKT、ISO 8073 COTP、S7 PDU）Sans-IO 编解码器、只读安全保护锁与 `smart-socket` 传输适配器。`lin add lin-community/s7comm`
- [lin-community/energy](https://github.com/lin-community/energy) `(pkg)` — 纯 Lin 电力与能源遥测协议套件：支持 IEC 60870-5-104、DL/T 645-2007 智能电表、OCPP 1.6J/2.0.1 JSON-RPC、IEC 61850 MMS-lite BER/TLV 与 `smart-socket` TCP 适配器。`lin add lin-community/energy`
- [lin-community/nmea](https://github.com/lin-community/nmea) `(pkg)` — 零 GC 纯 Lin 裸机 NMEA 0183 流式解析/格式化器与基于 `can` 的 NMEA 2000（ISO 11783 / J1939）PGN 与 Fast-Packet 多帧编解码库。`lin add lin-community/nmea`
- [lin-community/uds](https://github.com/lin-community/uds) `(pkg)` — 零 GC 纯 Lin 裸机 ISO-TP（ISO 15765-2）、内置只读安全策略锁的 UDS（ISO 14229-1）与基于 `can` 的 OBD-II（SAE J1979）诊断协议库。`lin add lin-community/uds`
- [lin-community/iso7816](https://github.com/lin-community/iso7816) `(pkg)` — 纯 Lin ISO 7816-3/4 智能卡协议核心库：APDU 编解码、ATR 解析、BER-TLV 编解码、`CardTransport` DIP、`CardSession` 分片续传/PIN 校验与 PIV（NIST SP 800-73）公开对象读取。`lin add lin-community/iso7816`
- [lin-community/kvm](https://github.com/lin-community/kvm) `(pkg, ffi)` — 基于 `dynload` 实现 `vmm.backend.HypervisorBackend` 契约的 Linux `/dev/kvm` ioctl 虚拟化后端，提供 x86_64/aarch64 UAPI ioctl 编号与 `kvm_run` 内存布局。`lin add lin-community/kvm`
- [lin-community/hvf](https://github.com/lin-community/hvf) `(pkg, ffi)` — 基于 `dynload` 动态符号解析实现 `vmm.backend.HypervisorBackend` 契约的 macOS Hypervisor.framework 虚拟化后端，无需静态硬链接系统框架。`lin add lin-community/hvf`
- [lin-community/pcsc](https://github.com/lin-community/pcsc) `(pkg, ffi)` — 跨平台 PC/SC 智能卡读卡器传输层，基于 `dynload` 动态加载 `PCSC.framework`、`libpcsclite.so.1` 与 `winscard.dll` 并实现 `iso7816.CardTransport`。`lin add lin-community/pcsc`
- [lin-community/serial](https://github.com/lin-community/serial) `(pkg, ffi)` — 跨平台串口/UART 适配器：提供 `SerialPort` DIP、`LoopbackSerialPort`、NMEA 0183 与 Modbus RTU 帧辅助函数及基于 `dynload` 的 POSIX `termios` / Win32 动态桥。`lin add lin-community/serial`
- [lin-community/ble](https://github.com/lin-community/ble) `(pkg, ffi)` — 跨平台 BLE GATT 中心设备与扫描适配器：支持 16/32/128 位 UUID、AD 结构解析器、扫描过滤、连接状态机、`BleAdapter` DIP、`MockBleAdapter` 与 `dynload` 原生桥接。`lin add lin-community/ble`

---

## 数据、AI 与科学计算

### 已有

- [lin-community/linalg](https://github.com/lin-community/linalg) `(pkg)` — 纯 Lin 实现的稠密向量、矩阵与多维张量线性代数库，支持 LU/QR/Cholesky 分解、线性方程组求解、最小二乘与特征值计算。`lin add lin-community/linalg`
- [lin-community/tensor](https://github.com/lin-community/tensor) `(pkg)` — 纯 Lin 步长 N 维张量库，提供缓存分块 GEMM、神经网络算子与 Safetensors/NPY 编解码器。`lin add lin-community/tensor`
- [lin-community/decimal](https://github.com/lin-community/decimal) `(pkg)` — 纯 Lin 零依赖任意精度 `BigInt` 与金融级 `Decimal` 算术库。`lin add lin-community/decimal`
- [lin-community/orderbook](https://github.com/lin-community/orderbook) `(pkg)` — 纯 Lin 确定性整数 tick L2/L3 金融撮合引擎核心：价格-时间优先、GTC/IOC/FOK/PostOnly、防自成交（STP）、O(1) 撤单/改单、深度与 VWAP 冲击估算，以及二进制快照与事件日志确定性回放。`lin add lin-community/orderbook`
- [lin-community/dataframe](https://github.com/lin-community/dataframe) `(pkg)` — 纯 Lin 实现的列式 `DataFrame`/`Series`、CSV/NDJSON 编解码器与 Apache Parquet Pro 读写库（`RLE_DICTIONARY`、`DATA_PAGE_V2`、RowGroup 统计与谓词下推、Snappy/Gzip/Zstd/LZ4_RAW）。`lin add lin-community/dataframe`
- [lin-community/arrow](https://github.com/lin-community/arrow) `(pkg)` — 纯 Lin Apache Arrow 列式内存格式、零拷贝缓冲区与空值位图、强类型及嵌套数组、`RecordBatch`、Arrow IPC 流/文件编解码与向量化计算内核。`lin add lin-community/arrow`
- [lin-community/chart](https://github.com/lin-community/chart) `(pkg)` — 纯 Lin 数据图表渲染库，支持矢量 SVG 与抗锯齿 PNG 双后端、折线/柱状/面积/散点/饼图、Nice-Number 自动刻度及三套现代主题。`lin add lin-community/chart`
- [lin-community/tiktoken](https://github.com/lin-community/tiktoken) `(pkg)` — 纯 Lin 实现的 O(N log N) BPE 分词器，兼容 OpenAI `cl100k_base` 与 `o200k_base`。`lin add lin-community/tiktoken`
- [lin-community/vec-index](https://github.com/lin-community/vec-index) `(pkg)` — 纯 Lin 嵌入式向量检索引擎，支持 Flat 精确检索、HNSW 图索引、SQ8 标量量化、元数据过滤与 CRC32 快照持久化。`lin add lin-community/vec-index`
- [lin-community/expr](https://github.com/lin-community/expr) `(pkg)` — 纯 Lin 安全表达式与规则引擎：词法器、Pratt 优先级解析器、扁平 Arena AST、栈式字节码编译器与有界 VM。`lin add lin-community/expr`
- [lin-community/mcp](https://github.com/lin-community/mcp) `(pkg)` — 纯 Lin Model Context Protocol（MCP）SDK：Sans-IO JSON-RPC、`McpServer`/`McpClient`、stdio/HTTP-SSE 与严格 schema 校验。`lin add lin-community/mcp`
- [lin-community/agent](https://github.com/lin-community/agent) `(pkg)` — 纯 Lin AI Agent 编排框架：内置 `PolicyGuard` Fail-Closed 规则、Token/步数/工具硬预算、锁外工具调度与可选 KV 记忆。`lin add lin-community/agent`
- [lin-community/llm](https://github.com/lin-community/llm) `(pkg)` — 纯 Lin OpenAI 兼容 LLM HTTP API 客户端，支持对话补全、工具调用、向量嵌入、模型列表与 SSE 流式解析。`lin add lin-community/llm`
- [lin-community/llama](https://github.com/lin-community/llama) `(ffi)` — 基于 `std.ffi` 动态加载的 `llama.cpp` C API 绑定与惯用本地大模型推理封装。`lin add lin-community/llama`
- [lin-community/onnxruntime](https://github.com/lin-community/onnxruntime) `(ffi)` — 基于 `std.ffi` 动态加载的 ONNX Runtime C API 绑定与惯用机器学习推理封装。`lin add lin-community/onnxruntime`

---

## 安全与密码学

### 已有

- **`std.hash`** `(std)` — 内置 CRC32、FNV-1a 与 SHA-256。
- **`std.crypto`** `(std)` — 内置硬件加速密码学原语（AES-GCM、ChaCha20-Poly1305、SHA-256/384/512、HMAC、HKDF、X25519、Ed25519、P-256、RSA 与 X.509）。
- **`std.tls`** `(std)` — 内置 RFC 8446 TLS 1.3 客户端与单证服务端（支持系统根证书加载）。
- [lin-community/jwt](https://github.com/lin-community/jwt) `(pkg)` — 纯 Lin 实现的 RFC 7519/7515/7517 JWT/JWS 签发、恒定时间验签（HS256/384/512、RS256/384/512、PS256/384/512、ES256、EdDSA）、JWKS 解析、声明校验与 Bearer 提取库。`lin add lin-community/jwt`
- [lin-community/argon2](https://github.com/lin-community/argon2) `(pkg)` — 纯 Lin 实现的 RFC 9106 Argon2id/Argon2i/Argon2d 密码哈希与 PHC 字符串格式库。`lin add lin-community/argon2`
- [lin-community/gm](https://github.com/lin-community/gm) `(pkg)` — 纯 Lin 国密套件（SM2、SM3、SM4），支持 HMAC/PBKDF2/HKDF-SM3、SM4 ECB/CBC/CTR/GCM 与 SM2 签名加密。`lin add lin-community/gm`
- [lin-community/pqc](https://github.com/lin-community/pqc) `(pkg)` — 纯 Lin 后量子密码库：FIPS 202（SHA-3、SHAKE）、FIPS 203（ML-KEM-512/768/1024）与 FIPS 204（ML-DSA-44/65/87）。`lin add lin-community/pqc`
- [lin-community/blake3](https://github.com/lin-community/blake3) `(pkg)` — 纯 Lin 实现的 BLAKE3 密码学哈希、带密钥哈希、XOF 与密钥派生库，热路径 `@NoGC` 零堆分配。`lin add lin-community/blake3`
- [lin-community/hpke](https://github.com/lin-community/hpke) `(pkg)` — 纯 Lin 实现的 RFC 9180 混合公钥加密（HPKE）库，支持 DHKEM(X25519, HKDF-SHA256) 与 AES-GCM / ChaCha20-Poly1305。`lin add lin-community/hpke`
- [lin-community/oauth2](https://github.com/lin-community/oauth2) `(pkg)` — 纯 Lin 实现的 Sans-IO OAuth 2.0（RFC 6749 / PKCE / RFC 8628）与 OIDC Core 客户端，内置 JWKS 缓存、ID Token 全量校验与 TLS 1.3 HTTPS 传输层。`lin add lin-community/oauth2`
- [lin-community/auth-extra](https://github.com/lin-community/auth-extra) `(pkg)` — 纯 Lin 实现的 RFC 4226/6238 HOTP/TOTP（含 Base32、`otpauth://` URI、恢复码）与遗留 OpenBSD BCrypt 迁移助手。`lin add lin-community/auth-extra`
- [lin-community/asn1](https://github.com/lin-community/asn1) `(pkg)` — 纯 Lin 零依赖严格 ASN.1 DER/PEM 编解码器，基于扁平 Arena TLV，内置常用 OID，支持 X.509 v3 证书摘要与 PKCS#10 CSR 构建。`lin add lin-community/asn1`
- [lin-community/tlcp](https://github.com/lin-community/tlcp) `(pkg)` — 纯 Lin GM/T 0024 TLCP 国密双证书 SM2/SM3/SM4 安全传输协议，支持可选双向 mTLS 与 GM/T 0009 `SM2Cipher` DER 线格式互通。`lin add lin-community/tlcp`
- [lin-community/acme](https://github.com/lin-community/acme) `(pkg)` — 纯 Lin RFC 8555 ACME v2 客户端，提供 Sans-IO 状态机、EdDSA/ES256 JWS、可插拔 HTTP-01/DNS-01 钩子、CSR 终结与确定性续期判断。`lin add lin-community/acme`
- [lin-community/webauthn](https://github.com/lin-community/webauthn) `(pkg)` — 纯 Lin WebAuthn / Passkeys 服务端验签库，内置恒定时间 challenge/origin 校验、禁重键 CBOR/COSE 与 ES256/RS256/EdDSA 鉴证。`lin add lin-community/webauthn`
- [lin-community/keyring](https://github.com/lin-community/keyring) `(pkg)` — 纯 Lin 加密凭据保险库与 Keyring 抽象，基于 Argon2id 与 AES-256-GCM，支持原子落盘与内存密钥清零。`lin add lin-community/keyring`
- [lin-community/rsa](https://github.com/lin-community/rsa) `(pkg)` — 纯 Lin RSA-2048/3072/4096（PKCS#1 v1.5、PSS、OAEP）与确定性 RFC 6979 ECDSA（P-256、P-384、secp256k1）。`lin add lin-community/rsa`
- [lin-community/authz](https://github.com/lin-community/authz) `(pkg)` — 纯 Lin 统一权限引擎：支持 RBAC、多租户域隔离、ABAC（安全 `expr` 虚拟机）与 ReBAC 关系图，提供 Casbin 风格模型/CSV 加载、原子热更新快照、组合策略与决策审计轨迹。`lin add lin-community/authz`
- [lin-community/ldap](https://github.com/lin-community/ldap) `(pkg)` — 纯 Lin LDAPv3 客户端与 Sans-IO RFC 4511/4515 编解码库，复用 `asn1` 与 `tls`，支持 StartTLS、SASL PLAIN/EXTERNAL、严格过滤器/DN 转义、BER 防炸弹限额与口令内存清零。`lin add lin-community/ldap`
- [lin-community/captcha](https://github.com/lin-community/captcha) `(pkg)` — 纯 Lin 验证码库，基于 `draw2d` 与 `image` 生成扭曲字符、算术题及滑块拼图缺口 PNG，提供无状态 HMAC-SHA256 令牌与有界防重放 `ReplayCache`。`lin add lin-community/captcha`
- [lin-community/bastion](https://github.com/lin-community/bastion) `(pkg, tool)` — 纯 Lin 双模零信任堡垒机，集成 `smart-http` 接入、TLS 1.3/mTLS 与国密 TLCP、RFC 4253 SSH-2 跳板服务端、WebAuthn Passkey 与 TOTP 2FA、零 CDN 控制台及防篡改合规报表导出。`lin add lin-community/bastion`

---

## 配置与序列化

### 已有

- **`std.json`** `(std)` — 内置 JSON 支持，配合零反射 `@Serialize` 代码生成。
- [lin-community/dotenv](https://github.com/lin-community/dotenv) `(pkg)` — 轻量零依赖 `.env` 文件解析与环境变量加载器。`lin add lin-community/dotenv`
- [lin-community/toml](https://github.com/lin-community/toml) `(pkg)` — 纯 Lin 实现的 TOML v1.0 解析器、文档树查询与确定性序列化库。`lin add lin-community/toml`
- [lin-community/csv](https://github.com/lin-community/csv) `(pkg)` — 纯 Lin 实现的 RFC 4180 CSV/TSV 解析器、序列化器与表头字典映射库。`lin add lin-community/csv`
- [lin-community/yaml](https://github.com/lin-community/yaml) `(pkg)` — 纯 Lin 实现的 YAML 1.2 解析器、多文档加载器、序列化器与 JSON 互转库。`lin add lin-community/yaml`
- [lin-community/msgpack](https://github.com/lin-community/msgpack) `(pkg)` — 纯 Lin 实现的 MessagePack 与 RFC 8949 CBOR 二进制序列化编解码及 JSON 互转库。`lin add lin-community/msgpack`
- [lin-community/protobuf](https://github.com/lin-community/protobuf) `(pkg, gen)` — 纯 Lin Protocol Buffers（proto2/proto3）二进制编解码器、`.proto` Schema 解析器与 `std.gen` 源码生成器。`lin add lin-community/protobuf`
- [lin-community/json-schema](https://github.com/lin-community/json-schema) `(pkg)` — 纯 Lin JSON Schema Draft 2020-12 编译器与校验器，采用扁平 Arena、预编译正则与结构化校验错误报告。`lin add lin-community/json-schema`
- [lin-community/cbor](https://github.com/lin-community/cbor) `(pkg)` — 纯 Lin 零依赖 RFC 8949 CBOR 编解码库，支持确定性规范编码、严格 UTF-8 校验与防炸弹硬边界。`lin add lin-community/cbor`
- [lin-community/config](https://github.com/lin-community/config) `(pkg)` — 纯 Lin 分层配置加载器：支持默认值、TOML/YAML/JSON/`.env` 文件、环境变量前缀映射、点路径强类型查询、敏感字段脱敏与防抖原子热重载。`lin add lin-community/config`

---

## 文本、解析与标识符

### 已有

- **`std.strings`** `(std)` — 内置字符串工具与 `StringBuilder`。
- **`std.encoding`** `(std)` — 内置 Hex 与 Base64 编解码。
- [lin-community/bytes](https://github.com/lin-community/bytes) `(pkg)` — 纯 Lin 二进制编解码、大小端读写、ZigZag/Hex 与 ASCII 工具库（`std.bytes` / `core.bits` 的补充）。`lin add lin-community/bytes`
- [lin-community/uuid](https://github.com/lin-community/uuid) `(pkg)` — 纯 Lin RFC 9562 UUID v4/v7 生成与解析器。`lin add lin-community/uuid`
- [lin-community/ulid](https://github.com/lin-community/ulid) `(pkg)` — 纯 Lin 实现的按字典序时间排序 ULID（支持单调递增生成）与 NanoID 短标识符库。`lin add lin-community/ulid`
- [lin-community/semver](https://github.com/lin-community/semver) `(pkg)` — 纯 Lin SemVer 2.0.0 解析、比较与版本约束匹配。`lin add lin-community/semver`
- [lin-community/glob](https://github.com/lin-community/glob) `(pkg)` — 纯 Lin 实现的 Glob 通配符匹配库，支持 `*`、`**`、`?`、字符类、花括号分支与目录遍历匹配。`lin add lin-community/glob`
- [lin-community/markdown](https://github.com/lin-community/markdown) `(pkg)` — 纯 Lin 实现的 CommonMark 与 GFM Markdown AST 解析器、防 XSS HTML 渲染器与目录提取库。`lin add lin-community/markdown`
- [lin-community/regex](https://github.com/lin-community/regex) `(pkg)` — 基于 Thompson NFA 与 PikeVM 的纯 Lin 零依赖线性时间正则表达式引擎。`lin add lin-community/regex`
- [lin-community/xml](https://github.com/lin-community/xml) `(pkg)` — 纯 Lin 零依赖 XML 1.0 拉取式解析器、扁平 Arena DOM 与严格转义写入器，默认彻底禁用 DTD/ENTITY 展开。`lin add lin-community/xml`
- [lin-community/encoding](https://github.com/lin-community/encoding) `(pkg)` — 纯 Lin 零依赖字符集转码（ASCII、Latin-1、Windows-1252、UTF-16LE/BE、GBK、GB18030）与 Unicode NFC/NFD 规范化库。`lin add lin-community/encoding`
- [lin-community/diff](https://github.com/lin-community/diff) `(pkg)` — 纯 Lin 线性空间 Myers O(ND) 差异库，支持 Unified Diff 解析与应用及行/词/字符级对比。`lin add lin-community/diff`
- [lin-community/pdf-gen](https://github.com/lin-community/pdf-gen) `(pkg)` — 纯 Lin 只写 PDF 1.4 生成器，支持 FlateDecode、Standard-14 与 TrueType Type0/CIDFontType2 中文字体嵌入、自动分页表格、矢量图形与图像 XObject。`lin add lin-community/pdf-gen`
- [lin-community/pdf](https://github.com/lin-community/pdf) `(pkg)` — 纯 Lin 实现的 PDF 解析器，支持传统 XRef/交叉引用流/对象流与增量更新、6 类流滤镜（含 PNG/TIFF Predictor 与 JPEG）、ToUnicode CMap 中英文文本与坐标提取、书签、元数据与基础 AcroForm 读取。`lin add lin-community/pdf`
- [lin-community/xlsx](https://github.com/lin-community/xlsx) `(pkg)` — 纯 Lin 实现的 OOXML `.xlsx` 读写库，支持稀疏单元格存储、sharedStrings 去重与有界 ZIP/XML 安全解析。`lin add lin-community/xlsx`
- [lin-community/tzdb](https://github.com/lin-community/tzdb) `(pkg)` — 零依赖纯 Lin IANA 时区数据库、POSIX TZ 规则计算与 RFC 8536 TZif v2/v3 解析器（`@NoGC` 偏移查询）。`lin add lin-community/tzdb`
- [lin-community/highlight](https://github.com/lin-community/highlight) `(pkg)` — 纯 Lin 语法高亮库，输出防 XSS 亮/暗 HTML 与 24 位 ANSI（尊重 `NO_COLOR`）终端着色。`lin add lin-community/highlight`
- [lin-community/text-rope](https://github.com/lin-community/text-rope) `(pkg)` — 纯 Lin 零依赖平衡 AVL Piece-Tree 大文本编辑核，支持 UTF-8 字符边界安全、行号映射、跨片段 KMP 检索与有界 Undo/Redo。`lin add lin-community/text-rope`
- [lin-community/validator](https://github.com/lin-community/validator) `(pkg)` — 可组合的纯 Lin 字段校验库，支持结构化多错误收集，内置邮箱、URL、IPv4/IPv6/CIDR、UUID、ISO 日期、Luhn、Decimal 范围、正则、中国大陆手机号、身份证与统一社会信用代码校验。`lin add lin-community/validator`
- [lin-community/sanitize](https://github.com/lin-community/sanitize) `(pkg)` — 纯 Lin 白名单 HTML 净化器，内置 Strict、UGC 与 RichText 策略、自定义 `PolicyBuilder`、URL 协议防护、CSS 子集过滤及嵌套深度与体积上限保护。`lin add lin-community/sanitize`
- [lin-community/magic-mime](https://github.com/lin-community/magic-mime) `(pkg)` — 纯 Lin 零依赖 `@NoGC` 文件头魔数类型嗅探与防伪造/防多态上传校验库。`lin add lin-community/magic-mime`
- [lin-community/i18n](https://github.com/lin-community/i18n) `(pkg)` — 纯 Lin 国际化（i18n）库：支持 BCP-47 语言标签解析与回退链、CLDR 复数规则、安全命名插值与 TOML/JSON/KV/`@Embed` 资源包加载。`lin add lin-community/i18n`
- [lin-community/pinyin](https://github.com/lin-community/pinyin) `(pkg)` — 零依赖纯 Lin 汉字转拼音库：内置 3,774 个 GB2312/常用汉字读音表、220+ 多音字词组 Trie 消歧、5 种输出风格及 `PinyinMatcher` 拼音前缀/首字母搜索。`lin add lin-community/pinyin`
- [lin-community/docx](https://github.com/lin-community/docx) `(pkg)` — 纯 Lin OOXML `.docx`（WordprocessingML）读写库，复用 `zip`、`xml`、`image`、`chart` 与 `bytes`，支持富文本样式、标题、列表、表格、DrawingML 图片/图表、页眉页脚、超链接、元数据及 zip-slip/XXE 防护。`lin add lin-community/docx`
- [lin-community/pptx](https://github.com/lin-community/pptx) `(pkg)` — 纯 Lin OOXML `.pptx`（PresentationML）读写库，复用 `zip`、`xml`、`image`、`chart` 与 `bytes`，支持 16:9/4:3 幻灯片、母版与版式、富文本文本框、形状、表格、嵌入图片/图表、演讲者备注、元数据及 zip-slip/XXE 防护。`lin add lin-community/pptx`
- [lin-community/report](https://github.com/lin-community/report) `(pkg)` — 纯 Lin 声明式 BI 报表引擎：串联 `dataframe`、`decimal`、`chart`、`barcode`、`icons`、`xlsx`、`pdf-gen` 与 `table`，支持分带布局、水印、动态分页、精确聚合与 XLSX/PDF/HTML/Table 渲染器。`lin add lin-community/report`

---

## 压缩与归档

### 已有

- [lin-community/tar](https://github.com/lin-community/tar) `(pkg)` — 纯 Lin 实现的 POSIX ustar 兼容 tar 归档读写、长路径扩展与安全目录解压库。`lin add lin-community/tar`
- [lin-community/gzip](https://github.com/lin-community/gzip) `(pkg)` — 纯 Lin 实现的 RFC 1951 DEFLATE、RFC 1950 zlib 与 RFC 1952 gzip 压缩与解压缩库。`lin add lin-community/gzip`
- [lin-community/zip](https://github.com/lin-community/zip) `(pkg)` — 纯 Lin 实现的 ZIP 归档读写库，支持 Store 与 Deflate 压缩。`lin add lin-community/zip`
- [lin-community/lz4](https://github.com/lin-community/lz4) `(pkg)` — 纯 Lin 零依赖 LZ4 块与帧压缩解压库（内置 xxHash32 校验）。`lin add lin-community/lz4`
- [lin-community/zstd](https://github.com/lin-community/zstd) `(ffi)` — 基于动态加载的 Zstandard（`libzstd`）绑定与惯用压缩/解压封装库。`lin add lin-community/zstd`
- [lin-community/zstd-pure](https://github.com/lin-community/zstd-pure) `(pkg)` — 纯 Lin RFC 8878 Zstandard（`zstd`）压缩与解压库（内置 XXH64 校验）。`lin add lin-community/zstd-pure --as zstd`
- [lin-community/brotli](https://github.com/lin-community/brotli) `(pkg)` — 纯 Lin 零依赖 RFC 7932 Brotli 解压器与 LZ77/Huffman 压缩器。`lin add lin-community/brotli`
- [lin-community/acorn](https://github.com/lin-community/acorn) `(pkg, tool)` — 可自愈的纯 Lin 现代归档库与 CLI：支持 ACRN 分块/固实多算法压缩（Zstd/LZ4/Brotli/Gzip/Store）、硬件 AES-256-GCM + Argon2id + BLAKE3 认证加密、Reed-Solomon 恢复记录、Zip/Tar 兼容、跨平台桌面右键集成与[项目主页](https://lin-community.github.io/acorn/)。`lin add lin-community/acorn`

---

## Source Generator

### 已有

- **`std.gen`** `(std)` — 第三方纯 Lin 代码生成器 SDK（在 `lin.toml` 中通过 `[[generators]]` 注册）。
- **`@Serialize`** `(std)` — 内置零反射 JSON `ToJson` / `FromJson` 代码生成。
- [lin-community/derive](https://github.com/lin-community/derive) `(gen)` — 基于 `std.gen` 的纯 Lin 派生代码生成器，支持 `@Clone`、`@Builder`、`@Debug` 与 `@Eq`。`lin add lin-community/derive`
- [lin-community/cli-gen](https://github.com/lin-community/cli-gen) `(gen)` — 基于 `std.gen` 的纯 Lin 命令行源码生成器，为注解结构体生成强类型参数解析、帮助文本与子命令分发。`lin add lin-community/cli-gen`
- [lin-community/gen-kit](https://github.com/lin-community/gen-kit) `(pkg)` — 面向 `std.gen` 生成器的纯 Lin 确定性源码写入、转义、大小写与标识符/关键字工具库。`lin add lin-community/gen-kit`
- [lin-community/bridge-core](https://github.com/lin-community/bridge-core) `(pkg)` — 面向移动与原生桥接生成器的纯 Lin 共享 IR、源码提取、FFI 校验、CLI 绑定与 `std.gen` 运行核心。`lin add lin-community/bridge-core`

---

## FFI 与动态加载

### 已有

- [lin-community/dynload](https://github.com/lin-community/dynload) `(ffi)` — 跨平台安全动态库加载底座：候选路径解析、协作式加载锁、带句柄退休的原子切换注册表，以及 `dlopen`/`LoadLibraryA` 薄封装。`lin add lin-community/dynload`

---

## 实战案例

- [api-gateway-example](https://github.com/lin-community/api-gateway-example) — 双平面纯 Lin API 网关实战标杆：L7 HTTP 控制平面（`router`、HS256 JWT、智能 gzip、Prometheus、ULID、`.env`）+ L4 TCP 实时推送平面（`smart-socket` `SharedBytes` 零拷贝房间广播）。
- [ruoyi-lin](https://github.com/lin-community/ruoyi-lin) — 企业级全栈 RBAC 后台管理系统：纯 Lin 后端（`web-kit`、`db`、`orm`、`grove`、`xlsx`、`kv`、`sysinfo`、可选 `keyring` 密钥库、`shared-wasm`，可选 MySQL）与 Vue 3 + TypeScript + Vite 单二进制前端托管。
- [local-ai-desk](https://github.com/lin-community/local-ai-desk) — 跨平台本地 AI RAG + MCP 桌面样板应用（`grove.webview`、`grove-webview`、`dialogs`、`agent`、`vec-index`、`mcp`、`kv`），配 Vue 3 + TypeScript + Vite Lin Cyan Editorial 亮/暗双主题。
- [ops-tui](https://github.com/lin-community/ops-tui) — 零 FFI 全屏运维监控终端看板（`tui`、`sysinfo`、`grove.http`），内置 Overview/Endpoints/Logs 三视图、Lin Cyan Editorial 主题与 `NO_COLOR` 支持。
- [grove-pulse](https://github.com/lin-community/grove-pulse) — 串联 `grove` 套件的纯 Lin 站点健康巡检标杆示例：HTML SEO/XSS 报告、Canvas PNG 状态卡、终端看板与 Ed25519 签名归档打包器。
- [secure-core-multiplatform](https://github.com/lin-community/secure-core-multiplatform) — 跨平台密码学核心实战样板（`gm`、`pqc`、`tls`、`kv`、`bridge-core`），覆盖 Android（16KB `.so`）、iOS（`.a`/XCFramework）与 OpenHarmony（`.so`）。
- [edge-aiot-replay](https://github.com/lin-community/edge-aiot-replay) — 工业边缘 AIoT 回放实战样板：共享 `--bare`/`@NoGC` `modbus`/`can` 解析核、有界 `tsdb-ring` 断网补传、`(deviceId,bootEpoch,seq)` 精确去重与可降级只读诊断。
- [voxel-craft](https://github.com/lin-community/voxel-craft) — 纯 Lin 3D 体素沙盒实战案例（`render3d`、贪心网格化、DDA 射线拾取、确定性 WASM 与可选桌面 OpenGL）。
- [stage3d-sandbox](https://github.com/lin-community/stage3d-sandbox) — 纯 Lin 3D 骨骼地形与物理沙盒实战案例（`render3d`、`physics3d`、`gltf` 蒙皮、BVH 拾取、WASM 与桌面端）。
- [iron-bastion](https://github.com/lin-community/iron-bastion) — 纯 Lin 可破坏坦克竞技场与双人确定性 WebSocket 帧同步实战案例（`ecs`、`physics2d`、`smart-socket`、回放与 WASM）。
- [jump-quest](https://github.com/lin-community/jump-quest) — 纯 Lin 2D 精准平台跳跃实战案例，支持土狼时间、跳跃缓冲、幽灵回放与确定性 WASM。
- [media-pdf-studio](https://github.com/lin-community/media-pdf-studio) — 纯 Lin 多媒体容器、SIMD YUV/缩放与 PDF 检视工作台实战案例（`media`、`pdf`、`pdf-gen`、WASM）。
- [neon-survivor-2d](https://github.com/lin-community/neon-survivor-2d) — 纯 Lin 2D 弹幕割草生存游戏实战案例，支持千级实体同屏（`ecs`、`draw2d`、`audio-mixer`、确定性 WASM 与桌面端）。
- [Lin Arena](https://github.com/mogud/arena)（[在线体验](https://mogud.github.io/arena/)）— 多人太空竞速，浏览器 WASM 客户端与原生 Lin WebSocket 服务器共用同一套飞行模拟逻辑。
- [Lin Synth](https://github.com/mogud/synth)（[在线体验](https://mogud.github.io/synth/)）— 四轨合成器与步进音序器，桌面端与浏览器共用同一套实时音频内核。
- [Pixel Studio](https://github.com/mogud/pixel)（[在线体验](https://mogud.github.io/pixel/)）— 浏览器像素画工作室，可在同一份 Lin 源码的 WebAssembly 与 JavaScript 构建间实时切换。
- [Parcel Shift](https://github.com/mogud/lin-godot) — 用 Lin 编写 Godot 4 原生 GDExtension 扩展，通过生成绑定与运行时热更驱动场景实体。
- [苔光防线（Mosslight Defense）](https://github.com/mogud/tower) — 原生塔防游戏，支持对局内加载与回滚 `.lbc` 热更新补丁。
- [LinScope](https://github.com/mogud/scope) — 双通道 RV32IM 裸机示波器固件，内置定点 FFT 与实时波形渲染。
- [RV32 裸机模拟器](https://github.com/mogud/rv32) — 用 Lin 实现的 RISC-V（`RV32IM`）模拟器，支持 ELF 加载、串口、计时器与图形输出。
- [星际打字员（Star Typist）](https://github.com/mogud/type) — Windows 原生打字训练应用，支持分阶段练习、自定义词库与实时统计图表。

### 官方示例

- [HTTP 服务](https://github.com/linlang-dev/lin/tree/main/examples/http_server) — 基于 `std.http` 的最小 HTTP/1.1 服务示例。
- [静态文件服务器](https://github.com/linlang-dev/lin/tree/main/examples/static_server) — 零依赖纯 Lin 静态文件 HTTP 服务 CLI（`std.cli` / `std.http` / `std.fs`），含 MIME 与路径安全测试。
- [共享插件](https://github.com/linlang-dev/lin/tree/main/examples/shared_plugin) — `bare` + `shared` 模式的零运行时 C ABI 动态库示例（`@Export`）。
- [裸机 RV32](https://github.com/linlang-dev/lin/tree/main/examples/bare_riscv32) — `bare` + `unsafe` 模式的 RISC-V 裸机 UART 输出示例。
- [移动端库](https://github.com/linlang-dev/lin/tree/main/examples/mobile_lib) — 面向 Android、OHOS、iOS 与 iOS 模拟器的 `shared` 移动端库示例。

---

## 如何参与贡献

1. **挑选或提出项目**：浏览上方的「缺失 / 求补全」表格或 [**纵横双维能力网蓝图（`T1–T8 × V1–V8`）**](ROADMAP.zh-CN.md)（可复用 LV 单库 + 8 大行业种子池），然后提交一个 [Wanted Package Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml) 或 [认领蓝图 / 自由脑补提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)（非常欢迎跳出种子池自由提案新库或新业务场景！）。
2. **认领任务**：在对应 Issue 下回复并附上你的仓库链接。认领后若 **14 天**内无可见代码或进展，可能会重新开放给其他贡献者。
3. **开发并发布**：编写测试并通过 `lin test`，运行 `lin publish --dry-run` 验证后发布到 [`packages`](https://linlang-dev.github.io/packages/)。
4. **更新清单**：提一个简短 PR，将条目从「缺失 / 求补全」移到「已有」（欢迎同步更新 `README.md` 与 `README.zh-CN.md`）。

关于 `std` 与第三方包的边界及收录要求，请参考 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 开源协议

本项目基于 [Apache License 2.0](LICENSE) 开源。

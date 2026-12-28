<div align="center">

# Awesome Lin

精选的 **Lin** 生态清单：涵盖社区包、开发工具、实战案例与**当前缺失的生态项**——将经典的 `awesome` 导航与覆盖全行业的 *Are We Ready Yet?* 进度总览合二为一。

[![Lin](https://img.shields.io/badge/Lin-linlang--dev%2Flin-007ACC?style=flat-square)](https://github.com/linlang-dev/lin)
[![Package Index](https://img.shields.io/badge/Packages-linlang--dev%2Fpackages-2E8B57?style=flat-square)](https://linlang-dev.github.io/packages/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue?style=flat-square)](LICENSE)

[**官网**](https://linlang-dev.github.io/lin/) · [**用户手册**](https://linlang-dev.github.io/lin/guide/) · [**API 文档**](https://linlang-dev.github.io/lin/docs/) · [**包索引**](https://linlang-dev.github.io/packages/) · [**缺失项 / 认领**](https://github.com/lin-community/awesome-lin/issues)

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
- **先收尾再扩张**：已具备可用能力的包先完成发布与稳定化，再新增覆盖；优先复用共享基础包，避免重复实现。

**不做什么**：`std` 只保留足够通用、覆盖必要 syscall/API 的最小集合，让纯 Lin 成为主流；不引入 HKT、类型级计算、宏系统、类继承、多轨所有权或 RAII `Drop` 等复杂机制（见 [Lin 设计决策与否决记录](https://github.com/linlang-dev/lin/blob/main/docs/decisions.md)）。

---

## 生态就绪度（Are We Ready Yet?）

按**生态成熟度**（而非仅按编译器目标支持度）给出保守评估。点击任意领域可直接跳转到对应章节的已有项与缺失表：

| 行业领域 | 状态 | 当前可用 | 关键缺失 |
| :--- | :---: | :--- | :--- |
| [**CLI 与开发工具**](#cli-与开发工具) | 🟢 可用 | 单文件原生可执行文件、`std.cli`/`fs`/`path`/`json`/`log`、`cli-gen`、`ansi`、`table`、`progress`、`prompt`、`tui`、`create-lin`、`ssg`、`faker`、`dotenv`、`toml`、`yaml`、`csv`、`glob`、`regex`、`semver`、`uuid`、`ulid` | REPL、Git 客户端 |
| [**编辑器与工具链**](#编辑器与工具链) | 🟢 可用 | 内置 `lin lsp`、`fmt`、`test`、`bench`、`doc`、`lint`、`audit`、`fix`、`spec`、`semver-check`、`toolchain`、`self update`、`packages`（`--pure`）、`derive`、`gen-kit`、`bridge-core`、`bindgen`、`lin-audit`、`cdp`、`tree-sitter-lin`、`lin-pkg-template`、`skills`、`lin.nvim`、`zed-lin`、`intellij-lin`、DWARF 调试与 VS Code 插件 | — |
| [**Web 与后端服务**](#web-与后端服务) | 🟢 可用 | `std.http`/`net`/`tls`（原生 HTTPS/SSE/Hijack）、M:N 协程、IOCP/epoll/kqueue、零 libc 静态 Linux、`router`、`url`、`ws`、`engine-io`、`socket-io`、`rudp`、`smart-socket`、`smart-mqtt`、`jwt`、`grove`（26 个纯 Lin 模块）、`web-kit`（企业级应用骨架）、`openapi`（OpenAPI 3.1 与 Swagger UI）、`graphql`、`tls`（可编程纯 Lin TLS 1.3）、`grpc`（纯 Lin HTTP/2 与 gRPC）、`lin-tls`/`lin-grpc`（FFI） | — |
| [**Web 前端与 WebAssembly**](#web-前端与-webassembly) | 🟢 可用 | WASM32 与 ES Module JS（`.mjs`）产物直出、`vite-plugin-lin`、`dts`（TS `.d.ts` 生成器）、`web`（DOM/Canvas/Fetch/Audio 与无头 SSR）、`loom`（类 Vue 3 Vapor 零 VDOM 响应式 UI 框架与 `.loom` SFC）、在线案例（`Lin Arena`、`Lin Synth`、`Pixel Studio`） | — |
| [**游戏、图形与音频**](#游戏图形与音频) | 🟢 可用 | `--shared`/`--static`、零 JIT `.lbc` 热更、`std.ffi`、`std.gen`、`vecmath`、`draw2d`、`image`（纯 Lin PNG/JPEG/WebP）、`barcode`（QR V1-40 与 1D 编解码/扫描）、`gltf`（glTF 2.0 / GLB 加载器）、`render3d`、`physics3d`、`media`, `ecs`、`physics2d`、`pathfinding`、`noise`、`tilemap`、`anim`、`input`、`replay`、`audio`（纯 Lin WAV/FLAC/OGG 与 DSP）、`mp3`（纯 Lin MP3 解码）、`audio-mixer`、`raylib`、`sdl3`、`wgpu`、`gfx-ffi`（Vulkan/OpenGL）、`ffmpeg`（FFI）、`godot`（GDExtension SDK）、`webp`、`jpeg`、`openal`、`miniaudio`（见 `Parcel Shift`、`苔光防线`） | 纯 Lin 视频编解码 |
| [**嵌入式、物联网与裸机**](#嵌入式物联网与裸机) | 🟢 可用 | `bare` 模式、`core.*`、RV32/64 与 Cortex-M `.elf`/`.bin`/`.hex`/`.uf2` 固件直出、`draw2d`（`@NoGC`）、`mcu-hal`（STM32F4/ESP32-C3/RP2040 HAL）、`mqtt`、`coap`、`modbus`（`@NoGC` RTU/TCP）、`can`（`@NoGC` CAN/CAN-FD 与 DBC）、`tsdb-ring`（`@NoGC` 边缘时序环形缓冲）（见 `edge-aiot-replay`、`LinScope`） | RTOS 绑定、BLE / 传感器库 |
| [**安全与密码学**](#安全与密码学) | 🟢 可用 | 内置 `std.crypto`/`std.tls`/`std.hash`、`jwt`、`oauth2`（OAuth 2.0 / OIDC）、`auth-extra`（HOTP/TOTP 与 BCrypt 迁移）、`webauthn`、`argon2`、`keyring`、`asn1`（DER/PEM 与 X.509 CSR）、`gm`（国密 SM2/SM3/SM4）、`tlcp`（GM/T 0024）、`pqc`（ML-KEM、ML-DSA、SHA-3）、`tls`（可编程 TLS 1.3 与 X.509）、`acme`（ACME v2） | 第三方密码审计、HSM/PKCS#11 |
| [**云原生与分布式系统**](#云原生与分布式系统) | 🟢 可用 | 零 libc `FROM scratch` Linux 单文件、M:N 并发、`std.log`、`prometheus`、`otel`（OpenTelemetry）、`nats`、`kafka`、`amqp`（RabbitMQ）、`cache`、`resilience`、`cron`、`smtp`、`imap`、`dns`（UDP/DoT/DoH）、`etcd`、`nacos`（Nacos/Consul）、`k8s`、`aws`（SQS/DynamoDB/SES）、`fsnotify`、`supervisor`、`cmdkit`、`sysinfo`、`protobuf`、`grpc` | SSH、Raft 共识 |
| [**移动应用开发**](#移动应用开发) | 🟡 早期 | 零 NDK/Xcode 直出 Android（16KB `.so`）、OHOS、iOS 与模拟器（`.a`/`.dylib`）、`bridge-core`、`android-bridge`（JNI/Kotlin）、`ios-bridge`（Swift/XCFramework）、`ohos-bridge`（ArkTS/NAPI）生成器与起始模板（见 `secure-core-multiplatform`） | 移动端 UI 绑定 / 应用示例 |
| [**桌面应用与 GUI**](#桌面应用与-gui) | 🟡 早期 | 原生可执行文件、C FFI 宿主互操作、`grove.webview`、`grove-webview`（FFI 原生 WebView）、`window`（FFI）、`glfw`（窗口与输入）、`dialogs`（原生文件对话框、通知与系统托盘）、`gui`（即时模式 GUI、布局、控件与软件光栅化）、`font`（TrueType 字形轮廓与抗锯齿光栅化）、`text`（2D 文本布局与字形图集）（见 `local-ai-desk`、`星际打字员`） | 纯 Lin 原生窗口后端、复杂文本塑形 |
| [**数据、AI 与科学计算**](#数据ai-与科学计算) | 🟢 可用 | `core.math`、`decimal`（BigInt 与 Decimal）、`linalg`（向量/矩阵/张量、LU/QR/Cholesky/特征值）、`dataframe`（DataFrame/Series、CSV/NDJSON、Parquet Pro）、`chart`（SVG/PNG 图表）、`tiktoken`（BPE 分词器）、`vec-index`（Flat/HNSW/SQ8 RAG）、`expr`（安全规则引擎）、`mcp`（MCP SDK）、`agent`（AI Agent 编排）、`csv`、`std.json`、`std.rand`、`llm`（OpenAI 兼容客户端）、`llama`（`llama.cpp`）、`onnxruntime` | GPU 张量加速 |
| [**数据库与存储**](#数据库与存储) | 🟢 可用 | `db`（统一驱动/连接池/事务核心）、`orm`、`postgres`（纯 Lin v3.0）、`mysql`（纯 Lin）、`mongo`（纯 Lin MongoDB 8.0+）、`sqlite`（FFI）、`kv`（嵌入式 Bitcask KV）、`sql-builder`（类型安全 SQL 与迁移）、`redis`（RESP2/RESP3 + 连接池）、`memcached`、`clickhouse`、`search`（Meilisearch / Elasticsearch）、`s3`（AWS SigV4 对象存储） | DuckDB 客户端 |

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
    • 标识/数值/时间/文本：url, uuid, ulid, semver, decimal, tzdb, cron, glob, regex, diff, encoding, bytes, router, table, progress, json-schema
    • 数据格式与压缩：toml, yaml, csv, xml, msgpack, protobuf, gzip, lz4, brotli, zstd-pure, tar, zip
    • 密码扩展与算法：asn1, pqc, argon2, gm, blake3, hpke, ip-trie, vecmath, linalg, noise, pathfinding, ecs
    • 并发与元编程基础：cache, resilience, supervisor, gen-kit, bridge-core

L2  核心引擎与统一抽象层（L3 唯一稳定依赖面，下层可热插拔 纯Lin / std / FFI）
    • 连接与传输引擎：smart-socket, tls, tlcp, ws, grpc (HTTP/2), rudp, smux
    • 数据存储门面：db (DbDriver 契约), sql-builder, orm, kv, vec-index, dataframe
    • 多媒体/图形/UI 门面：image (ImageCodec 契约), audio (AudioCodec 契约), audio-mixer, media, mp3, draw2d, font, text, gui, gltf, render3d, physics2d, physics3d
    • 前端与端侧桥接：web -> loom; ios-bridge, android-bridge, ohos-bridge (实现 bridge-core)
    • 开箱扩展套件：grove

L3  纯上层领域协议与应用库（严格基于 L0 + L2 兼容接口）
    • 数据库/中间件/云：redis, postgres, mysql, mongo, memcached, clickhouse, kafka, nats, mqtt, amqp, etcd, k8s, nacos, aws, s3, search, smtp, imap, dns, acme, oauth2, jwt, webauthn, auth-extra, keyring, otel, prometheus, cdp, coap, modbus, can, graphql, engine-io, socket-io, mmdb
    • 文档/终端/AI/Web 应用：markdown, highlight, ssg, xlsx, pdf, pdf-gen, barcode, chart, ansi, prompt, tui, llm, mcp, agent, tiktoken, openapi, expr, faker, fsnotify, cmdkit, sysinfo, dotenv, cli-gen, derive, web-kit
    • 游戏/边缘与单机服务：anim, input, tilemap, replay, tsdb-ring, mcu-hal, smart-mqtt

L4  FFI 底层绑定 & 工具链/IDE（与纯 Lin 严格隔离，实现 L2 Trait 供上层可选加速）
    • FFI 绑定（统一走 dynload）：dynload, bindgen, sqlite, zstd, jpeg, webp, ffmpeg, miniaudio, openal, raylib, sdl3, glfw, window, gfx-ffi, wgpu, dialogs, grove-webview, godot, llama, onnxruntime, dts, lin-tls, lin-grpc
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
- [lin-community/ansi](https://github.com/lin-community/ansi) `(pkg)` — 零依赖 ANSI 终端颜色、24 位真彩色与转义序列剥离。`lin add lin-community/ansi`
- [lin-community/table](https://github.com/lin-community/table) `(pkg)` — 零依赖终端表格与列对齐排版库，支持 ANSI 颜色序列、中日韩宽字符对齐与多种边框样式。`lin add lin-community/table`
- [lin-community/progress](https://github.com/lin-community/progress) `(pkg)` — 零依赖终端进度条、高精度平滑进度渲染、吞吐率/剩余时间估算与加载动画（Spinner）库。`lin add lin-community/progress`
- [lin-community/prompt](https://github.com/lin-community/prompt) `(pkg)` — 纯 Lin 交互式 CLI 提示与 TUI 组件库（Input、Password、Confirm、Select、MultiSelect、FuzzySelect），支持 VT100/ANSI 按键解码与无头测试。`lin add lin-community/prompt`
- [lin-community/tui](https://github.com/lin-community/tui) `(pkg)` — 零依赖纯 Lin 全屏终端 UI 框架：Elm 单向数据流、2D `ScreenBuffer` ANSI 差分渲染与 Sans-IO VT100/SGR 鼠标输入解码。`lin add lin-community/tui`
- [lin-community/create-lin](https://github.com/lin-community/create-lin) `(tool)` — 零依赖离线 Lin 项目脚手架 CLI，内置 `api`、`crud`、`fullstack`、`desktop`、`tui` 与 `mcp` 预设模板。`lin install lin-community/create-lin`
- [lin-community/ssg](https://github.com/lin-community/ssg) `(pkg)` — 纯 Lin 静态站点生成器，整合 `markdown` 与 `highlight`，支持 sitemap/RSS 与防符号链接穿越静态复制。`lin add lin-community/ssg`
- [lin-community/faker](https://github.com/lin-community/faker) `(pkg)` — 确定性的零依赖假数据生成库（支持 `en` / `zh-CN`），使用注入式 RNG。`lin add lin-community/faker`


### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| REPL / 交互式求值 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+REPL) |
| Git 客户端库 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Git+client) |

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 静态检查 / Lint 工具 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Static+analysis+and+lint) |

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
- [lin-community/grove](https://github.com/lin-community/grove) `(pkg)` — 纯 Lin 一站式高层开发套件（26 个模块）：HTTP/HTTPS 客户端、Web 框架（原生 HTTPS/SSE/WS）、轮转/异步日志、WebView 壳核（`grove.webview`）、统一配置与 CLI 工具箱、日期时间、HTML DOM/选择器、模板、校验、CSV、任务/弹性容错、Cron 调度、JSON Schema、ID、安全文件、密码学、归档、正则、WebSocket、TLS 策略、十进制高精度与嵌入式 KV（`grove.kv`）。`lin add lin-community/grove`
- [lin-community/web-kit](https://github.com/lin-community/web-kit) `(pkg)` — 架在 `grove.web` 之上的纯 Lin 零反射、白盒抗扫描企业级应用骨架框架。`lin add lin-community/web-kit`
- [lin-community/openapi](https://github.com/lin-community/openapi) `(pkg)` — 纯 Lin 零依赖 OpenAPI 3.1 文档构建器：支持严格校验、确定性 JSON 序列化与防 XSS Swagger UI 页面渲染。`lin add lin-community/openapi`
- [lin-community/graphql](https://github.com/lin-community/graphql) `(pkg)` — 零依赖纯 Lin GraphQL 解析器、校验器、扁平 Arena AST 执行器，内置严格深度/别名/复杂度限制。`lin add lin-community/graphql`
- [lin-community/engine-io](https://github.com/lin-community/engine-io) `(pkg)` — 纯 Lin 实现的 Engine.IO v4 服务端传输层：HTTP 长轮询、WebSocket、心跳、二进制消息与 polling 到 WebSocket 升级。`lin add lin-community/engine-io`
- [lin-community/socket-io](https://github.com/lin-community/socket-io) `(pkg)` — 纯 Lin 实现的 Socket.IO v5 服务端事件层：命名空间、房间、事件、确认回调、二进制事件与确定性 Sans-IO 核心。`lin add lin-community/socket-io`
- [lin-community/rudp](https://github.com/lin-community/rudp) `(pkg)` — 纯 Lin 可靠 UDP 会话层：无状态 cookie 握手、包确认、可靠/不可靠通道、RTT/RTO、保活、限速与确定性链路模拟器。`lin add lin-community/rudp`
- [lin-community/smart-socket](https://github.com/lin-community/smart-socket) `(pkg)` — 纯 Lin 高性能 TCP/TLS/UDP 会话引擎：不可变 `SharedBytes` 零拷贝广播、SIMD `ReadBuffer` 扫描、分片有序 UDP 虚拟会话、类型安全 `SwitchableProtocol` 动态协议升级、COW `SessionHub` 快照与原子指标快照。`lin add lin-community/smart-socket`
- [lin-community/smux](https://github.com/lin-community/smux) `(pkg)` — 纯 Lin 实现的流多路复用协议库，线格式严格兼容 `xtaci/smux` v1/v2，支持 `std.io` 流契约、心跳保活与 v2 窗口流控。`lin add lin-community/smux`
- [lin-community/ip-trie](https://github.com/lin-community/ip-trie) `(pkg)` — 基于扁平 Arena 的纯 Lin 双栈 IPv4/IPv6 CIDR 最长前缀匹配树，查询路径零堆分配。`lin add lin-community/ip-trie`
- [lin-community/mmdb](https://github.com/lin-community/mmdb) `(pkg)` — 纯 Lin MaxMind DB（`.mmdb`）GeoIP 解析器，支持 24/28/32 位记录、IPv6 树内 IPv4 查询与防环限深指针解码。`lin add lin-community/mmdb`
- [lin-community/smart-mqtt](https://github.com/lin-community/smart-mqtt) `(pkg)` — 纯 Lin 单二进制轻量 MQTT 3.1.1/5.0 Broker（Mosquitto 平替 + 可内嵌库）：通配符订阅树、`$SYS` 隔离、Retain/遗嘱、TLS 1.3 与 `SharedBytes` 零拷贝扇出。`lin add lin-community/smart-mqtt`
- [izouxv/lin-tls](https://github.com/izouxv/lin-tls) `(ffi)` — 基于 OpenSSL 3 与 `std.net` 的 TLS 1.2/1.3 客户端与服务端流，支持证书/主机名校验与 ALPN。`lin add izouxv/lin-tls --as tls`
- [izouxv/lin-grpc](https://github.com/izouxv/lin-grpc) `(ffi)` — 基于 OpenSSL 3 与 `nghttp2` 的 HTTP/2 与 gRPC（一元及流式）客户端/服务端库，附带 `protoc-gen-lin` 代码生成器。`lin add izouxv/lin-grpc --as grpc`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| `std.http` 原生 HTTPS 集成 | `std` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Native+std.http+HTTPS) |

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| DuckDB 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DuckDB+client) |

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| Raft 共识 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Raft+consensus) |
| SSH 客户端 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+SSH+client) |

---

## Web 前端与 WebAssembly

### 已有

- **WASM32 与 ES Module JS 后端** `(tool)` — 内置 `--target wasm32-wasi`、`wasm32-none` 及 `js` / `js-web` / `js-none`（`.mjs`），支持 `@Export` 与 `@Extern` `globalThis` 互操作。
- [lin-community/dts](https://github.com/lin-community/dts) `(gen)` — 基于 `std.gen` 的纯 Lin TypeScript `.d.ts` 类型声明生成器，面向 WebAssembly 与 ES Module JS 导出。`lin add lin-community/dts`
- [lin-community/vite-plugin-lin](https://github.com/lin-community/vite-plugin-lin) `(tool)` — TypeScript Vite 插件（npm/Node），支持将 Lin 模块编译为 `js-web`、`js-none`、`wasm32-wasi` 与 `wasm32-none`，内置 HMR 与 `.d.ts` 集成。
- [lin-community/web](https://github.com/lin-community/web) `(pkg)` — 零依赖浏览器 Web API 绑定（DOM、事件、Window、Canvas、Fetch、WebSocket、Audio、URL）与原生无头 DOM/SSR 运行时。`lin add lin-community/web`
- [lin-community/loom](https://github.com/lin-community/loom) `(pkg)` — 灵感源自 Vue 3 Vapor Mode 的零 VDOM 细粒度响应式 Web UI 框架，内置 Signals、keyed `For`、`Router`、`.loom` 单文件组件编译器（`loomc`）与热刷新开发服务器。`lin add lin-community/loom`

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

---

## 游戏、图形与音频

### 已有

- **`std.hot`** `(std)` — 零 JIT `.lbc` 混合热更新运行时钩子（`LoadPatch`、`OnReload`、`RevertAll`）。
- **`std.ffi`** `(std)` — C ABI 互操作、`@Extern`、`@Export`、`@ReprC` 与 `GcHandle`。
- [lin-community/vecmath](https://github.com/lin-community/vecmath) `(pkg)` — 纯 Lin 实现的 2D/3D/4D 向量、3x3/4x4 变换矩阵、四元数与包围盒几何数学库。`lin add lin-community/vecmath`
- [lin-community/image](https://github.com/lin-community/image) `(pkg)` — 纯 Lin 多格式图像编解码库（PNG、基线 JPEG 与无损 WebP VP8L）及 RGBA8 像素缓冲处理。`lin add lin-community/image`
- [lin-community/barcode](https://github.com/lin-community/barcode) `(pkg)` — 零依赖纯 Lin ZXing 级二维码（V1-40）与 1D 条码（EAN/UPC/Code128/GS1-128/Code39/Code93/ITF/Codabar）编解码引擎，含 SIMD 自适应二值化、透视畸变定位纠错、业务载荷协议与安全 SVG/ASCII/RGBA 渲染器。`lin add lin-community/barcode`
- [lin-community/gltf](https://github.com/lin-community/gltf) `(pkg)` — 纯 Lin 实现的 glTF 2.0 / GLB 加载器，内置安全上限、访问器解码、节点变换、材质纹理、骨骼蒙皮、关键帧动画、相机与 GPU 无关输出。`lin add lin-community/gltf`
- [lin-community/render3d](https://github.com/lin-community/render3d) `(pkg)` — 纯 Lin 3D 场景图、glTF 蒙皮、BVH 射线拾取、2x2 Quad SIMD 软件光栅化器与 LWG3 WebGPU 二进制命令流编码器。`lin add lin-community/render3d`
- [lin-community/physics3d](https://github.com/lin-community/physics3d) `(pkg)` — 纯 Lin 确定性 3D 刚体物理引擎：动态 SAH BVH 宽相、GJK+EPA 凸体窄相、4 点接触流形裁剪、`@NoGC` SoA 顺序冲量求解器、睡眠岛与空间查询。`lin add lin-community/physics3d`
- [lin-community/media](https://github.com/lin-community/media) `(pkg)` — 纯 Lin 无 IO 媒体容器解复用/复用库（MP4、WebM、FLV、MPEG-TS、GIF、APNG），内置 SIMD 色彩空间互转（YUV420p/NV12/RGBA）与像素滤镜链。`lin add lin-community/media`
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

---

## 数据、AI 与科学计算

### 已有

- [lin-community/linalg](https://github.com/lin-community/linalg) `(pkg)` — 纯 Lin 实现的稠密向量、矩阵与多维张量线性代数库，支持 LU/QR/Cholesky 分解、线性方程组求解、最小二乘与特征值计算。`lin add lin-community/linalg`
- [lin-community/decimal](https://github.com/lin-community/decimal) `(pkg)` — 纯 Lin 零依赖任意精度 `BigInt` 与金融级 `Decimal` 算术库。`lin add lin-community/decimal`
- [lin-community/dataframe](https://github.com/lin-community/dataframe) `(pkg)` — 纯 Lin 实现的列式 `DataFrame`/`Series`、CSV/NDJSON 编解码器与 Apache Parquet Pro 读写库（`RLE_DICTIONARY`、`DATA_PAGE_V2`、RowGroup 统计与谓词下推、Snappy/Gzip/Zstd/LZ4_RAW）。`lin add lin-community/dataframe`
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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 统一配置加载器（env 覆盖、热重载） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Unified+config+loader) |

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

1. **挑选或提出项目**：浏览上方的「缺失 / 求补全」表格，或提交一个 [Wanted Package Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml)。
2. **认领任务**：在对应 Issue 下回复并附上你的仓库链接。认领后若 **14 天**内无可见代码或进展，可能会重新开放给其他贡献者。
3. **开发并发布**：编写测试并通过 `lin test`，运行 `lin publish --dry-run` 验证后发布到 [`packages`](https://linlang-dev.github.io/packages/)。
4. **更新清单**：提一个简短 PR，将条目从「缺失 / 求补全」移到「已有」（欢迎同步更新 `README.md` 与 `README.zh-CN.md`）。

关于 `std` 与第三方包的边界及收录要求，请参考 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 开源协议

本项目基于 [Apache License 2.0](LICENSE) 开源。

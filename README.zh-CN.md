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

- **主线可跑通**：能用纯 Lin 完成并部署一条真实全栈链路——服务端 HTTP 网关/API（`std.http`、`router`）、前端（`web`、`web-api`、`webui`）、实时连接（`ws`）、数据库（`postgres`、`mysql`、`mongo`、`redis`、`s3`）、序列化（`std.json`、`protobuf`、`yaml`、`toml`、`csv`、`msgpack`）、安全与压缩（`crypto`、`tls`、`hmac`、`jwt`、`gzip`、`tar`）、可观测性（`prometheus`、`otel`）。验收以可运行的端到端示例为准，而不是「包能编译」。
- **覆盖对齐定位**：优先补全与 Lin 强项直接相关的缺失项（Web/后端、数据库、协议、序列化、压缩、可观测性、嵌入式、跨端桥接），不追求大而全，不重复 `std` 已提供的能力。
- **质量门槛统一**：对外可用的包须通过 `lin fmt --check`、`lin check --deny-warnings`、`lin test --no-cache`，保持纯 Lin 边界（FFI 包同时保留对应纯 Lin 目标），并提供清晰的 README、示例与测试；版本与发布以 [`packages`](https://linlang-dev.github.io/packages/) 为准。
- **先收尾再扩张**：已具备可用能力的包先完成发布与稳定化，再新增覆盖；优先复用共享基础包，避免重复实现。

**不做什么**：`std` 只保留足够通用、覆盖必要 syscall/API 的最小集合，让纯 Lin 成为主流；不引入 HKT、类型级计算、宏系统、类继承、多轨所有权或 RAII `Drop` 等复杂机制（见 [Lin 设计决策与否决记录](https://github.com/linlang-dev/lin/blob/main/docs/decisions.md)）。

---

## 生态就绪度（Are We Ready Yet?）

按**生态成熟度**（而非仅按编译器目标支持度）给出保守评估。点击任意领域可直接跳转到对应章节的已有项与缺失表：

| 行业领域 | 状态 | 当前可用 | 关键缺失 |
| :--- | :---: | :--- | :--- |
| [**CLI 与开发工具**](#cli-与开发工具) | 🟢 可用 | 单文件原生可执行文件、`std.cli`/`fs`/`path`/`json`/`log`、`cli-gen`、`ansi`、`table`、`progress`、`prompt`、`dotenv`、`toml`、`yaml`、`csv`、`glob`、`regex`、`semver`、`uuid`、`ulid` | 全屏 TUI 框架 |
| [**编辑器与工具链**](#编辑器与工具链) | 🟢 可用 | 内置 `lin lsp`、`fmt`、`test`、`bench`、`doc`、`toolchain`、`self update`、`packages`（`--pure`）、`derive`、`bindgen`、`tree-sitter-lin`、`lin-pkg-template`、`skills`、`lin.nvim`、`zed-lin`、DWARF 调试与 VS Code 插件 | JetBrains 插件 |
| [**Web 与后端服务**](#web-与后端服务) | 🟢 可用 | `std.http`/`net`、M:N 协程、IOCP/epoll/kqueue、零 libc 静态 Linux、`router`、`url`、`ws`、`rudp`、`jwt`、`grove`（HTTP/HTTPS 客户端与 Web 框架）、`tls`（纯 Lin TLS 1.3 与 HTTPS）、`grpc`（纯 Lin HTTP/2 与 gRPC）、`lin-tls`/`lin-grpc`（FFI） | `std.http` 原生 HTTPS 集成、GraphQL |
| [**Web 前端与 WebAssembly**](#web-前端与-webassembly) | 🟢 可用 | WASM32 与 ES Module JS（`.mjs`）产物直出、`dts`（TS `.d.ts` 生成器）、`web`（DOM/Canvas/Fetch/Audio 与无头 SSR）、`web-api`（浏览器 Web API 命令协议与 JS/WASM 宿主桥接）、`webui`（Signals 响应式、带 Key VDOM 与 SSR 水合）、`loom`（类 Vue 3 Vapor 零 VDOM 响应式 UI 框架与 `.loom` SFC）、在线案例（`Lin Arena`、`Lin Synth`、`Pixel Studio`） | 打包工具 / Vite 插件 |
| [**游戏、图形与音频**](#游戏图形与音频) | 🟡 早期 | `--shared`/`--static`、零 JIT `.lbc` 热更、`std.ffi`、`std.gen`、`vecmath`、`draw2d`、`png`、`image`（纯 Lin JPEG/WebP）、`gltf`（glTF 2.0 / GLB 加载器）、`audio`（纯 Lin WAV/FLAC/OGG 与 DSP）、`raylib`、`sdl3`、`wgpu`、`gfx-ffi`（Vulkan/OpenGL）、`godot`（GDExtension SDK）、`webp`、`jpeg`、`openal`、`miniaudio`（见 `Parcel Shift`、`苔光防线`） | ffmpeg 绑定、MP3 编解码、物理引擎/ECS |
| [**嵌入式、物联网与裸机**](#嵌入式物联网与裸机) | 🟡 早期 | `bare` 模式、`core.*`、RV32/64 与 Cortex-M `.elf`/`.bin`/`.hex`/`.uf2` 固件直出、`draw2d`（`@NoGC`）、`mcu-hal`（STM32F4/ESP32-C3/RP2040 HAL）、`mqtt`、`coap`（见 `LinScope`） | RTOS 绑定、BLE / 传感器库 |
| [**安全与密码学**](#安全与密码学) | 🟢 可用 | `std.hash`、`hmac`、`jwt`、`argon2`、`crypto`（AES-GCM、ChaCha20-Poly1305、X25519、Ed25519）、`gm`（国密 SM2/SM3/SM4）、`pqc`（ML-KEM、ML-DSA、SHA-3）、`tls`（TLS 1.3 与 X.509） | OAuth2 / OIDC 辅助库 |
| [**云原生与分布式系统**](#云原生与分布式系统) | 🟢 可用 | 零 libc `FROM scratch` Linux 单文件、M:N 并发、`std.log`、`prometheus`、`otel`（OpenTelemetry）、`nats`、`kafka`、`amqp`（RabbitMQ）、`protobuf`、`grpc` | 服务发现 / Consul / etcd |
| [**移动应用开发**](#移动应用开发) | 🟠 实验阶段 | 零 NDK/Xcode 直出 Android（16KB `.so`）、OHOS、iOS 与模拟器（`.a`/`.dylib`）、`android-bridge`（JNI/Kotlin）、`ios-bridge`（Swift/XCFramework）、`ohos-bridge`（ArkTS/NAPI）生成器与起始模板 | 移动端 UI 绑定 / 应用示例 |
| [**桌面应用与 GUI**](#桌面应用与-gui) | 🟡 早期 | 原生可执行文件、C FFI 宿主互操作、`glfw`（窗口与输入）、`dialogs`（原生文件对话框、通知与系统托盘）、`gui`（即时模式 GUI、布局、控件与软件光栅化）、`font`（TrueType 字形轮廓与抗锯齿光栅化）（见 `星际打字员`） | 原生窗口后端、字体排版 |
| [**数据、AI 与科学计算**](#数据ai-与科学计算) | 🟡 早期 | `core.math`、`linalg`（向量/矩阵/张量、LU/QR/Cholesky/特征值）、`dataframe`（DataFrame/Series、CSV/NDJSON、Parquet）、`csv`、`std.json`、`std.rand`、`llm`（OpenAI 兼容客户端）、`llama`（`llama.cpp`）、`onnxruntime` | 绘图可视化、高精度十进制 / 大数 |
| [**数据库与存储**](#数据库与存储) | 🟢 可用 | `postgres`（纯 Lin v3.0）、`mysql`（纯 Lin）、`mongo`（纯 Lin MongoDB 8.0+）、`sqlite`（FFI）、`redis`（RESP2/RESP3 + 连接池）、`s3`（AWS SigV4 对象存储） | 嵌入式 KV、ORM / 查询构建器 |

**图例**

- **就绪度：** `🟢 可用`（可直接用于实用项目） · `🟡 早期`（核心能力或真实案例已跑通，关键包仍在补齐） · `🟠 实验阶段`（具备编译器/FFI/基础原语，缺少高层库） · `⚪ 空白`（暂无公开生态包，欢迎填补）
- **条目状态：** `⚪ 待认领`（开放认领） · `🟡 开发中`（已有人推进） · `🔴 受阻`（等待编译器/`std` 能力）
- **归属：** `std`（内置标准库） · `pkg`（`packages` 第三方包） · `gen`（Source Generator 插件） · `ffi`（C/原生绑定） · `tool`（编辑器/CLI 工具）

---

## 目录

- [生态目标与验收标准](#生态目标与验收标准)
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


### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| REPL / 交互式求值 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+REPL) |
| 静态站点生成器 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Static+site+generator) |
| 假数据生成器（Faker） | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Faker) |
| 日志增强（轮转、多 sink、采样） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Logging+enhancements) |
| Git 客户端库 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Git+client) |

---

## 编辑器与工具链

### 已有

- **`lin lsp` 与 VS Code 插件** `(tool)` — 内置语言服务器（跳转定义、引用、重命名、补全、`@When` 灰显）与 `.vsix` 插件，随 [Lin Releases](https://github.com/linlang-dev/lin/releases/latest) 发布。
- **`lin fmt` / `lin test` / `lin bench` / `lin doc`** `(tool)` — 格式化、并行缓存测试运行器、基准测试与离线 HTML/Markdown API 文档生成。
- **`lin toolchain` / `lin self update` / `lin search --pure`** `(tool)` — 内置多版本工具链管理（支持 `[package].lin` 透明委派）、SHA-256 校验原地自更新与纯 Lin 包检索。
- [lin-community/tree-sitter-lin](https://github.com/lin-community/tree-sitter-lin) `(tool)` — Tree-sitter 语法定义与编辑器查询文件（`highlights`、`folds`、`indents`、`locals`、`tags`），已 100% 通过编译器与标准库源码解析验证。
- [lin-community/lin-pkg-template](https://github.com/lin-community/lin-pkg-template) `(tool)` — 用于创建、测试与发布 Lin 社区包的官方 GitHub 模板仓库。
- [lin-community/bindgen](https://github.com/lin-community/bindgen) `(tool)` — 纯 Lin 实现的 C 头文件到 `std.ffi` 绑定生成器，支持内置 C 解析器与 Clang AST JSON 双前端及静态 `@Extern` / 动态 `CFunc` 双输出模式。`lin add lin-community/bindgen`
- [lin-community/skills](https://github.com/lin-community/skills) `(tool)` — 官方社区 Agent Skills（`SKILL.md`）集合，帮助 AI 编程助手遵循 Lin 包发布（`packages`）与生态收录（`awesome-lin`）流程。
- [lin-community/lin.nvim](https://github.com/lin-community/lin.nvim) `(tool)` — 官方社区 Neovim 插件（内置 `lin lsp`、Tree-sitter 查询、文件类型默认配置与 CLI 命令）。
- [lin-community/zed-lin](https://github.com/lin-community/zed-lin) `(tool)` — Zed 编辑器 Lin 语言扩展（集成 Tree-sitter 语法高亮与 `lin lsp`）。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| JetBrains IDE 插件 | `tool` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+JetBrains+plugin) |
| 静态检查 / Lint 工具 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Static+analysis+and+lint) |
| 测试增强（断言、Mock、属性测试、Fuzz、快照） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Testing+enhancements) |
| 依赖审计 / 漏洞扫描 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Dependency+audit) |
| 浏览器自动化（Headless） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Headless+browser+automation) |

---

## Web 与后端服务

### 已有

- **`std.net`** `(std)` — TCP/UDP 套接字与纯 Lin DNS，基于异步 IOCP/epoll/kqueue。
- **`std.http`** `(std)` — 轻量 HTTP 客户端与服务端。
- [lin-community/router](https://github.com/lin-community/router) `(pkg)` — 面向 `std.http` 的零依赖 HTTP 路由器与中间件库，支持路径参数、通配符与路由分组。`lin add lin-community/router`
- [lin-community/url](https://github.com/lin-community/url) `(pkg)` — 纯 Lin 实现的 RFC 3986 URL、Query 参数、百分号编解码与表单解析库。`lin add lin-community/url`
- [lin-community/ws](https://github.com/lin-community/ws) `(pkg)` — 纯 Lin 实现的 RFC 6455 WebSocket 帧编解码、握手校验、分片重组与客户端/服务端库。`lin add lin-community/ws`
- [lin-community/tls](https://github.com/lin-community/tls) `(pkg)` — 纯 Lin RFC 8446 TLS 1.3 客户端/服务端、X.509 v3 证书校验、X25519MLKEM768 后量子混合密钥交换与 HTTPS/1.1 客户端。`lin add lin-community/tls`
- [lin-community/grpc](https://github.com/lin-community/grpc) `(pkg)` — 纯 Lin RFC 9113 HTTP/2、RFC 7541 HPACK（含 Huffman 编码）与基于 h2c 的 gRPC 客户端/服务端。`lin add lin-community/grpc`
- [lin-community/grove](https://github.com/lin-community/grove) `(pkg)` — 纯 Lin 一站式高层开发套件：带 Keep-Alive 连接池的 HTTP/HTTPS 客户端、Web 框架、统一配置与 CLI 工具箱、图像处理与文字渲染、日期时间、HTML DOM/选择器、模板引擎、测试夹具、密码学原语与安全归档工具。`lin add lin-community/grove`
- [lin-community/rudp](https://github.com/lin-community/rudp) `(pkg)` — 纯 Lin 可靠 UDP 会话层：无状态 cookie 握手、包确认、可靠/不可靠通道、RTT/RTO、保活、限速与确定性链路模拟器。`lin add lin-community/rudp`
- [izouxv/lin-tls](https://github.com/izouxv/lin-tls) `(ffi)` — 基于 OpenSSL 3 与 `std.net` 的 TLS 1.2/1.3 客户端与服务端流，支持证书/主机名校验与 ALPN。`lin add izouxv/lin-tls --as tls`
- [izouxv/lin-grpc](https://github.com/izouxv/lin-grpc) `(ffi)` — 基于 OpenSSL 3 与 `nghttp2` 的 HTTP/2 与 gRPC（一元及流式）客户端/服务端库，附带 `protoc-gen-lin` 代码生成器。`lin add izouxv/lin-grpc --as grpc`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| `std.http` 原生 HTTPS 集成 | `std` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Native+std.http+HTTPS) |
| 完整 Web 框架（表单 / multipart、Session、OpenAPI） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Full-stack+web+framework) |
| 生产级 HTTP 客户端（连接池、重试、chunked、流式） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Production+HTTP+client) |
| GraphQL 客户端 / 服务端 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+GraphQL) |

---

## 数据库与存储

### 已有

- [lin-community/postgres](https://github.com/lin-community/postgres) `(pkg)` — 纯 Lin PostgreSQL v3.0 协议客户端，支持 SCRAM-SHA-256/MD5 认证、扩展参数化查询、预处理语句、事务与连接池。`lin add lin-community/postgres`
- [lin-community/mysql](https://github.com/lin-community/mysql) `(pkg)` — 纯 Lin MySQL 协议客户端，支持 `mysql_native_password`、`caching_sha2_password`、预处理语句、事务与连接池。`lin add lin-community/mysql`
- [lin-community/mongo](https://github.com/lin-community/mongo) `(pkg)` — 纯 Lin 实现的 MongoDB 8.0+ 驱动，内置 BSON 编解码、SCRAM-SHA-256 认证、有界连接池、CRUD、跨集合批写与快照事务。`lin add lin-community/mongo`
- [lin-community/sqlite](https://github.com/lin-community/sqlite) `(ffi)` — 基于 `std.ffi` 动态加载的 SQLite3 绑定库，支持预处理语句、类型化绑定与事务。`lin add lin-community/sqlite`
- [lin-community/redis](https://github.com/lin-community/redis) `(pkg)` — 基于 `std.net` 的纯 Lin RESP2/RESP3 Redis 客户端库，支持流式编解码、常用命令封装与有界连接池。`lin add lin-community/redis`
- [lin-community/s3](https://github.com/lin-community/s3) `(pkg)` — 纯 Lin S3 兼容对象存储客户端，支持 AWS Signature Version 4 签名、预签名 URL 与 XML 响应解析。`lin add lin-community/s3`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| ORM / 查询构建器 / 数据库迁移 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ORM+and+migrations) |
| ClickHouse / DuckDB 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ClickHouse+and+DuckDB+clients) |
| 嵌入式 KV 存储 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Embedded+KV+store) |
| 全文检索客户端（Meilisearch / Elasticsearch） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Full-text+search+client) |
| memcached 客户端 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+memcached+client) |

---

## 云原生与分布式系统

### 已有

- [lin-community/prometheus](https://github.com/lin-community/prometheus) `(pkg)` — 零依赖 Prometheus 指标收集与文本导出库，支持 `Counter`、`Gauge`、`Histogram`、`Summary`、多维标签与 `std.http` 端点导出。`lin add lin-community/prometheus`
- [lin-community/otel](https://github.com/lin-community/otel) `(pkg)` — 纯 Lin OpenTelemetry SDK（W3C Trace Context、Tracing、Metrics）与 OTLP/HTTP JSON v1.3 导出器。`lin add lin-community/otel`
- [lin-community/nats](https://github.com/lin-community/nats) `(pkg)` — 基于 `std.net` 的纯 Lin NATS 文本协议客户端库，提供解耦的流式编解码器与消息头支持。`lin add lin-community/nats`
- [lin-community/kafka](https://github.com/lin-community/kafka) `(pkg)` — 纯 Lin Apache Kafka 二进制协议客户端，支持 CRC32C、RecordBatch v2、Produce/Fetch/Metadata/Admin/Consumer Group API 与生产者/消费者封装。`lin add lin-community/kafka`
- [lin-community/amqp](https://github.com/lin-community/amqp) `(pkg)` — 纯 Lin AMQP 0-9-1（RabbitMQ）协议编解码与 TCP 客户端，支持字段表、发布确认与消费者。`lin add lin-community/amqp`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 服务发现与配置中心（etcd / Consul / Nacos） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Service+discovery+and+config+center) |
| 分布式锁 / Raft 共识 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Distributed+lock+and+Raft) |
| 云 SDK（AWS SQS / SES / DynamoDB、GCP、Azure） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Cloud+SDKs) |
| 文件监听（fsnotify） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+File+watching) |
| SSH 客户端 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+SSH+client) |
| 邮件发送（SMTP / IMAP） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Email+SMTP+and+IMAP) |
| 后台任务队列 / cron 调度 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Background+job+queue) |
| 进程守护 / 信号管理 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Process+supervisor) |

---

## Web 前端与 WebAssembly

### 已有

- **WASM32 与 ES Module JS 后端** `(tool)` — 内置 `--target wasm32-wasi`、`wasm32-none` 及 `js` / `js-web` / `js-none`（`.mjs`），支持 `@Export` 与 `@Extern` `globalThis` 互操作。
- [lin-community/dts](https://github.com/lin-community/dts) `(gen)` — 基于 `std.gen` 的纯 Lin TypeScript `.d.ts` 类型声明生成器，面向 WebAssembly 与 ES Module JS 导出。`lin add lin-community/dts`
- [lin-community/web](https://github.com/lin-community/web) `(pkg)` — 零依赖浏览器 Web API 绑定（DOM、事件、Window、Canvas、Fetch、WebSocket、Audio、URL）与原生无头 DOM/SSR 运行时。`lin add lin-community/web`
- [lin-community/web-api](https://github.com/lin-community/web-api) `(pkg)` — 纯 Lin 实现的浏览器 Web API 命令协议与 JS/WASM 宿主桥接库，覆盖 DOM、Canvas 2D、Fetch、WebAudio、Storage 与定时器。`lin add lin-community/web-api`
- [lin-community/webui](https://github.com/lin-community/webui) `(pkg)` — 纯 Lin 响应式 Web UI 组件框架，提供 Signals 细粒度响应式、带 Key 的虚拟 DOM Diff/Patch、XSS 安全 SSR HTML 渲染及 JS/WASM 浏览器挂载水合桥接。`lin add lin-community/webui`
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

- [lin-community/glfw](https://github.com/lin-community/glfw) `(ffi)` — 基于 `std.ffi` 动态加载的 GLFW 3.4 绑定与惯用封装，覆盖跨平台窗口管理、输入回调、剪贴板、多显示器查询与高精度计时。`lin add lin-community/glfw`
- [lin-community/dialogs](https://github.com/lin-community/dialogs) `(ffi)` — 基于 `std.ffi` 动态加载的跨平台原生文件对话框、消息框、桌面通知与系统托盘绑定库。`lin add lin-community/dialogs`
- [lin-community/gui](https://github.com/lin-community/gui) `(pkg)` — 纯 Lin 渲染器无关的即时模式跨平台 GUI 库，内置弹性/网格布局引擎、明暗主题、完整控件集、DrawList 命令流与软件 RGBA 光栅化器。`lin add lin-community/gui`
- [lin-community/font](https://github.com/lin-community/font) `(pkg)` — 纯 Lin 实现的 TrueType（`glyf`/`loca`）字体解析、字形轮廓提取与确定性抗锯齿软件光栅化库，支持 `cmap` format 4/12 与严格校验。`lin add lin-community/font`

---

## 游戏、图形与音频

### 已有

- **`std.hot`** `(std)` — 零 JIT `.lbc` 混合热更新运行时钩子（`LoadPatch`、`OnReload`、`RevertAll`）。
- **`std.ffi`** `(std)` — C ABI 互操作、`@Extern`、`@Export`、`@ReprC` 与 `GcHandle`。
- [lin-community/vecmath](https://github.com/lin-community/vecmath) `(pkg)` — 纯 Lin 实现的 2D/3D/4D 向量、3x3/4x4 变换矩阵、四元数与包围盒几何数学库。`lin add lin-community/vecmath`
- [lin-community/png](https://github.com/lin-community/png) `(pkg)` — 纯 Lin 实现的 PNG 图像编解码库，支持常见 8 位色彩类型与全部 5 种扫描行滤波器。`lin add lin-community/png`
- [lin-community/image](https://github.com/lin-community/image) `(pkg)` — 纯 Lin 实现的 JPEG（基线）与无损 WebP（VP8L）图像编解码与 RGBA8 像素缓冲处理库。`lin add lin-community/image`
- [lin-community/gltf](https://github.com/lin-community/gltf) `(pkg)` — 纯 Lin、零依赖的 glTF 2.0 / GLB 静态网格加载器，支持访问器解码、节点变换、PBR 材质、纹理与严格安全上限下的 GPU 无关输出。`lin add lin-community/gltf`
- [lin-community/audio](https://github.com/lin-community/audio) `(pkg)` — 纯 Lin 实现的音频缓冲区、RIFF WAVE、FLAC 无损编解码器、Ogg 容器与 DSP 信号处理管线（滤波、重采样、FFT 与效果器）。`lin add lin-community/audio`
- [lin-community/raylib](https://github.com/lin-community/raylib) `(ffi)` — 基于 `std.ffi` 动态加载的 Raylib 5 绑定与惯用 2D/3D 图形、输入及音频封装库。`lin add lin-community/raylib`
- [lin-community/sdl3](https://github.com/lin-community/sdl3) `(ffi)` — 基于 `std.ffi` 动态加载的 SDL3 核心绑定与惯用封装，覆盖窗口、事件、2D 渲染、音频与定时器。`lin add lin-community/sdl3`
- [lin-community/wgpu](https://github.com/lin-community/wgpu) `(ffi)` — 基于 `std.ffi` 动态加载的 WebGPU（`wgpu-native`）C API 绑定与惯用 GPU 计算/渲染封装。`lin add lin-community/wgpu`
- [lin-community/gfx-ffi](https://github.com/lin-community/gfx-ffi) `(ffi)` — 基于 `std.ffi` 动态加载的跨平台 Vulkan 1.3 与 OpenGL 4.6 绑定库，内置纯 Lin 顶点布局与 4x4 矩阵工具。`lin add lin-community/gfx-ffi`
- [lin-community/webp](https://github.com/lin-community/webp) `(ffi)` — 基于动态加载的 WebP（`libwebp`）图像编解码绑定与惯用封装。`lin add lin-community/webp`
- [lin-community/jpeg](https://github.com/lin-community/jpeg) `(ffi)` — 基于动态加载的 JPEG（`libjpeg-turbo` / TurboJPEG）图像编解码绑定与惯用封装。`lin add lin-community/jpeg`
- [lin-community/openal](https://github.com/lin-community/openal) `(ffi)` — 基于 `std.ffi` 动态加载的 OpenAL 1.1（`OpenAL Soft`）绑定与惯用 3D 空间音频封装。`lin add lin-community/openal`
- [lin-community/miniaudio](https://github.com/lin-community/miniaudio) `(ffi)` — 基于 `std.ffi` 动态加载的 `miniaudio` 绑定与惯用封装，覆盖高阶音频引擎/播放/空间化与低阶音频设备。`lin add lin-community/miniaudio`
- [lin-community/godot](https://github.com/lin-community/godot) `(ffi, gen)` — Godot 4 GDExtension 4.2–4.4 C ABI 开发套件、数学与 Variant 值类型、扩展注册表以及基于 `std.gen` 的绑定与 `.gdextension` 清单生成器。`lin add lin-community/godot`
- [mogud/lin-godot](https://github.com/mogud/lin-godot) — Parcel Shift 实战案例，演示 Godot 4 GDExtension 绑定、代码生成与运行时热更。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 纯 Lin MP3 音频编解码 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Pure-Lin+MP3+codec) |
| ffmpeg 绑定（视频编解码） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ffmpeg+bindings) |
| QR / 条码生成与识别 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+QR+and+barcode) |
| 物理引擎 / ECS | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Physics+engine+and+ECS) |

---

## 嵌入式、物联网与裸机

### 已有

- **`core.arch` / `core.mmio` / `core.sync`** `(std)` — 面向 RV32IMFD、RV64IMFD 与 ARM Cortex-M 的裸机寄存器访问、中断、原子操作与 `@NoGC` 原语。
- [lin-community/draw2d](https://github.com/lin-community/draw2d) `(pkg)` — 零依赖极简 2D 帧缓冲与 `@NoGC` 绘图辅助库，支持 RGB565/RGBA8888/单色位图、裁剪、几何光栅化与内置点阵字体。`lin add lin-community/draw2d`
- [lin-community/mcu-hal](https://github.com/lin-community/mcu-hal) `(pkg)` — 纯 Lin 零 GC 裸机微控制器与开发板硬件抽象层（HAL），内置 STM32F4、ESP32-C3 与 RP2040 驱动及开发板预设。`lin add lin-community/mcu-hal`
- [lin-community/mqtt](https://github.com/lin-community/mqtt) `(pkg)` — 基于 `std.net` 的纯 Lin MQTT 3.1.1 与 MQTT 5.0 协议编解码及客户端库。`lin add lin-community/mqtt`
- [lin-community/coap](https://github.com/lin-community/coap) `(pkg)` — 纯 Lin RFC 7252 CoAP 物联网二进制编解码、RFC 7959 Block1/Block2 选项与 `std.net` UDP 客户端/服务端。`lin add lin-community/coap`

---

## 数据、AI 与科学计算

### 已有

- [lin-community/linalg](https://github.com/lin-community/linalg) `(pkg)` — 纯 Lin 实现的稠密向量、矩阵与多维张量线性代数库，支持 LU/QR/Cholesky 分解、线性方程组求解、最小二乘与特征值计算。`lin add lin-community/linalg`
- [lin-community/dataframe](https://github.com/lin-community/dataframe) `(pkg)` — 纯 Lin 实现的列式 DataFrame、Series、CSV/NDJSON 编解码器及 Apache Parquet 读写库（Thrift Compact、RLE/位打包与 Snappy）。`lin add lin-community/dataframe`
- [lin-community/llm](https://github.com/lin-community/llm) `(pkg)` — 纯 Lin OpenAI 兼容 LLM HTTP API 客户端，支持对话补全、工具调用、向量嵌入、模型列表与 SSE 流式解析。`lin add lin-community/llm`
- [lin-community/llama](https://github.com/lin-community/llama) `(ffi)` — 基于 `std.ffi` 动态加载的 `llama.cpp` C API 绑定与惯用本地大模型推理封装。`lin add lin-community/llama`
- [lin-community/onnxruntime](https://github.com/lin-community/onnxruntime) `(ffi)` — 基于 `std.ffi` 动态加载的 ONNX Runtime C API 绑定与惯用机器学习推理封装。`lin add lin-community/onnxruntime`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 高精度十进制 / 大数（Decimal / BigInt） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Decimal+and+BigInt) |
| 分词器（tiktoken 类） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Tokenizer) |
| 向量库 / 嵌入存储（RAG） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Vector+store) |
| 绘图可视化 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Plotting+and+visualization) |

---

## 安全与密码学

### 已有

- **`std.hash`** `(std)` — 内置 CRC32、FNV-1a 与 SHA-256。
- [lin-community/hmac](https://github.com/lin-community/hmac) `(pkg)` — 纯 Lin 实现的 SHA-512、SHA-384、HMAC（SHA-256/384/512）消息认证码与 HKDF 密钥派生库。`lin add lin-community/hmac`
- [lin-community/jwt](https://github.com/lin-community/jwt) `(pkg)` — 纯 Lin 实现的 RFC 7519 JWT 签发、恒定时间验签（HS256/HS384/HS512）、声明校验与 OAuth2 Bearer 提取库。`lin add lin-community/jwt`
- [lin-community/argon2](https://github.com/lin-community/argon2) `(pkg)` — 纯 Lin 实现的 RFC 9106 Argon2id/Argon2i/Argon2d 密码哈希与 PHC 字符串格式库。`lin add lin-community/argon2`
- [lin-community/crypto](https://github.com/lin-community/crypto) `(pkg)` — 纯 Lin 现代密码学原语库，涵盖 AES-128/192/256-GCM、ChaCha20-Poly1305、XChaCha20-Poly1305、X25519、Ed25519、SHA-256/512、HMAC、HKDF 与 PBKDF2。`lin add lin-community/crypto`
- [lin-community/gm](https://github.com/lin-community/gm) `(pkg)` — 纯 Lin 国密套件（SM2、SM3、SM4），支持 HMAC/PBKDF2/HKDF-SM3、SM4 ECB/CBC/CTR/GCM 与 SM2 签名加密。`lin add lin-community/gm`
- [lin-community/pqc](https://github.com/lin-community/pqc) `(pkg)` — 纯 Lin 后量子密码库：FIPS 202（SHA-3、SHAKE）、FIPS 203（ML-KEM-512/768/1024）与 FIPS 204（ML-DSA-44/65/87）。`lin add lin-community/pqc`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| OAuth2 / OIDC 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+OAuth2+%2F+OIDC+client) |
| WebAuthn / Passkeys | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+WebAuthn+%2F+Passkeys) |
| JWT 非对称算法（RS / ES / EdDSA）与 JWKS | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+JWT+asymmetric+algorithms+and+JWKS) |
| RSA / ECDSA 签名 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+RSA+%2F+ECDSA+signing) |
| ACME（Let's Encrypt）客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ACME+client) |
| 系统 keyring / 密钥存储 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+System+keyring) |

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 统一配置加载器（env 覆盖、热重载） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Unified+config+loader) |
| JSON Schema 校验 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+JSON+Schema+validation) |

---

## 文本、解析与标识符

### 已有

- **`std.strings`** `(std)` — 内置字符串工具与 `StringBuilder`。
- **`std.encoding`** `(std)` — 内置 Hex 与 Base64 编解码。
- [lin-community/bytes](https://github.com/lin-community/bytes) `(pkg)` — 纯 Lin 二进制编解码、十六进制、字节切片与 ASCII 工具库（大小端整数读写、Hex 编解码、切片批量追加/拷贝、ASCII 大小写折叠、字节子串查找）。`lin add lin-community/bytes`
- [lin-community/uuid](https://github.com/lin-community/uuid) `(pkg)` — 纯 Lin RFC 9562 UUID v4/v7 生成与解析器。`lin add lin-community/uuid`
- [lin-community/ulid](https://github.com/lin-community/ulid) `(pkg)` — 纯 Lin 实现的按字典序时间排序 ULID（支持单调递增生成）与 NanoID 短标识符库。`lin add lin-community/ulid`
- [lin-community/semver](https://github.com/lin-community/semver) `(pkg)` — 纯 Lin SemVer 2.0.0 解析、比较与版本约束匹配。`lin add lin-community/semver`
- [lin-community/glob](https://github.com/lin-community/glob) `(pkg)` — 纯 Lin 实现的 Glob 通配符匹配库，支持 `*`、`**`、`?`、字符类、花括号分支与目录遍历匹配。`lin add lin-community/glob`
- [lin-community/markdown](https://github.com/lin-community/markdown) `(pkg)` — 纯 Lin 实现的 CommonMark 与 GFM Markdown AST 解析器、防 XSS HTML 渲染器与目录提取库。`lin add lin-community/markdown`
- [lin-community/regex](https://github.com/lin-community/regex) `(pkg)` — 基于 Thompson NFA 与 PikeVM 的纯 Lin 零依赖线性时间正则表达式引擎。`lin add lin-community/regex`


### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| XML 解析器 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+XML+parser) |
| 字符编码转换（GBK / UTF-16 / Latin-1）与 Unicode 规范化 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Character+encodings+and+Unicode+normalization) |
| 时间与时区库（tzdata、cron 表达式、人类可读时间） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Time+and+timezone+library) |
| diff / patch | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Diff+and+patch) |
| 语法高亮 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Syntax+highlighting) |
| PDF 生成与解析 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+PDF+generation+and+parsing) |
| xlsx / Office 文档读写 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+xlsx+and+Office+documents) |

---

## 压缩与归档

### 已有

- [lin-community/tar](https://github.com/lin-community/tar) `(pkg)` — 纯 Lin 实现的 POSIX ustar 兼容 tar 归档读写、长路径扩展与安全目录解压库。`lin add lin-community/tar`
- [lin-community/gzip](https://github.com/lin-community/gzip) `(pkg)` — 纯 Lin 实现的 RFC 1951 DEFLATE、RFC 1950 zlib 与 RFC 1952 gzip 压缩与解压缩库。`lin add lin-community/gzip`
- [lin-community/zip](https://github.com/lin-community/zip) `(pkg)` — 纯 Lin 实现的 ZIP 归档读写库，支持 Store 与 Deflate 压缩。`lin add lin-community/zip`
- [lin-community/lz4](https://github.com/lin-community/lz4) `(pkg)` — 纯 Lin 零依赖 LZ4 块与帧压缩解压库（内置 xxHash32 校验）。`lin add lin-community/lz4`
- [lin-community/zstd](https://github.com/lin-community/zstd) `(ffi)` — 基于动态加载的 Zstandard（`libzstd`）绑定与惯用压缩/解压封装库。`lin add lin-community/zstd`
- [lin-community/zstd-pure](https://github.com/lin-community/zstd-pure) `(pkg)` — 纯 Lin RFC 8878 Zstandard（`zstd`）压缩与解压库（内置 XXH64 校验）。`lin add lin-community/zstd-pure --as zstd`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| brotli 压缩 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+brotli+compression) |

---

## Source Generator

### 已有

- **`std.gen`** `(std)` — 第三方纯 Lin 代码生成器 SDK（在 `lin.toml` 中通过 `[[generators]]` 注册）。
- **`@Serialize`** `(std)` — 内置零反射 JSON `ToJson` / `FromJson` 代码生成。
- [lin-community/derive](https://github.com/lin-community/derive) `(gen)` — 基于 `std.gen` 的纯 Lin 派生代码生成器，支持 `@Debug`、`@Clone`、`@Builder` 与 `@Eq` 自动生成。`lin add lin-community/derive`
- [lin-community/cli-gen](https://github.com/lin-community/cli-gen) `(gen)` — 基于 `std.gen` 的纯 Lin 命令行源码生成器，为注解结构体生成强类型参数解析、帮助文本与子命令分发。`lin add lin-community/cli-gen`

---

## FFI 与动态加载

### 已有

- [lin-community/dynload](https://github.com/lin-community/dynload) `(ffi)` — 跨平台安全动态库加载底座：候选路径解析、协作式加载锁、带句柄退休的原子切换注册表，以及 `dlopen`/`LoadLibraryA` 薄封装。`lin add lin-community/dynload`

---

## 实战案例

- [api-gateway-example](https://github.com/lin-community/api-gateway-example) — 基于 `std.http` 与社区包的纯 Lin API 网关实战示例：`router` 路由与中间件、JWT Bearer 鉴权、gzip 响应协商、Prometheus 指标、ULID 请求 ID 与 `.env` 配置。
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

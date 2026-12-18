<div align="center">

# Awesome Lin

精选的 **Lin** 生态清单：涵盖社区包、开发工具、实战案例与**当前缺失的生态项**——将经典的 `awesome` 导航与覆盖全行业的 *Are We Ready Yet?* 进度总览合二为一。

[![Lin](https://img.shields.io/badge/Lin-linlang-dev%2Flin-007ACC?style=flat-square)](https://github.com/linlang-dev/lin)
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

## 生态就绪度（Are We Ready Yet?）

按**生态成熟度**（而非仅按编译器目标支持度）给出保守评估。点击任意领域可直接跳转到对应章节的已有项与缺失表：

| 行业领域 | 状态 | 当前可用 | 关键缺失 |
| :--- | :---: | :--- | :--- |
| [**CLI 与开发工具**](#cli-与开发工具) | 🟢 可用 | 单文件原生可执行文件、`std.cli`/`fs`/`path`/`json`/`log`，以及 `ansi`、`table`、`progress`、`dotenv`、`toml`、`yaml`、`msgpack`、`csv`、`glob`、`markdown`、`tar`、`gzip`、`semver`、`uuid`、`ulid`、`derive` | `regex`、交互式提示 / TUI |
| [**编辑器与工具链**](#编辑器与工具链) | 🟢 可用 | 内置 `lin lsp`、`fmt`、`test`、`bench`、`doc`、`packages`、DWARF 调试与 VS Code 插件 | `tree-sitter-lin`、Neovim / Zed / JetBrains 插件、`lin-pkg-template` |
| [**Web 与后端服务**](#web-与后端服务) | 🟡 早期 | `std.http`/`net`、`router`、`url`、`ws`、M:N 协程、IOCP/epoll/kqueue、零 libc 静态 Linux | **TLS/HTTPS**、gRPC、GraphQL |
| [**Web 前端与 WebAssembly**](#web-前端与-webassembly) | 🟡 早期 | WASM32 与 ES Module JS（`.mjs`）产物直出、`dts`（`.d.ts` 生成器；见 `Lin Arena`、`Lin Synth`、`Pixel Studio`） | DOM / Web API 绑定、UI 框架 |
| [**游戏、图形与音频**](#游戏图形与音频) | 🟡 早期 | `--shared`/`--static`、零 JIT `.lbc` 热更、`std.ffi`、`std.gen`、`vecmath`（见 `Parcel Shift`、`苔光防线`） | 可复用 Godot 4 GDExtension SDK、SDL3/Raylib/GLFW、WebGPU/Vulkan、图像/音频编解码 |
| [**嵌入式、物联网与裸机**](#嵌入式物联网与裸机) | 🟡 早期 | `bare` 模式、`core.*`、`draw2d`（`@NoGC` 帧缓冲）、RV32/64 与 Cortex-M `.elf`/`.bin`/`.hex`/`.uf2` 固件直出（见 `LinScope`） | MCU / 开发板 HAL 驱动、RTOS 绑定、MQTT / BLE / 传感器库 |
| [**移动应用开发**](#移动应用开发) | 🟠 实验阶段 | 零 NDK/Xcode 直出 Android（16KB `.so`）、OHOS、iOS 与模拟器（`.a`/`.dylib`） | Kotlin / Swift / ArkTS 桥接生成器、移动端起始模板 |
| [**桌面应用与 GUI**](#桌面应用与-gui) | 🟠 实验阶段 | 原生可执行文件与 C FFI 宿主互操作（见 `星际打字员`） | 跨平台 GUI 库、窗口/输入抽象、字体与 2D 渲染 |
| [**云原生与分布式系统**](#云原生与分布式系统) | 🟠 实验阶段 | 零 libc `FROM scratch` Linux 单文件、M:N 并发、`std.log`、`prometheus` | 消息队列（NATS/Kafka/RabbitMQ）、OpenTelemetry、服务发现 |
| [**安全与密码学**](#安全与密码学) | 🟠 实验阶段 | `std.hash`（CRC32、FNV-1a、SHA-256）、`hmac`（HMAC、HKDF、SHA-384/512）、`jwt`（HS256/384/512） | AES-GCM/ChaCha20/Ed25519、TLS/X.509、OAuth2/OIDC、Argon2 |
| [**数据、AI 与科学计算**](#数据ai-与科学计算) | 🟠 实验阶段 | `core.math`（无 GC 标量数学）、`linalg`（向量/矩阵/张量与矩阵分解）、`csv`、`std.json`、`std.rand` | DataFrame/Parquet、ONNX/GGUF/LLM 绑定、绘图可视化 |
| [**数据库与存储**](#数据库与存储) | ⚪ 空白 | 原始 TCP 套接字（`std.net`）与 C FFI（`std.ffi`） | SQLite、PostgreSQL、MySQL、Redis、嵌入式 KV、S3 客户端、ORM / 查询构建器 |

**图例**

- **就绪度：** `🟢 可用`（可直接用于实用项目） · `🟡 早期`（核心能力或真实案例已跑通，关键包仍在补齐） · `🟠 实验阶段`（具备编译器/FFI/基础原语，缺少高层库） · `⚪ 空白`（暂无公开生态包，欢迎填补）
- **条目状态：** `⚪ 待认领`（开放认领） · `🟡 开发中`（已有人推进） · `🔴 受阻`（等待编译器/`std` 能力）
- **归属：** `std`（内置标准库） · `pkg`（`packages` 第三方包） · `gen`（Source Generator 插件） · `ffi`（C/原生绑定） · `tool`（编辑器/CLI 工具）

---

## 目录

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 交互式输入提示 / TUI | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Interactive+CLI+prompts) |

---

## 编辑器与工具链

### 已有

- **`lin lsp` 与 VS Code 插件** `(tool)` — 内置语言服务器（跳转定义、引用、重命名、补全、`@When` 灰显）与 `.vsix` 插件，随 [Lin Releases](https://github.com/linlang-dev/lin/releases/latest) 发布。
- **`lin fmt` / `lin test` / `lin bench` / `lin doc`** `(tool)` — 格式化、并行缓存测试运行器、基准测试与离线 HTML/Markdown API 文档生成。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 包起始模板仓（`lin-pkg-template`） | `tool` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+lin-pkg-template) |
| Tree-sitter 语法定义（`tree-sitter-lin`） | `tool` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+tree-sitter-lin) |
| Neovim 插件 / LSP 配置 | `tool` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Neovim+plugin) |
| Zed 扩展 | `tool` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Zed+extension) |
| JetBrains IDE 插件 | `tool` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+JetBrains+plugin) |

---

## Web 与后端服务

### 已有

- **`std.net`** `(std)` — TCP/UDP 套接字与纯 Lin DNS，基于异步 IOCP/epoll/kqueue。
- **`std.http`** `(std)` — 轻量 HTTP 客户端与服务端。
- [lin-community/router](https://github.com/lin-community/router) `(pkg)` — 面向 `std.http` 的零依赖 HTTP 路由器与中间件库，支持路径参数、通配符与路由分组。`lin add lin-community/router`
- [lin-community/url](https://github.com/lin-community/url) `(pkg)` — 纯 Lin 实现的 RFC 3986 URL、Query 参数、百分号编解码与表单解析库。`lin add lin-community/url`
- [lin-community/ws](https://github.com/lin-community/ws) `(pkg)` — 纯 Lin 实现的 RFC 6455 WebSocket 帧编解码、握手校验、分片重组与客户端/服务端库。`lin add lin-community/ws`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| TLS 1.3 / HTTPS | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+TLS+1.3+%2F+HTTPS) |
| gRPC / HTTP/2 | `pkg` + `gen` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+gRPC+package) |

---

## 数据库与存储

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| SQLite 绑定 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+SQLite+binding) |
| Redis 客户端（RESP2/RESP3） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Redis+client) |
| PostgreSQL 客户端 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+PostgreSQL+client) |
| MySQL 客户端 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MySQL+client) |
| S3 兼容对象存储客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+S3+client) |

---

## 云原生与分布式系统

### 已有

- [lin-community/prometheus](https://github.com/lin-community/prometheus) `(pkg)` — 零依赖 Prometheus 指标收集与文本导出库，支持 Counter、Gauge、Histogram、Summary、多维标签与 `std.http` 端点导出。`lin add lin-community/prometheus`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| NATS 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+NATS+client) |
| OpenTelemetry 追踪与指标 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+OpenTelemetry+SDK) |
| Kafka / RabbitMQ 客户端 | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Kafka+%2F+RabbitMQ+client) |

---

## Web 前端与 WebAssembly

### 已有

- **WASM32 与 ES Module JS 后端** `(tool)` — 内置 `--target wasm32-wasi`、`wasm32-none` 及 `js` / `js-web` / `js-none`（`.mjs`），支持 `@Export` 与 `@Extern` `globalThis` 互操作。
- [lin-community/dts](https://github.com/lin-community/dts) `(gen)` — 基于 `std.gen` 的纯 Lin TypeScript `.d.ts` 类型声明生成器，面向 WebAssembly 与 ES Module JS 导出。`lin add lin-community/dts`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| DOM / Web API 绑定（Canvas、Fetch、Audio） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DOM+%2F+Web+API+bindings) |
| Web UI 组件框架 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Web+UI+framework) |

---

## 移动应用开发

### 已有

- **零工具链移动端目标** `(tool)` — 内置交叉编译至 Android（`aarch64`/`x86_64`，16KB 对齐 `.so`）、OpenHarmony（`aarch64`/`riscv64`/`loongarch64`）以及 iOS / 模拟器（`.a`/`.dylib`）。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| Android（JNI / Kotlin）桥接与模板 | `gen` + `tool` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Android+Kotlin+bridge) |
| iOS（Swift / XCFramework）桥接与模板 | `gen` + `tool` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+iOS+Swift+bridge) |
| OpenHarmony（ArkTS / NAPI）桥接 | `gen` + `tool` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+OpenHarmony+ArkTS+bridge) |

---

## 桌面应用与 GUI

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 跨平台窗口与输入库 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Cross-platform+window+library) |
| 系统托盘与原生文件对话框 | `ffi` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Native+dialogs+and+tray) |
| 跨平台 GUI 库 | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Cross-platform+GUI+library) |

---

## 游戏、图形与音频

### 已有

- **`std.hot`** `(std)` — 零 JIT `.lbc` 混合热更新运行时钩子（`LoadPatch`、`OnReload`、`RevertAll`）。
- **`std.ffi`** `(std)` — C ABI 互操作、`@Extern`、`@Export`、`@ReprC` 与 `GcHandle`。
- [mogud/lin-godot](https://github.com/mogud/lin-godot) — Parcel Shift 实战案例，演示 Godot 4 GDExtension 绑定、代码生成与运行时热更。
- [lin-community/vecmath](https://github.com/lin-community/vecmath) `(pkg)` — 纯 Lin 实现的 `@NoGC` 2D/3D/4D 向量、3x3/4x4 变换矩阵、四元数与包围盒几何数学库。`lin add lin-community/vecmath`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| PNG / JPEG 图像编解码 | `pkg` 或 `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Image+codec) |
| 音频播放 / DSP 绑定（如 miniaudio） | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Audio+bindings) |
| SDL3 / Raylib / GLFW 绑定 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+SDL3+%2F+Raylib+bindings) |
| WebGPU / Vulkan / OpenGL 绑定 | `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+WebGPU+%2F+Vulkan+bindings) |
| 可复用 Godot 4 GDExtension SDK | `pkg` + `gen` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Godot+4+GDExtension+SDK) |

---

## 嵌入式、物联网与裸机

### 已有

- **`core.arch` / `core.mmio` / `core.sync`** `(std)` — 面向 RV32IMFD、RV64IMFD 与 ARM Cortex-M 的裸机寄存器访问、中断、原子操作与 `@NoGC` 原语。
- [lin-community/draw2d](https://github.com/lin-community/draw2d) `(pkg)` — 零依赖 `@NoGC` 极简 2D 帧缓冲（`RGB565`/`RGBA8888`/单色位图）、裁剪、几何光栅化与内置点阵字体库。`lin add lin-community/draw2d`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| MCU / 开发板 HAL 包（STM32、ESP32-C3、RP2040 等） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MCU+HAL+package) |
| MQTT / CoAP 物联网客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MQTT+client) |

---

## 数据、AI 与科学计算

### 已有

- [lin-community/linalg](https://github.com/lin-community/linalg) `(pkg)` — 纯 Lin 实现的稠密向量、矩阵与多维张量线性代数库，支持 LU/QR/Cholesky 分解、线性求解、最小二乘与特征值计算。`lin add lin-community/linalg`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| ONNX Runtime / llama.cpp 绑定 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ONNX+%2F+llama.cpp+bindings) |
| OpenAI / LLM HTTP API 客户端 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+LLM+HTTP+client) |
| DataFrame / Parquet 库 | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DataFrame+%2F+Parquet) |

---

## 安全与密码学

### 已有

- **`std.hash`** `(std)` — 内置 CRC32、FNV-1a 与 SHA-256。
- [lin-community/hmac](https://github.com/lin-community/hmac) `(pkg)` — 纯 Lin 实现的 SHA-512、SHA-384、HMAC（SHA-256/384/512）消息认证码与 HKDF 密钥派生库。`lin add lin-community/hmac`
- [lin-community/jwt](https://github.com/lin-community/jwt) `(pkg)` — 纯 Lin 实现的 RFC 7519 JWT 签发、恒定时间验签（HS256/HS384/HS512）、声明校验与 OAuth2 Bearer 提取库。`lin add lin-community/jwt`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 密码哈希（Argon2 / bcrypt） | `pkg` 或 `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Argon2+%2F+bcrypt) |
| AES-GCM / ChaCha20-Poly1305 / Ed25519 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Modern+crypto+primitives) |

---

## 配置与序列化

### 已有

- **`std.json`** `(std)` — 内置 JSON 支持，配合零反射 `@Serialize` 代码生成。
- [lin-community/dotenv](https://github.com/lin-community/dotenv) `(pkg)` — 解析 `.env` 文件并加载环境变量，零依赖。`lin add lin-community/dotenv`
- [lin-community/toml](https://github.com/lin-community/toml) `(pkg)` — 纯 Lin 实现的 TOML v1.0 解析器、文档树查询与确定性序列化库。`lin add lin-community/toml`
- [lin-community/csv](https://github.com/lin-community/csv) `(pkg)` — 纯 Lin 实现的 RFC 4180 CSV/TSV 解析器、序列化器与表头字典映射库。`lin add lin-community/csv`
- [lin-community/yaml](https://github.com/lin-community/yaml) `(pkg)` — 纯 Lin 实现的 YAML 1.2 解析器、多文档加载器、序列化器与 JSON 互转库。`lin add lin-community/yaml`
- [lin-community/msgpack](https://github.com/lin-community/msgpack) `(pkg)` — 纯 Lin 实现的 MessagePack 与 RFC 8949 CBOR 二进制序列化编解码及 JSON 互转库。`lin add lin-community/msgpack`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| Protobuf Schema 与代码生成 | `pkg` + `gen` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Protobuf+codegen) |

---

## 文本、解析与标识符

### 已有

- **`std.strings`** `(std)` — 内置字符串工具与 `StringBuilder`。
- **`std.encoding`** `(std)` — 内置 Hex 与 Base64 编解码。
- [lin-community/uuid](https://github.com/lin-community/uuid) `(pkg)` — 纯 Lin 实现的 RFC 9562 UUID v4（随机）与 v7（时间有序）生成和解析。`lin add lin-community/uuid`
- [lin-community/semver](https://github.com/lin-community/semver) `(pkg)` — 纯 Lin 实现的 SemVer 2.0.0 解析、比较与版本约束匹配。`lin add lin-community/semver`
- [lin-community/ulid](https://github.com/lin-community/ulid) `(pkg)` — 纯 Lin 实现的按字典序时间排序 ULID（支持单调递增生成）与 NanoID 短标识符库。`lin add lin-community/ulid`
- [lin-community/glob](https://github.com/lin-community/glob) `(pkg)` — 纯 Lin 实现的 Glob 通配符匹配库，支持 `*`、`**`、`?`、字符类、花括号分支与目录遍历匹配。`lin add lin-community/glob`
- [lin-community/markdown](https://github.com/lin-community/markdown) `(pkg)` — 纯 Lin 实现的 CommonMark 与 GFM Markdown AST 解析器、防 XSS HTML 渲染器与目录提取库。`lin add lin-community/markdown`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 正则表达式引擎（线性时间） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Regex+engine) |

---

## 压缩与归档

### 已有

- [lin-community/tar](https://github.com/lin-community/tar) `(pkg)` — 纯 Lin 实现的 POSIX `ustar` 兼容 `tar` 归档读写、长路径扩展与安全目录解压库。`lin add lin-community/tar`
- [lin-community/gzip](https://github.com/lin-community/gzip) `(pkg)` — 纯 Lin 实现的 RFC 1951 DEFLATE、RFC 1950 `zlib` 与 RFC 1952 `gzip` 压缩与解压缩库。`lin add lin-community/gzip`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| `zip` 归档读写 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+zip+archive+package) |

---

## Source Generator

### 已有

- **`std.gen`** `(std)` — 第三方纯 Lin 代码生成器 SDK（在 `lin.toml` 中通过 `[[generators]]` 注册）。
- **`@Serialize`** `(std)` — 内置零反射 JSON `ToJson` / `FromJson` 代码生成。
- [lin-community/derive](https://github.com/lin-community/derive) `(gen)` — 基于 `std.gen` 的纯 Lin 派生代码生成器，支持 `@Debug`、`@Clone`、`@Builder` 与 `@DeriveEq` 自动生成。`lin add lin-community/derive`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 声明式 CLI 参数解析生成器 | `gen` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+CLI+source+generator) |

---

## 实战案例

- [Lin Arena](https://github.com/mogud/arena)（[在线体验](https://mogud.github.io/arena/)）— 多人太空竞速，浏览器 WASM 客户端与原生 Lin WebSocket 服务器共用同一套飞行模拟逻辑。
- [Lin Synth](https://github.com/mogud/synth)（[在线体验](https://mogud.github.io/synth/)）— 四轨合成器与步进音序器，桌面端与浏览器共用同一套实时音频内核。
- [Pixel Studio](https://github.com/mogud/pixel)（[在线体验](https://mogud.github.io/pixel/)）— 浏览器像素画工作室，可在同一份 Lin 源码的 WebAssembly 与 JavaScript 构建间实时切换。
- [Parcel Shift](https://github.com/mogud/lin-godot) — 用 Lin 编写 Godot 4 原生 GDExtension 扩展，通过生成绑定与运行时热更驱动场景实体。
- [苔光防线（Mosslight Defense）](https://github.com/mogud/tower) — 原生塔防游戏，支持对局内加载与回滚 `.lbc` 热更新补丁。
- [LinScope](https://github.com/mogud/scope) — 双通道 RV32IM 裸机示波器固件，内置定点 FFT 与实时波形渲染。
- [RV32 裸机模拟器](https://github.com/mogud/rv32) — 用 Lin 实现的 RISC-V（`RV32IM`）模拟器，支持 ELF 加载、串口、计时器与图形输出。
- [星际打字员（Star Typist）](https://github.com/mogud/type) — Windows 原生打字训练应用，支持分阶段练习、自定义词库与实时统计图表。

---

## 如何参与贡献

1. **挑选或提出项目**：浏览上方的「缺失 / 求补全」表格，或提交一个 [Wanted Package Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml)。
2. **认领任务**：在对应 Issue 下回复并附上你的仓库链接。认领后若 **14 天**内无可见代码或进展，可能会重新开放给其他贡献者。
3. **开发并发布**：编写测试并通过 `lin test`，运行 `lin publish --dry-run` 验证后发布到 [`packages`](https://linlang-dev.github.io/packages/)。
4. **更新清单**：提一个简短 PR，将条目从「缺失 / 求补全」移到「已有」（欢迎同步更新 `README.md` 与 `README.zh-CN.md`）。

关于 `std` 与第三方包的边界及收录要求，请参考 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 开源协议

本项目基于 [Apache License 2.0](LICENSE) 开源。

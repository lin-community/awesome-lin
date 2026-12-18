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
| [**CLI 与开发工具**](#cli-与开发工具) | 🟢 可用 | 单文件原生可执行文件、`std.cli`/`fs`/`path`/`json`/`log`，以及 `ansi`、`dotenv`、`semver`、`uuid` | `toml`、`yaml`、`regex`、终端表格、进度条、交互式提示 |
| [**编辑器与工具链**](#编辑器与工具链) | 🟢 可用 | 内置 `lin lsp`、`fmt`、`test`、`bench`、`doc`、`packages`、DWARF 调试与 VS Code 插件 | `tree-sitter-lin`、Neovim / Zed / JetBrains 插件、`lin-pkg-template` |
| [**Web 与后端服务**](#web-与后端服务) | 🟡 早期 | `std.http`/`net`、`router`、`url`、M:N 协程、IOCP/epoll/kqueue、零 libc 静态 Linux | **TLS/HTTPS**、WebSocket 包、gRPC、GraphQL |
| [**Web 前端与 WebAssembly**](#web-前端与-webassembly) | 🟡 早期 | WASM32 与 ES Module JS（`.mjs`）产物直出（见 `Lin Arena`、`Lin Synth`、`Pixel Studio`） | DOM / Web API 绑定、TypeScript `.d.ts` 生成器、UI 框架 |
| [**游戏、图形与音频**](#游戏图形与音频) | 🟡 早期 | `--shared`/`--static`、零 JIT `.lbc` 热更、`std.ffi`、`std.gen`（见 `Parcel Shift`、`苔光防线`） | 可复用 Godot 4 GDExtension SDK、SDL3/Raylib/GLFW、WebGPU/Vulkan、数学库、图像/音频编解码 |
| [**嵌入式、物联网与裸机**](#嵌入式物联网与裸机) | 🟡 早期 | `bare` 模式、`core.*`、RV32/64 与 Cortex-M `.elf`/`.bin`/`.hex`/`.uf2` 固件直出（见 `LinScope`） | MCU / 开发板 HAL 驱动、RTOS 绑定、MQTT / BLE / 传感器库 |
| [**移动应用开发**](#移动应用开发) | 🟠 实验阶段 | 零 NDK/Xcode 直出 Android（16KB `.so`）、OHOS、iOS 与模拟器（`.a`/`.dylib`） | Kotlin / Swift / ArkTS 桥接生成器、移动端起始模板 |
| [**桌面应用与 GUI**](#桌面应用与-gui) | 🟠 实验阶段 | 原生可执行文件与 C FFI 宿主互操作（见 `星际打字员`） | 跨平台 GUI 库、窗口/输入抽象、字体与 2D 渲染 |
| [**云原生与分布式系统**](#云原生与分布式系统) | 🟠 实验阶段 | 零 libc `FROM scratch` Linux 单文件、M:N 并发、`std.log` | 消息队列（NATS/Kafka/RabbitMQ）、OpenTelemetry / Prometheus、服务发现 |
| [**安全与密码学**](#安全与密码学) | 🟠 实验阶段 | `std.hash`（CRC32、FNV-1a、SHA-256）、`hmac`（HMAC、HKDF、SHA-384/512） | AES-GCM/ChaCha20/Ed25519、TLS/X.509、JWT/OAuth2、Argon2 |
| [**数据库与存储**](#数据库与存储) | ⚪ 空白 | 原始 TCP 套接字（`std.net`）与 C FFI（`std.ffi`） | SQLite、PostgreSQL、MySQL、Redis、嵌入式 KV、S3 客户端、ORM / 查询构建器 |
| [**数据、AI 与科学计算**](#数据ai-与科学计算) | ⚪ 空白 | `core.math`（无 GC 标量数学）、`std.json`、`std.rand` | 矩阵/张量与线性代数、DataFrame/Parquet、ONNX/GGUF/LLM 绑定、绘图可视化 |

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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 终端表格与对齐排版 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Terminal+table+formatter) |
| 进度条与加载动画 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Progress+bar+and+spinner) |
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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| WebSocket 客户端与服务端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+WebSocket+package) |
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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| Prometheus 指标导出器 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Prometheus+metrics) |
| NATS 客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+NATS+client) |
| OpenTelemetry 追踪与指标 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+OpenTelemetry+SDK) |
| Kafka / RabbitMQ 客户端 | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Kafka+%2F+RabbitMQ+client) |

---

## Web 前端与 WebAssembly

### 已有

- **WASM32 与 ES Module JS 后端** `(tool)` — 内置 `--target wasm32-wasi`、`wasm32-none` 及 `js` / `js-web` / `js-none`（`.mjs`），支持 `@Export` 与 `@Extern` `globalThis` 互操作。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| TypeScript `.d.ts` 声明生成器 | `gen` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+TypeScript+.d.ts+generator) |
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

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 2D/3D 向量、矩阵与四元数数学库 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+2D%2F3D+math+library) |
| PNG / JPEG 图像编解码 | `pkg` 或 `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Image+codec) |
| 音频播放 / DSP 绑定（如 miniaudio） | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Audio+bindings) |
| SDL3 / Raylib / GLFW 绑定 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+SDL3+%2F+Raylib+bindings) |
| WebGPU / Vulkan / OpenGL 绑定 | `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+WebGPU+%2F+Vulkan+bindings) |
| 可复用 Godot 4 GDExtension SDK | `pkg` + `gen` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Godot+4+GDExtension+SDK) |

---

## 嵌入式、物联网与裸机

### 已有

- **`core.arch` / `core.mmio` / `core.sync`** `(std)` — 面向 RV32IMFD、RV64IMFD 与 ARM Cortex-M 的裸机寄存器访问、中断、原子操作与 `@NoGC` 原语。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 极简帧缓冲 / 2D 绘图辅助（`@NoGC`） | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Bare-metal+2D+draw+helpers) |
| MCU / 开发板 HAL 包（STM32、ESP32-C3、RP2040 等） | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MCU+HAL+package) |
| MQTT / CoAP 物联网客户端 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MQTT+client) |

---

## 数据、AI 与科学计算

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 矩阵 / 张量与线性代数 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Matrix+and+linear+algebra) |
| ONNX Runtime / llama.cpp 绑定 | `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+ONNX+%2F+llama.cpp+bindings) |
| OpenAI / LLM HTTP API 客户端 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+LLM+HTTP+client) |
| DataFrame / Parquet 库 | `pkg` 或 `ffi` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DataFrame+%2F+Parquet) |

---

## 安全与密码学

### 已有

- **`std.hash`** `(std)` — 内置 CRC32、FNV-1a 与 SHA-256。
- [lin-community/hmac](https://github.com/lin-community/hmac) `(pkg)` — 纯 Lin 实现的 SHA-512、SHA-384、HMAC（SHA-256/384/512）消息认证码与 HKDF 密钥派生库。`lin add lin-community/hmac`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| JWT 签发与校验 / OAuth2 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+JWT+library) |
| 密码哈希（Argon2 / bcrypt） | `pkg` 或 `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Argon2+%2F+bcrypt) |
| AES-GCM / ChaCha20-Poly1305 / Ed25519 | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Modern+crypto+primitives) |

---

## 配置与序列化

### 已有

- **`std.json`** `(std)` — 内置 JSON 支持，配合零反射 `@Serialize` 代码生成。
- [lin-community/dotenv](https://github.com/lin-community/dotenv) `(pkg)` — 解析 `.env` 文件并加载环境变量，零依赖。`lin add lin-community/dotenv`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| TOML 解析与序列化 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+TOML+parser) |
| CSV 读写（RFC 4180） | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+CSV+reader+and+writer) |
| YAML 1.2 解析器 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+YAML+parser) |
| MessagePack / CBOR 编解码 | `pkg` + `gen` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+MessagePack+codec) |
| Protobuf Schema 与代码生成 | `pkg` + `gen` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Protobuf+codegen) |

---

## 文本、解析与标识符

### 已有

- **`std.strings`** `(std)` — 内置字符串工具与 `StringBuilder`。
- **`std.encoding`** `(std)` — 内置 Hex 与 Base64 编解码。
- [lin-community/uuid](https://github.com/lin-community/uuid) `(pkg)` — 纯 Lin 实现的 RFC 9562 UUID v4（随机）与 v7（时间有序）生成和解析。`lin add lin-community/uuid`
- [lin-community/semver](https://github.com/lin-community/semver) `(pkg)` — 纯 Lin 实现的 SemVer 2.0.0 解析、比较与版本约束匹配。`lin add lin-community/semver`
- [lin-community/ulid](https://github.com/lin-community/ulid) `(pkg)` — 纯 Lin 实现的按字典序时间排序 ULID（支持单调递增生成）与 NanoID 短标识符库。`lin add lin-community/ulid`

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| Glob 通配符匹配 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Glob+pattern+matcher) |
| Markdown 解析器 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Markdown+parser) |
| 正则表达式引擎（线性时间） | `pkg` | 困难 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Regex+engine) |

---

## 压缩与归档

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| `tar` 归档读写 | `pkg` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+tar+archive+package) |
| `gzip` / `deflate` / `zlib` | `pkg` 或 `ffi` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+gzip+%2F+deflate) |
| `zip` 归档读写 | `pkg` | 中等 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+zip+archive+package) |

---

## Source Generator

### 已有

- **`std.gen`** `(std)` — 第三方纯 Lin 代码生成器 SDK（在 `lin.toml` 中通过 `[[generators]]` 注册）。
- **`@Serialize`** `(std)` — 内置零反射 JSON `ToJson` / `FromJson` 代码生成。

### 缺失 / 求补全

| 项目 | 归属 | 难度 | 状态 | 认领 / 讨论 |
| :--- | :---: | :---: | :---: | :--- |
| 常用派生生成器（`@Debug`、`@Clone`、`@Builder`） | `gen` | 简单 | ⚪ 待认领 | [发起 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Derive+source+generators) |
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

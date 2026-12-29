[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | 关联卡：[iot-media-hub v0.2 与 WebRTC](iot-media-hub-v02-and-webrtc.md) · [xlsx v0.2 企业级](xlsx-v02-enterprise.md) · [鉴权/OTel/CBOR 底座](auth-otel-cbor-stack.md)

# 设计卡：全生态短板清零（`C → A`）+ L1 底座全面升维（`B → A`）

> **状态（`2026-12-29`）：`✅ 可修 C=0 · 遗留 B=0（阶段一清零达成，待 0.22.0 GA 发布）`**
> - **已清零与升级（四档全绿，跨适用目标 `0w`）：**
>   - 短板清零：`ffmpeg`（`C→A`，`10/10 ×4` 原生 C shim）、`sysinfo`（`C→A`，`13/13 ×4`）、`ansi`（`C→A`，`6/6 ×4`）；
>   - L1 升维：`zip`（`23/23 ×4`）、`csv`（`18/18 ×4`）、`uuid`（`5/5 ×4`）、`semver`（`3/3 ×4`）、`ulid`（`14/14 ×4`）、新建 `cbor`（`4/4 ×4`，已解绑 `webauthn`）、新建 `magic-mime`（`3/3 ×4`，含 `--bare`）；
>   - 退役旧仓导流横幅已落地：`crypto`、`hmac`、`prop-test`、`web-api`（分别指向 `std.crypto`/`std.hash`/`std.testing`/`web`）。
> - **仅余上游等待项：** `msgpack` 与 `protobuf`（上游编译器修复已合入上游 `main`，待 `0.22.0` `beta.4`/GA 复验解封）与空模板仓 `lin-pkg-template`。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：**「零样子货」优先清零专项**。集中根治社区生态中现存的 3 个待补齐原生/跨平台能力的 `C` 档仓（`ffmpeg`/`sysinfo`/`ansi`）、跟踪解封 2 个受上游编译器 Bug 阻塞的序列化仓（`msgpack`/`protobuf`），并把 L1 基础层仅剩的 5 个 `B` 档底座（`zip`/`csv`/`uuid`/`semver`/`ulid`）一次性升级到 `A/S`，同时为已退役旧仓统一补齐导流横幅。
- **LV 层级**：L1（5 仓升 `A` + 2 仓上游解封 + 新建 `cbor` 解绑）、L3（`sysinfo`/`ansi`）、L4（`ffmpeg` 根治）。
- **定级跃迁**：
  - `ffmpeg` (`C → A`)、`sysinfo` (`C → A`)、`ansi` (`C → A`)
  - `msgpack` / `protobuf` (`C[上游阻塞] → S/A`，同时新建独立 `cbor` 立即解绑 `webauthn`)
  - `zip` / `csv` / `uuid` / `semver` / `ulid` (`B → A/S`)

---

## 2. 硬核竞品三维对比表

| 仓库 | 现状关键短板 | 清零/升级目标 | 行业标杆 |
|---|---|---|---|
| **`ffmpeg` (L4)** | `SendPacket`/`ReceiveFrame`/`StreamCount`/`ReadPacketBytes` 全返回 `.UnsupportedAbi`，原生路径尚未实装 | 补齐真实 FFmpeg 6/7/8 `libavformat`/`libavcodec`/`libswscale`/`libswresample` ABI 偏移表封装，真机解复用并解码真实 `.mp4`/`.mkv` 输出 RGBA/PCM | `ffmpeg-next` (Rust) / `astiav` (Go) |
| **`sysinfo` (L3/L4)** | **macOS 与 Windows 下数值指标均返回 `0`/`0.0`**，仅 Linux `/proc` 可用 | Linux 保留纯 Lin `/proc`；macOS/Windows 提供可选薄 FFI/系统调用后端（`sysctlbyname`/`host_statistics64`/`GlobalMemoryStatusEx`），三端返回真实 CPU/内存/负载/进程/Uptime | `sysinfo` (Rust) / `gopsutil` (Go) |
| **`ansi` (L3)** | 仅 `151L`、16 个基础包裹函数，无 `NO_COLOR`/256 色/背景色/宽度 | 升级至完整 ANSI SGR 样式构建器：前景色+背景色（16/256/TrueColor RGB）、组合样式、`NO_COLOR`/`CLICOLOR_FORCE` 自动感知、OSC 8 终端超链接、CJK 显示宽度与 SIMD `Strip` | `owo-colors` (Rust) / `lipgloss` 基础层 |
| **`zip` (L1)** | `981L` 仅整包内存 Store/Deflate，**无 ZIP64、无流式写入、无加密** | 补齐 **流式 Entry Writer（`Deflate` 增量刷盘）+ ZIP64（>4GiB / >65535 条目）+ 标准 ZipCrypto/AES-256 加密读取**，直接支撑 `xlsx v0.2`/`docx`/`pptx` | `archive/zip` (Go) / `zip-rs` (Rust) |
| **`csv` (L1)** | `688L` 仅基础 RFC 4180，缺方言/标题映射/流式大文件 | 补齐自定义分隔符/引号方言、Header 名按列读取、流式行迭代器、严格列数校验与基础类型转换（I64/F64/Bool/Decimal） | `encoding/csv` (Go) / `csv` (Rust) |
| **`uuid` (L1)** | `201L` **仅 Nil/V4/V7** | 补全 **V1（时间戳）、V3（MD5）、V4、V5（SHA-1）、V6、V7（有序时间戳）、V8（自定义）** + 16 字节数组/URN/无连字符/大括号全格式互转 | `uuid` (Rust) / `google/uuid` (Go) |
| **`semver` (L1)** | `299L` 仅基础 Parse/Compare | 补全完整 **NPM/Cargo 约束区间表达式**（`^`/`~`/`>=`/`<`/`||`/空格与/通配符 `1.2.*`/`1.x`）+ `Prerelease`/`BuildMetadata` 完整排序 | `semver` (Rust) / `Masterminds/semver` |
| **`ulid` (L1)** | `746L` 薄工具缺互转与时钟回拨策略 | 补齐与 `uuid` v7 双向无损互转、单调时钟回拨可配置策略（Clamp/Error）、128-bit 字节零分配编解码 | `ulid-rs` (Rust) / `oklog/ulid` |
| **`msgpack` / `protobuf`** | 受上游编译器 `lin#128` 与 `lin#133` 阻塞 | 紧跟编译器修复后第一时间跑全门禁解封并升 `lin = ">=0.22.0"`；在此之前新建独立 L1 `cbor` 解绑 `webauthn`，确保上层零卡死 | `rmp-serde` / `prost` |

---

## 3. 核心必保 vs 诚实克制边界

| 分类 | 具体清单 |
|---|---|
| **核心必保（100% 清零短板）** | ① **`ffmpeg` 绝不再留 `.UnsupportedAbi` 占位**：必须跑通真实 `.mp4` 文件原生解复用+解码，并在 CI 实跑验证；② **`sysinfo` 消除静默 `0` 值**：明确区分纯 Lin Linux 核心与可选原生平台适配器（macOS `sysctl`/Mach、Windows Win32），无对应权限时返回明确 `.Unsupported` 而非伪造 `0`；③ **`zip v0.2` 真流式 + ZIP64**，成为 `xlsx v0.2`/`docx`/`pptx` 的唯一底层压缩库，消除上层重复造 ZIP 解析器；④ **已退役旧仓 README 补齐醒目 `Deprecated` 导流横幅**（`crypto`/`hmac`/`prop-test`/`web-api` 等）。 |
| **诚实克制** | ① `ffmpeg` 聚焦高频 60–80 个解复用/解码/编码/重采样/像素缩放核心符号做到 100% 稳定，不盲目绑定 2000+ 冷门符号；② `zip` 不支持 1990s 遗留 Deflate64/Shrink/Implode 算法；③ `csv` 保持 L1 轻量 0 依赖，不内置 `dataframe` 聚合算子。 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L4 根治: ffmpeg (dynload -> libavformat/libavcodec/libswscale/libswresample) · sysinfo (可选平台桥)
L3 升级: ansi (0 外部依赖, core.simd) · sysinfo (Linux /proc 纯核 + 平台 Trait)
L1 升维: zip v0.2 (gzip + bytes) · csv v0.2 (0 依赖) · uuid v0.2 (0 依赖) · semver v0.2 (0 依赖) · ulid v0.2 (0 依赖)
L1 解绑: cbor (0 依赖, RFC 8949, 立即解绑 webauthn) · 追踪解封 msgpack(#128) & protobuf(#133)
```

### 核心 DIP Trait 契约
- `ffmpeg.Decoder` 直接实现 `media_player.VideoCodec` 与 `media_player.AudioCodec`（与纯 Lin `video` VP8 与 `video-hw` 无缝热切换）；
- `sysinfo.SysInfoProvider` 区分 `LinuxProcProvider`（100% 纯 Lin）、`NativeOsProvider`（macOS/Windows 真系统调用）与 `MockSysInfoProvider`（测试），绝不静默返回假零值；
- `zip.StreamSink` 统一抽象文件与网络流写入，供 `xlsx v0.2`/`docx`/`pptx` 共享。

---

## 5. 跨主轴互相验证闭环

- **`zip v0.2` → [主轴 6](../06-office-bi-workspace.md)**：直接支撑 `xlsx v0.2` 百万行恒定内存流式写及 `docx`/`pptx` 读写。
- **`ffmpeg` 根治 → [主轴 4](../04-av-live-rtc.md)**：解锁桌面播放器与媒体工作室真实 H.264/H.265/AAC 播放能力。
- **`sysinfo` 根治 → [主轴 1](../01-microservices-cloud.md)**：激活 `ops-tui`、`grove-pulse` 与各服务面板在 macOS/Windows/Linux 三端的真实宿主机指标。
- **`cbor` + `msgpack`/`protobuf` 解封 → [主轴 1](../01-microservices-cloud.md)**：立即解绑 `webauthn` 依赖风险，并在 `#133` 修复后巩固 `etcd` 与 `grpc` 生态底座。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：全部 L1/L3 纯核保持 0 `unsafe`/0 FFI；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；L1 5 仓全过 `native`/`x86_64-linux`/`wasm32-wasi`/`js-none` `0w`。
- **Gate 5**：`BenchZipStreamWrite100MB`（RSS 恒定 `< 8 MiB`）、`BenchCsvStream100kRows`（`>= 500k 行/s`）、`BenchUuidV7Batch1M`、`BenchAnsiStripSimd`。
- **Gate 7（红牌清零实证）**：
  - `ffmpeg`：在 macOS/Linux 真机对真实 H.264+AAC `.mp4` 执行原生 `Open` → `StreamCount >= 2` → `ReadPacketBytes` → `SendPacket` → `ReceiveFrame` 解出真实非零像素帧并验证宽高与 CRC；
  - `sysinfo`：在 macOS 真机跑通 `CollectSnapshot()`，断言 `memTotalBytes > 0 && cpuCores > 0 && uptimeSecs > 0`；
  - `zip v0.2`：生成含 >70,000 个条目的 ZIP64 压缩包并由系统 `unzip -t` 校验 100% PASS；
  - 已退役旧仓顶部均挂醒目 `Deprecated` 导流横幅。

```lin
// 开发者接入示例大纲：ZIP64 恒定内存流式归档 + 真跨平台 sysinfo
var zw = try zip.StreamWriter.Create("archive_big.zip") // 自动按需升级 ZIP64
try zw.WriteEntryStream("data.csv", csvReader)
try zw.Close()

let snap = try sysinfo.CollectNative() // Linux /proc 或 macOS sysctl/Mach 真值
io.Println("CPU=${snap.cpuCores} Mem=${snap.memUsedBytes}/${snap.memTotalBytes}")
```

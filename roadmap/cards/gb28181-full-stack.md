[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 4：音视频与 RTC](../04-av-live-rtc.md) | 关联卡：[iot-media-hub v0.2 与 WebRTC](iot-media-hub-v02-and-webrtc.md)

# 设计卡：`gb28181` 完整国标安防视频联网全栈（GB/T 28181-2022 + GB 35114）

> **状态（`2026-12-29`）：`✅ 本地已达 A（Gate B PASS · 已接入 iot-media-hub v0.3，待 0.22.0 GA 发布）`**
> - 独立的完整 `gb28181` 协议库（SIP 信令 + PS/RTP 编解码与 Digest 重放防护，复用 `rtsp`/`smart-socket`/`tls`/`tlcp`/`xml`/`gm`/`asn1`）已通过 Gate B 独立验证，并已正式集成进 **`iot-media-hub v0.3.0`**（`a99bab4` **PASS**，`18/18 ×4`）。
> - Stage 3A 聚焦真实国标摄像头/模拟器联调。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **仓库名与定位**：`gb28181`（新建独立纯 Lin 库 + 可嵌入信令/收流引擎），完整实现公共安全视频监控联网国标 **GB/T 28181-2016/2022** 信令、**ISO/IEC 13818-1 MPEG-PS** 媒体流收发解复用、云台 PTZ 控制、历史录像回放/下载及 **GB 35114** 国密安全认证扩展。
- **LV 层级**：L3（领域协议与应用引擎），100% 纯 Lin（零 `unsafe`、零 FFI，核心编解码器 `@NoGC`）。
- **定级跃迁**：当前 **待建（仅 `rtsp` 内有轻量 SIP 文本解析）** → 目标 **`S · 很强`**。

---

## 2. 硬核竞品三维对比表

| 维度 | `gb28181`（Lin 目标） | **ZLMediaKit (C++)** | **WVP-GB28181-Pro (Java + ZLM)** | **Monibuca / Lal (Go)** |
|---|---|---|---|---|
| **功能覆盖** | 完整 UDP/TCP SIP 事务、Digest/GB35114、Catalog、实时点播/回放/下载、PTZ(A5)、MPEG-PS 解封装/封装(H.264/H.265/G.711A/AAC)、语音对讲(Broadcast) | 仅媒体面（RTP/PS 收流极强），不含完整 SIP 国标业务信令（需配 WVP） | 全功能国标平台（含国标级联），需 Java+ZLM+Redis+MySQL 四件套 | 轻量 Go 插件，PS 异常流容错与国密 GB 35114 覆盖弱 |
| **性能吞吐与延迟** | PS 解封装 `>= 2.0 GB/s`（零拷贝切片）；单核 `>= 1,000` 路 1080p 并发收流转发；首帧出图 `< 250ms` | 极强（C++ epoll，`>= 3 GB/s`） | 信令 Java GC 停顿 10–50ms，媒体靠 ZLM | Go 约 500–800 路/核，大流量下 GC STW 波动 |
| **体积与内存 RSS** | 独立嵌入 `< 2.5 MiB` 静态体积；空闲 RSS `< 4 MiB`，单路 4Mbps 收流增量 `< 128 KiB` | ~15 MiB 动态库 + 依赖 OpenSSL/FFmpeg | JVM 堆起步 **512 MiB – 2 GiB** | 单二进制 ~25 MiB，空闲 RSS 30–60 MiB |

---

## 3. 核心必保 vs 诚实克制边界

| 分类 | 具体清单 |
|---|---|
| **核心必保（绝不能少）** | ① **完整 MPEG-PS 解封装/封装**：PS Pack(`0xBA`)/System(`0xBB`)/PSM(`0xBC`)/PES(`0xE0`/`0xC0`)，精准分离 H.264/H.265/G.711A/AAC ES 与 90kHz PTS/DTS；② **UDP/TCP SIP 完整事务机**：`REGISTER`（Digest MD5/SHA-256 + 过期刷新）、`Keepalive` 心跳保活与离线摘除、`Catalog` 设备通道目录解析（复用 `xml` 防 XXE）、`INVITE/ACK/BYE` 实时点播与 `Playback`/`Download` 历史录像、`INFO` 暂停/拖动/倍速、`RecordInfo` 录像检索；③ **云台控制**：GB/T 28181 附录 A 8 字节 A5 PTZ 指令编码（上下左右/变倍/光圈/预置位/巡航）+ 守望/报警订阅（`SUBSCRIBE`/`NOTIFY`）；④ **传输兼容**：UDP RTP 乱序抖动窗（NACK/SSRC 校验）+ TCP 被动/主动模式（RFC 4571 2 字节长度头）；⑤ **GB 35114 国密认证**：复用 `gm`（SM2 签名 + SM3 摘要 + SM4 流加密可选）支持 A/B 级设备鉴权。 |
| **诚实克制（不盲目膨胀）** | ① 不内置完整国标上级/下级多域级联平台数据库与 Web 后台（由 `iot-media-hub v0.2` + `lindb` 承接）；② 不做语音编码转码（G.711A/AAC 透传或由上层调用 `audio`/`ffmpeg`）；③ 不在纯 Lin 库内做 AI 人脸/车牌识别（通过帧回调交给 `onnxruntime`）。 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L3: gb28181 (SIP信令事务机 + MPEG-PS引擎 + PTZ/Catalog/回放 + GB 35114)
 ├── L3: rtsp         (同层无环复用：RTP/RTCP 解包、SDP 扩展 y=/f=、H.264/H.265 FU-A 组装、GopCache)
 ├── L2: smart-socket (高并发 TCP/UDP 反应堆与连接背压)
 ├── L2: tls / tlcp   (SIP TLS / 国密信道)
 ├── L1: xml          (MANSCDP XML 解析与生成，严格拒收 XXE/DOCTYPE)
 ├── L1: gm           (SM2/SM3/SM4 支撑 GB 35114 双向认证)
 ├── L1: asn1         (X.509 国密证书校验)
 └── L1: bytes        (大端比特流读取与零拷贝切片)
```

### 核心 DIP Trait 契约
- `pub trait GbDeviceStore`：设备/通道状态持久化契约（默认内存态，生产直插 `lindb v0.2` / `postgres`）。
- `pub trait GbMediaSink`：PS 解复用后的 ES 帧输出契约（`OnVideoFrame(ssrc, codec, pts90k, isKey, nalu)` / `OnAudioFrame(...)`），直接接入 `iot-media-hub v0.2` 与 `lin-s3` 录像器。
- `pub trait GbAuthProvider`：设备密码/国密证书校验钩子（支持标准 Digest 与 GB 35114 双向认证无缝切换）。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 4（`iot-media-hub v0.2`）**：作为国标南向核心引擎，将摄像头 MPEG-PS 流实时转为 HTTP-FLV / LL-HLS / WebRTC 供浏览器播放。
- **↔ 主轴 3（[工业与 IoT](../03-industrial-iot-edge.md)）**：`modbus`/`opcua`/`power-grid` 告警直接下发 `gb28181.SendPtzPreset(camId, preset)` 转向故障设备并触发录像抓取。
- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：历史录像回放/下载流直接切片写入 `lin-s3`，设备目录与心跳审计持久化到 `lindb`。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4（代码/安全/跨目标）**：0 `unsafe`/0 FFI；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；覆盖 `0/1/7/8/14/15/16/17/20/40B` 截断 PS/SIP/XML 畸形包、XXE 拒收、CRLF 头注入拒收、SIP 重放 `nc` 拦截与 SSRC 劫持防护；跨 `x86_64-linux`/`wasm32-wasi`/`js-none` 核心解析器 `0w`。
- **Gate 5（基准测试）**：`BenchDemuxMpegPs1080p`（`>= 1.5 GB/s`，`0 allocs` 热路径）、`BenchSipCatalogParse100Ch`、`BenchPtzEncode`。
- **Gate 7（实网互操作）**：与开源 GB28181 模拟器 / FFmpeg PS-over-RTP 真实 UDP+TCP 联调跑通「注册 → 心跳 → Catalog 查目录 → INVITE 拉流解出真实 H.264 IDR 帧 → PTZ 指令 → BYE 释放」，确认无 FD/内存泄漏。

```lin
// 开发者接入示例大纲
var srv = try gb28181.Server.Start(gb28181.Config{
	sipRealm: "3402000000"
	sipServerId: "34020000002000000001"
	sipListen: "0.0.0.0:5060"
	rtpPortRange: .(30000, 30500)
	requireGb35114: false
}, lindbStore, hubMediaSink)
let stream = try srv.InviteLive("34020000001320000001", "34020000001310000001", .TcpPassive)
try srv.SendPtz("34020000001320000001", .PresetCall(1u8))
```

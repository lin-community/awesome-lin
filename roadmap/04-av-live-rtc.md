[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[国标 GB/T 28181 全栈](cards/gb28181-full-stack.md) · [iot-media-hub v0.2 与 WebRTC](cards/iot-media-hub-v02-and-webrtc.md) · [短板清零与 L1 升级](cards/c-tier-clearance-and-l1-b-upgrade.md)

# 主轴 4：音视频 · 直播中枢 · 完整国标 GB/T 28181 · RTC 会议 · 三端播放器

> **蓝图定位**：打造纯 Lin（核心协议与流媒体引擎零 FFI）+ 可选硬件加速桥（`video-hw`/`ffmpeg` 生产可用）的音视频全栈，对标 **SRS / ZLMediaKit / WVP-GB28181 / LiveKit-lite / VLC-lite**，实现「国标监控接入 → 低延迟推拉流分发 → 抗丢包 RTC 连麦 → 录像云归档 → 桌面/Web/移动端三端播放」完整生产闭环。

> **当前状态（`2026-12-29` · Lin `0.22.0` 预发布周期）：`✅ 全部核心组件本地已达 A（含 gb28181 / video-hw，待 0.22.0 GA 发布）` · `🚧 阶段 B 冲刺 S`**
> - **已完成本地升级：** `iot-media-hub` v0.2.0（`v0.3` 推进中，`15/15 ×4`，`4.0 MiB`，6 并发监听，HLS `.m3u8` `22.4k req/s`，合法 188B MPEG-TS，TLS 1.3 mTLS HTTPS/RTMPS，GB/T 28181 PS/SIP Digest 重放防护，已完成无环 DAG 模块化）；`webrtc-lite`（`9/9 ×4`）；`ffmpeg`（`C→A`，12 符号可审计 C shim）；`media`（`20/20 ×4`）；`video`（`11/11 ×4`）；`media-player`（`6/6 ×4`）。
> - **阶段 A 新建 `2/2` 全部独立验证 PASS：** 独立完整 **`gb28181`**（Gate B，复用 `rtsp`/`smart-socket`/`tls`/`tlcp`/`xml`/`gm`/`asn1`）与 **`video-hw`**（Gate C，实现 `media_player.VideoCodec` DIP，基于 `dynload ^0.1.5`）。
> - **阶段 B 冲刺 S：** `webrtc-lite` 真浏览器 WHIP/WHEP 互操作、`ffmpeg` 与 `video-hw` 接真实上游动态库/硬件编码器、桌面播放器接 `wgpu`+`window`+`miniaudio` 真机 GPU/音频输出、`iot-media-hub v0.3` 集成升级。

---

## 1. 现状评估与演进追踪

| 仓库 | LV | 当前状态（`2026-12-29`） | 非测行数 | 已验证真实能力 | 阶段二 / 开放差距 | 目标档位 |
|---|---|---|---|---|---|---|
| `rtsp` | L3 | **`✅ A`** | `4,493L` | RTP/RTCP/H.264 FU-A(`10.8 GB/s`)+GopCache+SDP+RTSP Digest+RTMP(`8.3 GB/s`)/AMF0/FLV+轻量 SIP/ONVIF | 阶段二补 H.265/AAC/Opus RTP 打包与 Enhanced RTMP 对拍 | **S** |
| `iot-media-hub` | 旗舰 | **`✅ v0.2.0 本地已达 A · 🚧 阶段二冲刺 S`** | 模块化 DAG | `15/15 ×4`，`4.0 MiB`，6 并发监听（HTTP/RTMP/RTSP/smart-mqtt/UDP RTP+RTCP），`22.4k req/s` HLS `.m3u8`，合法 4×188B MPEG-TS，TLS 1.3 mTLS HTTPS+RTMPS，GB/T 28181 PS/SIP Digest 重放防护 | 阶段二补 SM2 双证书 TLCP 监听与外网持续推流长稳（HLS 环当前为内存 12 片） | **S** |
| `webrtc-lite` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | 新建纯 Lin | `9/9 ×4`，STUN/ICE-Lite（3× 防放大）、SDP、DTLS（双 epoch 重放+恒定时间 Cookie）、SRTP GCM/CM-HMAC、NACK/PLI/FIR、RS-FEC、WHIP/WHEP 1 对 N SFU，回环 UDP 验证 | 阶段二待与真实 Chrome/Safari 浏览器完成 WHIP/WHEP 互通 | **S** |
| `media` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `5,726L+` | `20/20 ×4`，fMP4（`mvex/moof/tfhd/tfdt/trun/mdat`）+ CENC 元数据解析 + 溢出安全 B 帧 `ctts v0/v1` + MP3 桥（默认 `Demuxer.Open` 对 DRM 保持失败关闭） | 阶段二补与 VLC/Safari/FFmpeg 的长视频实播对拍 | **S** |
| `video` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `2,955L+` | `11/11 ×4`，纯 Lin RFC 6386 VP8 P-Frame 帧间编解码（静止 `-97.3%/-98.6%`、平移 GOP `-74.8%`、PSNR `44.20 dB`）+ H.264/AVC Annex-B/SPS/PPS/Slice 头解析 | H.264 目前仅头部解析；阶段二评估与标准 libvpx 码流对拍 | **A / S** |
| `media-player` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `1,310L+` | `6/6 ×4`，零依赖 `StreamSource`/`Demuxer`/`AudioOutputSink` DIP、零丢帧 `PlaybackPipeline`、`CodecRegistry` 与饱和 PCM 转换 | 阶段二接入主轴 5 `miniaudio` + `wgpu`/`window` 真机声画输出 | **S** |
| `ffmpeg` | L4 | **`✅ C→A 本地已达 A（待 0.22.0 GA）`** | C shim + Lin | `10/10 ×4`（离线 + 原生 `clang -O2 -Wall -Wextra -Werror` 12 符号 C shim），端到端解复用/解码/RGBA 缩放 CRC32 校验，跨 `x86_64-linux`/`x86_64-windows` `0w` | 阶段二接入真实上游 FFmpeg 动态库完成实盘 `.mp4`/`.mkv` 验证 | **A / S** |
| `gb28181` | L3 | **`✅ 本地已达 A（Gate B PASS）`** | 纯 Lin 平铺 `src/` | 完整 GB/T 28181 SIP + PS/RTP + Digest 重放防护，复用 `rtsp`/`smart-socket`/`tls`/`tlcp`/`xml`/`gm`/`asn1` | 阶段 B 接真实国标摄像头/模拟器与 `iot-media-hub v0.3` 联调 | **S** |
| `video-hw` | L4 | **`✅ 本地已达 A（Gate C PASS）`** | FFI 平铺 `src/` | VideoToolbox/VA-API/NVENC/MediaCodec 探测与 shim，经 `dynload ^0.1.5` 实现 `media_player.VideoCodec` | 阶段 B 接真实硬件加速动态库验证（`dynload 0.1.5` 先行发布） | **S / A** |

---

## 2. 端到端全栈架构图

```mermaid
flowchart LR
  subgraph Ingest["多协议推流与国标接入"]
    CAM["GB/T 28181 摄像头 / NVR\n(SIP + MPEG-PS/RTP + GB 35114)"]
    RTMP["RTMP / RTMPS / Enhanced-RTMP\n(OBS / FFmpeg 推流)"]
    RTSP["RTSP / RTP(UDP+TCP Interleaved)"]
    RTC_IN["WebRTC WHIP / SRTP\n(浏览器 / 移动端连麦)"]
  end

  subgraph Core["iot-media-hub v0.2 核心引擎（纯 Lin 零 FFI）"]
    GB["gb28181 全栈引擎\n(SIP信令/Catalog/PTZ/回放/PS解复用)"]
    GOP["GopCache + MPEG-TS / fMP4 / FLV 实时转封装"]
    RTC["webrtc-lite\n(ICE-Lite + DTLS-SRTP + NACK/PLI + FEC)"]
    REC["录像切片器 → lin-s3 (HLS/MP4 归档)"]
  end

  subgraph Dist["分发、互动与三端播放"]
    CDN["lin-edge v0.2\n(HTTPS/WSS/HTTP-FLV/LL-HLS 边缘缓存)"]
    DM["lin-redis v0.2 (Pub/Sub 实时弹幕)"]
    PLAY["三端播放器\n(media-player + video-hw/ffmpeg + miniaudio + wgpu/window)"]
  end

  CAM --> GB --> GOP
  RTMP --> GOP
  RTSP --> GOP
  RTC_IN --> RTC --> GOP
  GOP --> CDN --> PLAY
  GOP --> REC
  GOP --> RTC
  DM --> PLAY
```

---

## 3. 核心攻坚路径

### 3.1 独立完整国标 **`gb28181`（L3 纯 Lin）**
对标 **ZLMediaKit + WVP-GB28181**：
- **媒体层**：完整 **ISO/IEC 13818-1 MPEG-PS** 流解封装与封装（PS Pack `0xBA` / System `0xBB` / PSM `0xBC` / PES `0xE0/0xC0`），精准提取 H.264/H.265/G.711A/AAC ES 帧与 90kHz PTS/DTS，支持 UDP RTP 抖动缓冲与 TCP RFC 4571 收流。
- **信令层**：真实 UDP/TCP SIP 事务机，完整实现 `REGISTER`、`Keepalive`、`Catalog`、`INVITE/ACK/BYE`（实时点播/历史回放/下载）、`INFO` 倍速拖动、**A5 8 字节 PTZ 云台控制**、`RecordInfo` 与 `SUBSCRIBE/NOTIFY`。
- **国密扩展**：复用 `gm`（SM2/SM3/SM4）与 `asn1` 落地 **GB 35114 A/B 级双向国密鉴权与媒体流加密选项**。

### 3.2 `iot-media-hub` 升级至生产 `S` 档（v0.2）
- **真 UDP RTP/RTCP 媒体面**：支持 OBS / FFmpeg / VLC / 海康大华设备实盘推拉流。
- **真实可播 LL-HLS `.ts` / fMP4 分片托管**：`media` 补齐 188B MPEG-TS 与 CMAF fMP4 复用器，`GET /live/<id>/seg_N.ts` 与 `.m4s` 可被 VLC / Safari / `hls.js` 直接解码播放。
- **全端口 TLS 加密**：接入 `lin-community/tls` 启用 HTTPS、RTMPS、RTSPS。
- **生态联动**：对接 `smart-mqtt v0.2` 实时告警、`lin-s3` 录像归档、`lin-redis v0.2` 弹幕广播、`lin-edge v0.2` 边缘分发、`lindb v0.2` 元数据持久化。

### 3.3 **`webrtc-lite`（L3 纯 Lin）**：低延迟会议与浏览器直连
复用 `lin-link` 的 STUN/ICE-Lite + RS-FEC，补齐 **DTLS 1.2/1.3 + RFC 3711 SRTP/SRTCP + WHIP/WHEP HTTP 信令**，实现浏览器 `< 300ms` 免插件推拉流与连麦。

### 3.4 根治 `ffmpeg`（`C → A`）+ `video-hw`（L4）+ 真桌面播放器
- **`ffmpeg`（L4）**：彻底移除 `.UnsupportedAbi` 占位实现，通过 ABI 偏移表封装 `libavformat`/`libavcodec`/`libswscale`/`libswresample`，真机跑通 `.mp4`/`.mkv` 解复用与解码。
- **`video-hw`（L4 可选）**：薄封装 macOS VideoToolbox、Linux VAAPI、NVENC、Android MediaCodec，统一实现 `media_player.VideoCodec` DIP Trait。
- **三端播放器**：吃进主轴 5 的 `wgpu` + `window`（GPU 硬件 YUV 渲染）与 `miniaudio`（实时声卡输出）。

---

## 4. L4 → L3 → L2 → L1 完整分层依赖矩阵

| 层次 | 模块 | 向下依赖 | 职责 |
|---|---|---|---|
| **L4 硬件/音画出口** | `ffmpeg`（根治）, `video-hw`, `miniaudio`, `wgpu`, `window` | `dynload`, OS C API | 真实 H.264/H.265 硬/软解码、低延迟音频播放、GPU 纹理渲染 |
| **L3 媒体中枢与协议** | `iot-media-hub v0.2`, `gb28181`, `webrtc-lite`, `rtsp`, `lin-link` | `media`, `tls`, `gm`, `erasure`, `smart-mqtt`, `lin-s3`, `lin-redis` | 推拉流调度、RTP/RTMP/FLV 协议核、弱网 FEC、国标 SIP+PS、WHIP/WHEP RTC、录像归档 |
| **L2 容器/编解码/播放核** | `media`, `video`, `media-player`, `audio`, `mp3`, `audio-mixer` | `bytes`, `net-pkt`, `tls`, `image` | MP4/TS/fMP4/PS 容器封装、编解码与 A/V 同步核心 |
| **L1 纯核底座** | `net-pkt`, `erasure`, `bytes`, `xml`, `gm`, `asn1`, `lz4` | 0 外部依赖 | 校验和、RS FEC、XML（ONVIF/GB28181 Catalog）、国密认证 |

---

## 5. 跨主轴双向验证闭环

- **↔ 主轴 1（[微服务与云原生](01-microservices-cloud.md)）**：`iot-media-hub v0.2` 联合 `lin-edge v0.2`、`lin-s3`、`lin-redis v0.2`、`lindb v0.2` 跑通生产级并发压测闭环。
- **↔ 主轴 3（[工业与 IoT](03-industrial-iot-edge.md)）**：工业 Modbus/OPC UA/电力越限事件毫秒级联动 `gb28181` 抓拍与 PTZ 追踪。
- **↔ 主轴 5（[游戏 3D 与 GPU 管线](05-games-3d-creative.md)）**：复用主轴 5 的 `wgpu` + `window` + `miniaudio` 打通真桌面播放器；反向输送 `webrtc-lite` 与 `video` 支撑云游戏与远程串流。
- **↔ 主轴 6（[Office / BI 与报表](06-office-bi-workspace.md)）**：`loom-ui` + `chart` + `icons` 支撑导播台大屏，监控巡检报告走 `report` 一键导出 `xlsx`/`pdf-gen`。

---

## 6. 深化设计卡导航

- **[国标 GB/T 28181 全栈设计卡](cards/gb28181-full-stack.md)**（MPEG-PS + SIP + PTZ + 回放 + GB 35114）
- **[iot-media-hub v0.2 与 WebRTC 设计卡](cards/iot-media-hub-v02-and-webrtc.md)**（`B→S` + `ffmpeg` 根治 + 旗舰联动）
- **[短板清零与 L1 升级设计卡](cards/c-tier-clearance-and-l1-b-upgrade.md)**（含 `ffmpeg` 详细改造验收）

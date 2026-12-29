[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[国标 GB/T 28181 全栈](cards/gb28181-full-stack.md) · [iot-media-hub v0.2 与 WebRTC](cards/iot-media-hub-v02-and-webrtc.md) · [短板清零与 L1 升级](cards/c-tier-clearance-and-l1-b-upgrade.md)

# 主轴 4：音视频 · 直播中枢 · 完整国标 GB/T 28181 · RTC 会议 · 三端播放器

> **蓝图定位**：打造纯 Lin（核心协议与流媒体引擎零 FFI）+ 可选硬件加速桥（`hwcodec`/`ffmpeg` 生产可用）的音视频全栈，对标 **SRS / ZLMediaKit / WVP-GB28181 / LiveKit-lite / VLC-lite**，实现「国标监控接入 → 低延迟推拉流分发 → 抗丢包 RTC 连麦 → 录像云归档 → 桌面/Web/移动端三端播放」完整生产闭环。

---

## 1. 现状评估与真实短板

| 仓库 | LV | 现状档位 | 非测行数 | 真实能力 | 生产关键缺失（优先攻坚） | 目标档位 |
|---|---|---|---|---|---|---|
| `rtsp` | L3 | **A** | `4,493L` | RTP/RTCP/H.264 FU-A(`10.8 GB/s`)+GopCache+SDP+RTSP Digest+RTMP(`8.3 GB/s`)/AMF0/FLV+轻量 SIP/ONVIF | 纯 Sans-IO；缺 H.265/AAC/Opus RTP 打包、Enhanced RTMP、完整 MPEG-PS 与 GB28181 业务状态机 | **S** |
| `iot-media-hub` | 旗舰 | **B** | `2,855L` | HTTP/RTMP/RTSP 三监听 + GOP 秒开 + FLV/M3U8/MJPEG + 15% 丢包 FEC 连麦 + Modbus/TSDB 联动 | **缺真 UDP RTP/RTCP 媒体面、缺真实可播 HLS `.ts`/fMP4 分片托管、缺 HTTPS/RTMPS、缺主动轮询南向硬件、缺 WebRTC/SRT** | **S** |
| `media` | L2 | **B** | `5,726L` | MP4/FLV/MKV/APNG 拆复封装 + SIMD 色彩转换/缩放 | 缺标准 fMP4（CMAF `moof`/`mdat`）低延迟分片写、MPEG-TS（188B）复用/解复用、MPEG-PS 封装与 B 帧时间戳完整处理 | **A** |
| `video` | L2 | **B** | `2,955L` | 纯 Lin VP8 编解码 + YUV420p/IVF/Y4M/MJPEG | **仅支持 VP8 Intra 关键帧**，缺 VP8 P-Frame 帧间压缩与 H.264/HEVC 软/硬解桥接 | **A** |
| `media-player` | L2 | **B** | `1,310L` | `VideoCodec`/`AudioCodec` DIP 契约、A/V 同步（`<=40ms`）、3 段 EQ、LRC、播放列表 | **自身无容器拉流管线与真实音频硬件输出（需接主轴 5 `miniaudio` + `wgpu`/`window`）** | **A** |
| `ffmpeg` | L4 | **C** | `2,500L` | 动态加载 30 符号与 ABI 探测 | **待根治：`SendPacket`/`ReceiveFrame`/`StreamCount`/`ReadPacketBytes` 当前均返回 `.UnsupportedAbi`，原生路径尚未实装** | **A** |
| **空白项** | L3–L4 | **待建** | `0L` | 完整国标安防与实时通信 | 缺独立 **`gb28181`**（MPEG-PS+SIP+PTZ+GB 35114）、**`webrtc-lite`**（ICE/DTLS/SRTP）、**`hwcodec`**（VideoToolbox/VAAPI/MediaCodec） | **S / A** |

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
    PLAY["三端播放器\n(media-player + hwcodec/ffmpeg + miniaudio + wgpu/window)"]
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

### 3.4 根治 `ffmpeg`（`C → A`）+ `hwcodec`（L4）+ 真桌面播放器
- **`ffmpeg`（L4）**：彻底移除 `.UnsupportedAbi` 占位实现，通过 ABI 偏移表封装 `libavformat`/`libavcodec`/`libswscale`/`libswresample`，真机跑通 `.mp4`/`.mkv` 解复用与解码。
- **`hwcodec`（L4 可选）**：薄封装 macOS VideoToolbox、Linux VAAPI、Android MediaCodec，统一实现 `media_player.VideoCodec` DIP Trait。
- **三端播放器**：吃进主轴 5 的 `wgpu` + `window`（GPU 硬件 YUV 渲染）与 `miniaudio`（实时声卡输出）。

---

## 4. L4 → L3 → L2 → L1 完整分层依赖矩阵

| 层次 | 模块 | 向下依赖 | 职责 |
|---|---|---|---|
| **L4 硬件/音画出口** | `ffmpeg`（根治）, `hwcodec`, `miniaudio`, `wgpu`, `window` | `dynload`, OS C API | 真实 H.264/H.265 硬/软解码、低延迟音频播放、GPU 纹理渲染 |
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

[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 4：音视频与 RTC](../04-av-live-rtc.md) | 关联卡：[国标 GB/T 28181 全栈](gb28181-full-stack.md) · [短板清零与 L1 升级](c-tier-clearance-and-l1-b-upgrade.md)

# 设计卡：`iot-media-hub v0.2` + `webrtc-lite` + `ffmpeg` 根治（SRS/ZLMediaKit 生产级跃迁）

> **状态（`2026-12-29`）：`✅ iot-media-hub v0.3.0 PASS（a99bab4）+ 核心组件全部 PASS（待 0.22.0 GA 发布）` · `🚧 Stage 3A 冲刺 S`**
> - **已验证交付：**
>   - **`iot-media-hub v0.3.0`（`a99bab4` **PASS**，无环 DAG）：** 接入 `gb28181 ^0.1.0`（`GbServer` MD5/SHA-256/SM3 Digest + Catalog/Keepalive/PTZ/INVITE + `PsDemuxer` + TCP `Gb28181TcpHubBridge`）、`webrtc-lite ^0.1.0`（WHIP/WHEP HTTP 信令 + UDP `HubWebRtcUdpGateway` ICE/DTLS/SRTP/SFU）与零 CDN CSP-nonce `svg`/`icons`/`chart` 控制台；`4/4` 跨目标 `0w`，`18/18 ×4`，`7` 基准 `3.62s`（`BenchGopInstantStartFanout` `605.5 ns` `0B/0a`、`BenchV03Gb28181MpegPsDemux` `5.8 us`）；
>   - `webrtc-lite`（新建纯 Lin）：`9/9 ×4`，跨 `native`/`x86_64-linux`/`wasm32-wasi` `0w`，STUN/ICE-Lite（3× 防放大）、SDP、DTLS（双 epoch 重放+恒定时间 Cookie）、SRTP GCM/CM-HMAC（GCM `1.4 us` / `807.5 MB/s`）、NACK/PLI/FIR、RS-FEC、WHIP/WHEP 1 对 N SFU，真实 UDP 回环验证；
>   - `ffmpeg`（`C→A`）：`10/10 ×4`（离线 + 原生 `clang -O2 -Wall -Wextra -Werror` 12 符号 C shim），端到端解复用/解码/RGBA 缩放 CRC32 校验；`video-hw`（Gate C PASS，`dynload ^0.1.5` 实现 `media_player.VideoCodec` DIP）；`media`（`20/20 ×4`）、`video`（`11/11 ×4`）、`media-player`（`6/6 ×4`）同步达 A。
> - **阶段 B 诚实差距：** `webrtc-lite` 外部浏览器 WHIP/WHEP 互通、`ffmpeg`/`video-hw` 接真实上游动态库/硬解器、`iot-media-hub` SM2 双证书 TLCP 监听与持久化 HLS 分片待阶段 B 推进。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：将旗舰流媒体中枢 `iot-media-hub` 升级为**对标 SRS / ZLMediaKit / LiveKit-lite 的生产级单二进制流媒体与 IoT 融合中枢**；同步补齐纯 Lin `webrtc-lite`、`video-hw` 并彻底根治 `ffmpeg`（L4）原生解码能力。
- **LV 层级**：`iot-media-hub`（旗舰应用中枢）、`webrtc-lite`（L3 纯 Lin）、`video-hw`（L4 可选硬解）、`ffmpeg`（L4 动态绑定根治）。
- **定级跃迁**：
  - `iot-media-hub`：**`B → S`**
  - `webrtc-lite` / `video-hw`：**阶段 A 已达 `A`**
  - `ffmpeg`：**`C → A`**
  - `media` / `video` / `media-player`：**`B → A`**

---

## 2. 硬核竞品三维对比表

| 维度 | `iot-media-hub v0.2`（Lin） | **SRS 6.0 (C++)** | **ZLMediaKit (C++)** | **MediaMTX (Go)** |
|---|---|---|---|---|
| **功能覆盖** | RTMP/RTMPS + RTSP(UDP/TCP) + 真可播 LL-HLS(`.ts`/`.m4s`) + HTTP-FLV(HTTPS) + `gb28181` 全栈 + `webrtc-lite`(WHIP/WHEP) + `smart-mqtt` IoT 告警联动 + `lin-s3` 录像 | RTMP/HLS/WebRTC/SRT/GB28181(基础)，生态成熟，无原生 IoT/Modbus | 全协议（缺完整 SIP 业务态），C++ 性能王者 | RTMP/RTSP/HLS/WebRTC/SRT 极简转发，单二进制好用 |
| **性能吞吐与延迟** | GOP FLV 分发 `6.76 GB/s`（实测）；RTSP/RTMP 首帧 `< 200ms`；WHIP/WHEP `< 300ms`；单机 `>= 2,000` 路并发拉流 | 协程模型单核 ~3,000 路，延迟 200–500ms | 多线程 epoll 单核 ~5,000 路 | Go 单核 ~1,500 路，高并发下 GC 抖动 |
| **体积与内存 RSS** | 静态 Linux `--no-libc --strip` **`<= 3.5 MiB`**；空闲 RSS **`< 5 MiB`** | ~12 MiB 二进制 + 动态库，空闲 RSS ~25 MiB | ~15 MiB + OpenSSL/FFmpeg，空闲 RSS ~30 MiB | ~28 MiB Go 静态二进制，空闲 RSS ~35 MiB |

---

## 3. 核心必保 vs 诚实克制边界

| 分类 | 具体清单 |
|---|---|
| **核心必保（根治 v0.1 全部短板）** | ① **真 UDP RTP/RTCP 媒体面**：RTSP `SETUP` 真正分配/绑定 UDP RTP+RTCP 端口对（保留 TCP `$` Interleaved），收发真实 H.264/H.265/AAC RTP 包与 RTCP SR/RR；② **真实可播 HLS `.ts` / CMAF fMP4 分片**：在 `media` 补齐 188B MPEG-TS（PAT/PMT/PES）与 fMP4（`ftyp`/`moov`/`moof`/`mdat`）复用器，`GET /live/<id>/seg_N.ts` 与 `.m4s` 可被 VLC / Safari / `hls.js` 直接解码播放；③ **全端口 TLS 加密**：接入 `lin-community/tls` 启用 HTTPS（FLV/HLS/Console）、RTMPS 与 RTSPS；④ **完整接入 `gb28181`**：实时接管国标摄像头注册、目录、点播、PTZ 与回放；⑤ **`webrtc-lite`（WHIP/WHEP）**：STUN/ICE-Lite + DTLS 1.2/1.3 + SRTP(AES-GCM/CM) + NACK/PLI + `erasure` RS-FEC；⑥ **生态联动**：南向接 `smart-mqtt v0.2` 实时订阅 IoT 告警，录像归档直写 `lin-s3`，弹幕走 `lin-redis v0.2` Pub/Sub，元数据落 `lindb v0.2`，外部由 `lin-edge v0.2` 反代缓存；⑦ **`ffmpeg` 根治**：补齐 `libavformat`/`libavcodec`/`libswscale` 真原生解复用与解码，不再返回 `.UnsupportedAbi`。 |
| **诚实克制** | ① 不内置纯 Lin H.264/H.265 软件编码器（直播转发坚持零转码透传，转码需求显式走 `ffmpeg`/`video-hw`）；② `webrtc-lite` 首期聚焦 1 对 N 直播推拉（WHIP/WHEP）与 4–8 人连麦 SFU，不做百人级 Simulcast/SVC 复杂路由；③ SRT 协议预留扩展槽。 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
Application: iot-media-hub v0.2 (HTTP/HTTPS + RTMP/RTMPS + RTSP/UDP + GB28181 + WHIP/WHEP + Studio)
 ├── L3: gb28181       (完整国标 SIP + MPEG-PS + PTZ + GB 35114)
 ├── L3: webrtc-lite   (ICE-Lite + DTLS + SRTP + WHIP/WHEP)
 ├── L3: smart-mqtt    (IoT 传感器实时告警事件总线)
 ├── L3: s3 / redis / postgres(lindb) (录像归档 / 弹幕分布式广播 / 设备元数据)
 ├── L3: rtsp          (RTP/RTCP/H.264+H.265/RTMP/FLV/GopCache)
 ├── L3: lin-link      (STUN/ICE-Lite + RS-FEC 连麦通道)
 ├── L3: chart v0.2    (导播台实时码率/丢包图表)
 ├── L2: media         (MPEG-TS 188B + CMAF fMP4 + MP4 录制复用)
 ├── L2: tls           (HTTPS / RTMPS / RTSPS / DTLS 加密基座)
 ├── L2: loom-ui / icons (Web 导播台与矢量图标)
 ├── L2: media-player + video (纯 Lin VP8 DIP 播放与预览)
 └── L4 (可选独立播放器/转码进程): ffmpeg (根治后) / video-hw / miniaudio / wgpu / window
```

### 核心 DIP Trait 契约
- `pub trait SegmentStore`：HLS `.ts`/`.m4s` 与录像分片存储契约（内存环形缓冲 / `storage-kit` 本地盘 / `lin-s3` 远端桶三实现互换）。
- `pub trait DanmakuBroker`：弹幕广播契约（单机内存 / `lin-redis v0.2` Pub/Sub 集群透明切换）。
- `pub trait media_player.VideoCodec`：纯 Lin `video` VP8、`ffmpeg` 解码器与 `video-hw` 硬解统一实现同一 DIP 接口，核心服务端继续保持 100% `[pure]` 零 FFI。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：联合 `lin-edge v0.2`、`lin-s3`、`lin-redis v0.2`、`lindb v0.2` 跑通高并发直播+存储+弹幕集群闭环。
- **↔ 主轴 3（[工业与 IoT](../03-industrial-iot-edge.md)）**：现场 `modbus`/`opcua` 采集的越限事件经 `smart-mqtt v0.2` 推入中枢触发国标抓拍。
- **↔ 主轴 5（[游戏与 GPU 管线](../05-games-3d-creative.md)）**：桌面播放器端吃进 `wgpu` + `window` + `miniaudio`，实现硬件 YUV 渲染与实时声卡播放。
- **↔ 主轴 6（[Office / BI 与报表](../06-office-bi-workspace.md)）**：导播台嵌入 `chart v0.2` 码率/丢包曲线与 `icons`，告警巡检报告一键导出 `xlsx v0.2` / `pdf-gen v0.2`。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–5**：核心服务端 100% 纯 Lin（0 `unsafe`/0 FFI）；6 目标 `lin check --deny-warnings` `0w`；`--opt none/size/speed` + `--race` 全绿；`BenchTsFmp4Mux1080p`（`>= 1.5 GB/s`）、`BenchSrtpSealUnseal`（`>= 400 MB/s`）、`BenchGopFlvFanout`（`>= 6 GB/s`，`0 allocs`）。
- **Gate 7（真第三方客户端互操作，零 Mock）**：
  1. `ffmpeg -re -i sample.mp4 -c copy -f flv rtmp://127.0.0.1:1935/live/cam1` 真实推流；
  2. `ffprobe` / `vlc` 拉取 `https://127.0.0.1:8443/live/cam1.flv`、`https://127.0.0.1:8443/live/cam1.m3u8`（真实 `.ts`/`.m4s` 分片解码出帧）、`rtsp://127.0.0.1:8554/live/cam1`（UDP RTP 真收帧）；
  3. Chrome 浏览器经 WHIP/WHEP 实连 `webrtc-lite` 出画面；
  4. `ffmpeg`（L4）独立测试对真实 `.mp4` 执行 `StreamCount`/`ReadPacketBytes`/`SendPacket`/`ReceiveFrame` 解出非零像素 RGBA 帧并校验 CRC。

```lin
// 开发者接入示例大纲
var cfg = iot_media_hub.HubServerConfig.Production(tlsServerCfg)
cfg.enableGb28181 = true
cfg.enableWebRtcWhip = true
cfg.segmentStore = .S3(linS3Client, "recordings")
cfg.danmakuBroker = .Redis(linRedisPool)
var hub = try iot_media_hub.HubServer.Start(cfg)
```

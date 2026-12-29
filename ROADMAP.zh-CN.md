<div align="center">

# Lin 社区四层分形生态蓝图 v3.0（Roadmap）

**一花一世界 · 一叶一菩提 —— 6 大核心主轴同步推进 × 相互验证 × 10 大共用大动脉 × 18 张单库/单系统深度设计卡**

[**返回 Awesome Lin 清单**](README.zh-CN.md) · [**自由认领任意项 / 脑补新提案**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**官方包索引**](https://linlang-dev.github.io/packages/) · [**贡献指南**](CONTRIBUTING.md)

[English](ROADMAP.md) | 简体中文

</div>

---

> **治理总纲：高兼容、可扩展、功能可克制但核心绝不能少、零样子货。**
> - **全量并发开放认领（不限时间、不限并发人数）**：6 大主轴、长尾孵化池与 18 张设计卡中的**任意库/系统，以及跳出清单的任意全新脑补创意**，即日起全面开放社区并发认领——绝不设名额锁或排期锁！
> - **三道客观质量闸门（防低质 PR 爆炸，绝不误伤高质量贡献者）**：
>   1. **先上架索引再提 1 行收录 PR**：独立库必须先发布并确认上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 索引，才允许向 `awesome-lin` 提交 1 行收录 PR（保持首页 `README.zh-CN.md` 极度克制，天然挡掉空壳与假仓）；
>   2. **先开 Issue 认领 + 强制勾选 5 项硬自检（严禁盲提占位 PR）**：开工前通过 [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 开 Issue 认领并勾选 5 项硬自检（三件套+`--race` `0w`、`@Bench`、真实外部对拍或无头 `Mock*`、LV DAG `scripts/check_lv.py`、安全合规红线）；
>   3. **14 天无可见可编译进展自动释放认领**：连续 **14 天**无可见可编译提交即自动释放，防止占坑停滞。

---

## 核心维护组进展与生态现状（截至 Lin `0.22.0` 周期）

- **已完成核心里程碑**：
  - 全生态 `180+` 既有社区包完成 `LV` 无环分层治理与性能压榨；
  - 首批 **10 个高杠杆共享底座库**（`erasure`、`storage-kit`、`loom-ui`、`gui-kit`、`lin-link`、`text-rope`、`net-pkt`、`vt100`、`media-player`、`rtsp`）与 **5 个标杆旗舰系统**（`lin-edge`、`lindb`、`lin-redis`、`lin-bastion`、`iot-media-hub`）均已本地开发完备并通过四档差分/竞态与真工具联调，**待 `lin 0.22.0` 正式发版后统一上架官方包索引**。
- **v3.0 下一阶段实话实干（不护短、零样子货）**：
  - 对标业界生产竞品（Nginx/Caddy、RustFS/MinIO、SQLite/PG、Redis、JumpServer/RustDesk、SRS/ZLMediaKit、excelize、Bevy/wgpu），诚实识别现有半成品短板（如 `lin-edge`/`lin-bastion` 补真 TLS/WebSocket 代理、`iot-media-hub` 补真 UDP RTP/可播 HLS 分片、`xlsx` 补样式/合并/流式、`chart` 扩 12+ BI 图型、`wgpu`+`window`+`miniaudio` 补真 GPU 窗口反哺全生态），以 **6 大主轴同步推进、互相验证、18 张深度设计卡**驱动全生态冲刺生产级！

---

## 四层分形蓝图结构（Level 0 → Level 3）

```mermaid
flowchart TD
    L0["Level 0: ROADMAP.zh-CN.md / ROADMAP.md (全生态总网 · 6 大主轴 · 10 大动脉 · 开放宪章)"]
    P1["01 主轴 1: 微服务 · 云原生 · 分布式存储"]
    P2["02 主轴 2: Lin-OS · RTOS · MicroVM 虚拟化"]
    P3["03 主轴 3: 工业 PLC · 能源 · 海洋 · 车控 · 读卡"]
    P4["04 主轴 4: 音视频 · 直播 · 完整 GB28181 · RTC"]
    P5["05 主轴 5: 游戏 · 3D/物理 · GPU 窗口反哺"]
    P6["06 主轴 6: Office · Excel · BI 图表 · 报表反哺"]
    P7["07 长尾孵化池: 14 冷门高刚需单库 + 远期垂直池"]
    Cards["Level 2: roadmap/cards/*.md (18 张单库/单系统深度设计卡 · 竞品三维对比 · Gate 1-7)"]
    LV["Level 3: L4 应用/FFI -> L3 协议/中间件 -> L2 引擎/核心 -> L1 基础算法 严格无环依赖"]

    L0 --> P1 & P2 & P3 & P4 & P5 & P6 & P7
    P1 & P2 & P3 & P4 & P5 & P6 & P7 --> Cards --> LV
```

---

## 六大主轴同步推进 × 相互验证共振全景

六大主轴绝非孤岛，而是**互相喂单、互相压测、互相反哺底层大动脉**的协同网络：

```mermaid
flowchart LR
    P1["主轴 1: 微服务 · 云原生 · 存储"]
    P2["主轴 2: Lin-OS · RTOS · VMM"]
    P3["主轴 3: 工业 · 能源 · 海洋 · 车控"]
    P4["主轴 4: 音视频 · 直播 · GB28181 · RTC"]
    P5["主轴 5: 游戏 · 3D · GPU 与窗口"]
    P6["主轴 6: WPS/Office · BI · 报表"]

    P1 <-->|"MicroVM 沙箱承载 lin-edge/lin-fn; lin-vmm 复用 net-pkt/storage-kit"| P2
    P2 <-->|"--bare 共用内核/fs-bare/net-bare/mcu-hal 真板与 QEMU 验证"| P3
    P3 <-->|"Modbus/OPC-UA 告警联动 GB28181 抓拍; smart-mqtt/tsdb-ring 互通"| P4
    P5 -->|"真实 wgpu/window/miniaudio/TrueType 反哺桌面播放器与渲染"| P4
    P5 -->|"GPU+OS 窗口+IME+字体排版反哺 gui-kit 桌面办公壳"| P6
    P6 -->|"loom-ui+chart+svg+icons+xlsx/pdf 报表反哺全部后台与导出"| P1
    P6 -->|"SCADA/能源/安防日报导出与监控大盘组件"| P3
    P4 <-->|"lin-edge CDN 分发 + lin-s3 录像归档 + lin-redis 弹幕"| P1
```

### 六大主轴交叉验证矩阵

| 主轴 | 核心建设方向 | 互证与反哺关系 |
| :--- | :--- | :--- |
| **[01 微服务 · 云原生 · 存储](roadmap/01-microservices-cloud.md)** | 厘清网关侧 LB（`lin-edge`）vs 客户端 LB（`service-kit`+`grpc`）、统一 `nacos`/`etcd` 发现、**新建对标 RustFS/MinIO 的 `lin-s3`（含 `loom-ui` Web Console）**、`lin-edge`/`lindb`/`lin-redis`/`lin-bastion` v0.2 升级、`otel`+2FA/Passkey+`cbor`、`quic`/HTTP3 | 为主轴 4/5/6 提供统一边缘网关、对象存储、数据库、缓存与鉴权底座；引入主轴 2 `lin-vmm` 沙箱与主轴 6 图表/报表导出 |
| **[02 Lin-OS · RTOS · 虚拟化](roadmap/02-lin-os-virtualization.md)** | `lin-os` 裸机微内核、`lin-rtos` 硬实时内核、`fs-bare`/`net-bare` 零堆核心、Firecracker 级 `lin-vmm`（`vmm-kvm`/`vmm-hvf`）与 `lin-ctr` | 用主轴 1 的 `lindb`/`lin-redis`/`lin-fn` 烤机 `virtio-blk/net` 与冷启沙箱；与主轴 3 共用 `--bare` `@NoGC` 固件基座 |
| **[03 工业 · 能源 · 海洋 · 车控](roadmap/03-industrial-iot-edge.md)** | 深化 `modbus`/`can`/`smart-mqtt`/`tsdb-ring`/`mcu-hal`，新建 `opcua`/`s7-plc`/`iec-power`/`nmea`/`auto-diag`/`smartcard`+`pcsc`/`serial`/`ble` | 传感器越限联动主轴 4 GB28181 抓拍；边缘数据归档主轴 1 `lin-s3` 并由主轴 6 导出工业日报；共享主轴 2 `--bare` 实时内核 |
| **[04 音视频 · 直播 · GB28181 · RTC](roadmap/04-av-live-rtc.md)** | 升级 `iot-media-hub` v0.2（真 UDP RTP/RTCP + 可播 HLS `.ts`/fMP4）、新建完整国标 **`gb28181`**（MPEG-PS + SIP + GB 35114）、`webrtc-lite`、`hwcodec` 与三端播放器 | 吃主轴 5 `wgpu`+`window`+`miniaudio` 实现真桌面硬件渲染播放；吃主轴 1 `lin-edge` CDN + `lin-s3` 录像 + `lin-redis` 弹幕 |
| **[05 游戏 · 3D · GPU 窗口反哺](roadmap/05-games-3d-creative.md)** | 打穿 **`window` + `wgpu` + `miniaudio` + `GfxSurface` 统一 GPU/窗口/IME/音频管线**，升级 `render3d`/`physics2d/3d`/`tilemap`/`godot`、5 大可玩 Showcase 与 `--hot-update` 热更 | **生态图形心脏**：真 GPU + OS 窗口 + IME + 低延迟音频直接反哺主轴 4 播放器与主轴 6 桌面 WPS/Office；资产热更走主轴 1 `lin-s3`+`lin-edge` |
| **[06 WPS/Office · BI · 报表反哺](roadmap/06-office-bi-workspace.md)** | 升级 `xlsx` v0.2（样式/合并/公式/百万行流式）与 `chart`（12+ BI 图型），新建 `svg`/`icons`/`report`/`docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` | 为全部 6 大主轴后台提供统一 `DataFrame → Report → XLSX/PDF/HTML/SVG` 商业报表与图标大盘；桌面端吃主轴 5 GPU 窗口升级 |

---

## 十大跨主轴共用大动脉

所有新建与升级工作**严禁重复造轮子**，统一沉淀到 10 条严格遵守 `L1 → L4` 无环分层的共用大动脉：

| # | 共用大动脉 | 核心库 | LV 层级 | 核心契约与职责 |
| :-: | :--- | :--- | :---: | :--- |
| 1 | **微服务治理骨架** | `service-kit` + `resilience` + `config` | L1/L2/L3 | 5 大 Trait（`Registry`/`LoadBalancer`/`Middleware`/`Codec`/`HealthProbe`）统一网关与客户端 LB |
| 2 | **高性能传输与加密** | `smart-socket` ↔ `tls` / `tlcp` ↔ `grpc` / `ws` / `quic` | L2 | 原生 TLS 1.3 + 国密 TLCP 双合规通道，彻底告别调用外部 `curl` 子进程 |
| 3 | **持久化与纠删码** | `storage-kit` + `erasure` + `raft` | L1/L2 | `PageIo` + CRC32C WAL + LRU `PageCache` + SIMD RS 纠删码 Bit-rot 自愈 + Sans-IO Raft |
| 4 | **零信任身份与观测** | `otel` + `prometheus` + `auth-extra` + `jwt` + `oauth2` + `webauthn` + `cbor` | L1/L3 | W3C TraceContext、OTLP/gRPC+HTTP、2FA/Passkey 统一身份、独立 RFC 8949 `cbor` |
| 5 | **Web/桌面 UI 与图表** | `loom-ui` + `gui-kit` + `svg` + `icons` + `chart` | L2/L3 | Lin Cyan 双主题 Web 管理台（`lin-s3`/`lin-edge`/`lin-bastion`/`iot-media-hub` 共享）+ 12+ BI 图型 |
| 6 | **封包与抗弱网隧道** | `net-pkt` + `lin-link` + `smux` + `rudp` | L2/L3 | L2–L4 零拷贝封包（供裸机/VMM）+ X25519/RS-FEC 15% 丢包恢复多路复用 |
| 7 | **原生 GPU/窗口/音频** | `window` + `wgpu` + `miniaudio` + `font` + `text` | L2/L4 | 主轴 5 扛起打穿，统一 `GfxSurface` + 原生 IME + 无锁音频回调，反哺主轴 4 与主轴 6 |
| 8 | **时序压缩与消息总线** | `tsdb-ring` + `smart-mqtt` + `nats` + `kafka` | L3 | `@NoGC` 边缘时序压缩 + 单二进制 MQTT Broker + 云端高吞吐事件流 |
| 9 | **数据与商业报表导出** | `dataframe` + `xlsx` + `pdf-gen` + `report` + `barcode` | L2/L3 | 统一 `DataFrame → Report → XLSX/PDF/HTML/SVG` 流水线，百万行恒定内存流式导出 |
| 10 | **裸机与安全基础算法** | `bytes` + `encoding` + `zstd-pure`/`lz4`/`gzip` + `gm` + `mcu-hal` | L1/L3 | 零 FFI 确定性基座，通吃 native / `wasm32` / `js-none` / 移动三端 / `--bare` |

---

## 后期开放扩展宪章（0 破坏接入第 7/8/N 主轴）

1. **严格单向依赖（`scripts/check_lv.py --strict`）**：`L4 (应用/FFI/旗舰) → L3 (协议/中间件) → L2 (引擎/核心) → L1 (零依赖基础) → std/core`。跨层扩展一律通过 DIP Trait（`PageIo`、`VideoCodec`、`Registry`、`GfxSurface`、`CardTransport`、`ByteStreamPort`、`HypervisorBackend`）注入。
2. **新主轴准入三问**：任何新主轴或大提案只需说明：① 复用哪 `>=3` 条既有大动脉；② 能为哪些主轴提供反向验证或生态收益；③ 列出明确克制边界与 Gate 1–7 真外部工具验收方案。
3. **冷门高刚需库与长尾孵化**：高频刚需单库（如 `cbor`、`magic-mime`、`validator`、`migrate`、`job-queue`、`casbin`、`webhook`、`pinyin` 等 14 项）与远期垂直领域统一收纳在 [07-longtail-incubator.md](roadmap/07-longtail-incubator.md)，社区可随时并发认领，成熟即毕业。

---

## 完整分形导航表（7 份领域卷 + 18 张深度设计卡，一键直达）

### Level 1 — 六大核心主轴与长尾孵化池（7 份）

| 编号 | 领域卷 | 核心涵盖方向 |
| :---: | :--- | :--- |
| `01` | [roadmap/01-microservices-cloud.md](roadmap/01-microservices-cloud.md) | 主轴 1：微服务治理、`service-kit`、`lin-s3`、`lin-edge`/`lindb`/`lin-redis`/`lin-bastion` v0.2、`nacos`/`etcd`/`grpc`/`otel`/`quic` |
| `02` | [roadmap/02-lin-os-virtualization.md](roadmap/02-lin-os-virtualization.md) | 主轴 2：`lin-os` 微内核、`lin-rtos`、`fs-bare`/`net-bare`、`lin-vmm` (`vmm-kvm`/`vmm-hvf`)、`lin-ctr` |
| `03` | [roadmap/03-industrial-iot-edge.md](roadmap/03-industrial-iot-edge.md) | 主轴 3：工业 PLC (`modbus`/`opcua`/`s7-plc`)、光储充 (`iec-power`)、海洋 (`nmea`)、车控诊断 (`can`/`auto-diag`)、合规读卡 (`smartcard`/`pcsc`) |
| `04` | [roadmap/04-av-live-rtc.md](roadmap/04-av-live-rtc.md) | 主轴 4：`iot-media-hub` v0.2、完整国标 `gb28181`、`rtsp`、`webrtc-lite`、`hwcodec`、三端 `media-player` |
| `05` | [roadmap/05-games-3d-creative.md](roadmap/05-games-3d-creative.md) | 主轴 5：`window`+`wgpu`+`miniaudio` GPU 窗口大动脉、`render3d`/`physics2d/3d`/`tilemap`/`godot`、5 大可玩游戏与 `--hot-update` |
| `06` | [roadmap/06-office-bi-workspace.md](roadmap/06-office-bi-workspace.md) | 主轴 6：`xlsx` v0.2、`chart` 12+ BI 图、`svg`/`icons`/`report`、`pdf`/`pdf-gen`、`docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` |
| `07` | [roadmap/07-longtail-incubator.md](roadmap/07-longtail-incubator.md) | 长尾孵化池：14 个冷门高刚需单库（`cbor`/`magic-mime`/`validator`/`migrate`/`job-queue`/`webhook` 等）+ 远期垂直池 |

### Level 2 — 19 张单库 / 单系统深度设计卡（统一 6 节模板：竞品三维对比 · 克制边界 · LV 依赖树 · 跨轴互证 · Gate 1–7）

| # | 深度设计卡 | 归属主轴 | 核心升级 / 新建目标 |
| :-: | :--- | :---: | :--- |
| 01 | [service-kit-and-lb.md](roadmap/cards/service-kit-and-lb.md) | 主轴 1 | 新建 `L2` 微服务治理骨架（5 大 Trait + P2C/EWMA 统一客户端/网关 LB） |
| 02 | [grpc-smart-socket-and-nacos.md](roadmap/cards/grpc-smart-socket-and-nacos.md) | 主轴 1 | `smart-socket` 原生 TLS/TLCP、`grpc` 全双工 BidiStream、`nacos` 2.x gRPC 9848 长连推送 |
| 03 | [lin-s3-rustfs-minio.md](roadmap/cards/lin-s3-rustfs-minio.md) | 主轴 1 | 新建对标 RustFS/MinIO 的 `lin-s3`（Multipart + `erasure` Bit-rot 自愈 + `loom-ui` Console + IAM/Webhook） |
| 04 | [lin-edge-v02.md](roadmap/cards/lin-edge-v02.md) | 主轴 1 | `lin-edge` v0.2：真 TLS 1.3 / TLCP 终结 + HTTP/2 + WebSocket 代理 + 零缓冲流式转发 |
| 05 | [lindb-and-lin-redis-v02.md](roadmap/cards/lindb-and-lin-redis-v02.md) | 主轴 1 | `lindb`（PG TLS/ALTER/FK/窗口/CTE/Group Commit）+ `lin-redis`（TLS/主从 `PSYNC`/Streams/阻塞队列） |
| 06 | [lin-bastion-v02.md](roadmap/cards/lin-bastion-v02.md) | 主轴 1 | `lin-bastion` v0.2：真 HTTPS + WebSocket↔目标 SSH TCP 代理 + SFTP + 真桌面捕获注入 |
| 07 | [auth-otel-cbor-stack.md](roadmap/cards/auth-otel-cbor-stack.md) | 主轴 1 / 全轴 | 独立 L1 `cbor` 解绑 `webauthn`、`otel` 补 OTLP/gRPC + Logs、`jwt` 补 RS256/ES256 签发 |
| 08 | [lin-os-rtos-and-vmm.md](roadmap/cards/lin-os-rtos-and-vmm.md) | 主轴 2 | `lin-os` + `lin-rtos` + `fs-bare`/`net-bare` + `lin-vmm` (`vmm-kvm`/`vmm-hvf`) + `lin-ctr` |
| 09 | [quic-and-http3.md](roadmap/cards/quic-and-http3.md) | 主轴 1 / 4 | 纯 Lin RFC 9000–9114 `quic` + HTTP/3（QPACK + 连接迁移 + 无队头阻塞） |
| 10 | [game-gpu-window-stack.md](roadmap/cards/game-gpu-window-stack.md) | 主轴 5 → 4/6 | `wgpu` + `window`（含 IME/剪贴板）+ `miniaudio` + `GfxSurface` 反哺播放器与桌面 Office |
| 11 | [gb28181-full-stack.md](roadmap/cards/gb28181-full-stack.md) | 主轴 4 / 3 | 完整国标 `gb28181`（MPEG-PS + UDP/TCP SIP + PTZ/历史回放 + GB 35114 国密认证） |
| 12 | [iot-media-hub-v02-and-webrtc.md](roadmap/cards/iot-media-hub-v02-and-webrtc.md) | 主轴 4 | `iot-media-hub` v0.2（真 UDP RTP/RTCP + 可播 HLS `.ts`/fMP4 + `webrtc-lite` + 硬件编解码） |
| 13 | [industrial-protocols-stack.md](roadmap/cards/industrial-protocols-stack.md) | 主轴 3 | `opcua`/`s7-plc`/`iec-power`/`nmea`/`auto-diag`/`smartcard`/`pcsc` + `modbus`/`can`/`smart-mqtt` 深化 |
| 14 | [xlsx-v02-enterprise.md](roadmap/cards/xlsx-v02-enterprise.md) | 主轴 6 | `xlsx` v0.2 对标 `excelize`/EasyExcel：`styles.xml` + `mergeCells` + 公式求值 + 百万行流式 |
| 15 | [chart-svg-icons-report.md](roadmap/cards/chart-svg-icons-report.md) | 主轴 6 | `chart` 扩 12+ BI 图型 + `svg`/`icons`/`report` 统一报表引擎 + `pdf`/`pdf-gen` 字体子集与加密 |
| 16 | [office-docx-pptx-crdt-diagram.md](roadmap/cards/office-docx-pptx-crdt-diagram.md) | 主轴 6 | `docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` + `gui-kit` GPU 桌面化 → 开源 WPS/Office |
| 17 | [middleware-b-to-a-batch.md](roadmap/cards/middleware-b-to-a-batch.md) | 主轴 1 / 全轴 | 批量升级关键中间件：`kafka`/`mongo`/`k8s`/`s3`/`llm`(去 `curl` 换原生 TLS)/`agent`/`git`/`db`/`orm` |
| 18 | [c-tier-clearance-and-l1-b-upgrade.md](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md) | 全轴 Wave 0 | 彻底清零生态短板仓（`sysinfo`/`ansi`/`ffmpeg` 等）+ L1 压缩/数据基础库（`zip` ZIP64、`csv`/`uuid`/`semver`/`ulid`）升级 |
| 19 | [lin-on-rails-framework.md](roadmap/cards/lin-on-rails-framework.md) | 主轴 1 / 全轴 | 新建 `lin-rails` 全栈框架（AI-Native 纵向切片 + `@Embed` 滚动迁移 + 双模视图 + `starter`/`pro`/`gov-pqc`） |

---

## 不可逾越的安全与合规红线（零容忍）

1. **内存与密码安全**：`unsafe`/指针/SIMD 热路径必须无溢出减法边界（`end - pos >= N`）；所有解析器/解压器强制防炸弹与路径穿越阻断；密码学严禁秘密索引查表，必须常数时间实现 + `Zeroize()` + `known_hosts` Fail-Closed；KMS 根密钥永不明文落盘。
2. **智能卡 / NFC / RFID 合规红线（`smartcard`/`pcsc`）**：仅支持公开标准协议（ISO 7816、NDEF、EMV 公开目录、PBOC/JT/T 978、PIV/OpenPGP/FIDO2 CTAP2）；**绝对禁止任何非授权破解、密钥爆破、嗅探或防拷贝克隆功能**（禁 Crypto-1 Darkside/Nested）。
3. **车控与金融诚实红线（`auto-diag` / `orderbook` / `ledger`）**：车控协议明确限定科研原型、诊断与仿真座舱，**绝不宣称替代 ISO 26262 ASIL-D 量产线控**；金融撮合与账本核明确限定技术清结算核，不涉及持牌支付通道。
4. **版权与诚实定界**：游戏模拟器严禁包含商业版权 ROM/BIOS；浏览器核严禁套壳 WebView；未实现的操作系统平台必须返回显式 `.Unsupported` 错误，严禁静默返回 `0`。

---

## 6 条硬验收标准（Gate 1–7）与自由认领流程

1. **三件套与跨目标 `0` 告警**：`lin fmt --check .`、`lin check --deny-warnings --include-tests`、`lin test --no-cache`（`--opt none/size/speed` + `--race`）及适用跨目标（`x86_64-linux`/`wasm32-wasi`/`js-none`/`--bare`）全 `0w`。
2. **LV 分层与纯 Lin 边界**：通过 `scripts/check_lv.py --strict`（零环、零向上依赖）；纯 Lin 包不手写 `pure` 且非测试 `src/` 零 FFI；`L4` 硬件 FFI 统一基于 `dynload >=0.1.5` 并自带无头 `Mock*` 驱动。
3. **安全与对抗测试**：覆盖 `0/1/7/8/15/16/17B`、截断、畸形、防炸弹与并发竞态测试，遵守全部安全合规红线。
4. **真实外部工具或标准向量对拍（零假壳）**：提供 1 分钟可复现的主流外部客户端/工具互操作（如 `curl`/`psql`/`redis-cli`/`aws-cli`/`ffmpeg`/`LibreOffice`/`QEMU`）或公开 RFC/ISO 测试向量验证。
5. **基准与双语文档**：包含核心热路径 `@Bench` 基准、中英文 `README`（诚实写清边界）与可运行示例。
6. **规范卫生与收录先后顺序**：UTF-8 无 BOM + LF、零本机路径、库仓 `lin.toml` 零 `path =`、无 `v` 前缀 SemVer Tag，**先上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后再向 `awesome-lin` 提交 1 行收录 PR**。

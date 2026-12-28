<div align="center">

# Lin 社区纵横双维交叉互补能力网蓝图（Roadmap）

**纵轴 8 大技术能力域（`T1–T8`，严格 `L1 → L4` 可复用单库）× 横轴 8 大行业场景矩阵（`V1–V8`，跨行业交叉互补组装）**

[**返回 Awesome Lin 清单**](README.zh-CN.md) · [**认领任务 / 自由脑补提案**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**官方包索引**](https://linlang-dev.github.io/packages/) · [**贡献指南**](CONTRIBUTING.md)

[English](ROADMAP.md) | 简体中文

</div>

---

> **使用本蓝图前必读（分批开放认领与三道防 PR 爆炸闸门）：**
> - **单库沉淀优先，绝不把通用核埋死在单个案例里**：纵轴 `T1–T8` 的每一项能力均沉淀为严格遵守 `L1 → L4` 无环分层（`scripts/check_lv.py`）的独立社区单库，让横轴 `V1–V8` 多个行业反复复用同一底座，实现乘数效应。
> - **分批开放认领（`Phase 3-A` 首批仅开放 12 个最高复用底座单库）**：为防止低质量占位 PR 洪泛与首页画大饼，首批结构化认领**仅开放下方 12 个最高复用底座单库**；其余 `T1–T8` 扩展库与 8 大行业场景（`V1–V8`）定位为 **「长期全景参考池 / 成品 Showcase 展厅（只收已跑通成品，不在 `README.zh-CN.md` 设缺失催交占位表）」**，同时持续欢迎社区通过 [认领蓝图 / 自由脑补提案 Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 自由提案全新单库或行业应用！
> - **三道防 PR 爆炸闸门**：
>   1. **先上架索引再提 1 行收录 PR**：必须先发布并确认上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 索引，才允许向 `awesome-lin` 提交 1 行收录 PR（直接挡掉空壳与假仓）；
>   2. **先开 Issue 认领 + 强制勾选 5 项硬自检（严禁盲提占位 PR）**：必须先通过 `claim_roadmap.yml` 开 Issue 认领并强制勾选 5 项硬自检（三件套+`--race`、`@Bench`、真实外部对拍或无头 `Mock*`、LV DAG `check_lv.py`、安全合规红线），盲提占位 PR 将被直接关闭；
>   3. **14 天无可见可编译进展自动释放认领**：连续 **14 天**无可见可编译提交即自动释放认领。

---

## 核心维护组 vs 社区共建分工

为了防止同时铺开过多半成品坑、同时把广阔的生态空间充分交由社区共建，明确以下分工边界：

- **核心维护组（Core Team）聚焦 3 件事**：
  1. **100% 收官 Phase 2 基础压榨**：先把现有 `181+` 社区仓与 7 个原缺失包的 29 目标跨端兼容性与性能压榨到极致；
  2. **制定并守护工程规范**：维护 LV 五层无环依赖规则（`check_lv.py`）、可复用单库边界与下文 6 条硬验收标准；
  3. **打穿关键共享底座单库 + 2–3 个 S 档标杆旗舰**（如 `erasure`、`storage-kit`、`gui-kit`、`loom-ui`、`media-player` 及 `lin-edge` / `lindb` / `lin-redis` / `lin-bastion` 中的标杆项目），为社区立下可直接参照的「Lin 顶配工程样板」。
- **全面开放社区认领与自由脑补**：
  - 其余全部 `T1–T8` 单库与 `V1–V8` 行业种子场景**即日起全部开放社区认领**；
  - 欢迎任何开发者跳出种子池，**自由脑补并提案任何你想用 Lin 打造的新库或新产品**！

---

## 纵横双维交叉互补能力网全景图（`T1–T8 × V1–V8`）

```mermaid
flowchart LR
    subgraph T["纵轴 · 8 大技术能力域 (T1-T8 严格 L1->L4 可复用单库)"]
        T1["T1 算法/基础: erasure · text-rope · net-pkt"]
        T2["T2 存储/湖仓: storage-kit · arrow · lindb · lin-redis · lin-search · lin-mq · lin-s3 · lin-olap · lin-compute · table-catalog · lin-tsdb"]
        T3["T3 网络/云原生: lin-link · oci · mdns · pcap · lin-kms · lin-edge(lin-fn) · lin-ctr · lin-cloud · lin-tunnel · lin-router"]
        T4["T4 图形/媒体/UI: gui-kit · loom-ui · media-player · svg · dsp · crdt · rtsp · webrtc-lite · hwcodec · openxr"]
        T5["T5 办公/终端/输入: vt100 · ime-core · docx · pptx · p2p-sync · workflow"]
        T6["T6 AI/具身仿真: tensor · pointcloud · agent-harness · robotics · sim-env"]
        T7["T7 金融/地理: geo · orderbook · ledger"]
        T8["T8 工业/能源/车控/OS/外设: lin-rtos · fs-bare · net-bare · smartcard · opcua/s7-plc · iec-power · nmea · auto-diag · pcsc/serial/hid/ble/wifi · lin-os"]
    end

    subgraph V["横轴 · 8 大行业场景矩阵 (V1-V8 跨行业交叉复用 + 自由脑补)"]
        V1["V1 云原生 / Serverless / 零 JVM 湖仓大数据与金融底座"]
        V2["V2 零信任堡垒机 / 全端远控(UU级) / 软路由交换 / 内网穿透与防御审计"]
        V3["V3 抖音快手级直播 / 酷狗级三端播放器 / 实时会议 / 轻量剪辑与语音"]
        V4["V4 开源飞书协同 / Office / 极速编辑器 / 输入法 / 创作引擎双璧与浏览器"]
        V5["V5 离线在线地图导航 & 电商/外卖/滴滴统一 LBS 交易派单"]
        V6["V6 AI Agent Harness / 混合 RAG 知识库 / 具身控制与世界模型仿真"]
        V7["V7 工业 SCADA/PLC · 光储充 EMS · 海洋 AIS 海图 · 本地智能家居"]
        V8["V8 车控诊断与仿真座舱(非ASIL-D) · 合规读卡台 · RTOS/微内核 OS · 社区自由提案"]
    end

    T1 --> V1 & V2 & V4
    T2 --> V1 & V3 & V5 & V6 & V7
    T3 --> V1 & V2 & V3 & V7
    T4 --> V2 & V3 & V4 & V6 & V8
    T5 --> V2 & V4 & V5 & V7
    T6 --> V6 & V8
    T7 --> V1 & V5 & V7
    T8 --> V2 & V7 & V8
```

---

## Phase 3-A · 首批开放认领底座单库（仅限 12 个最高复用核心）

为保证评审质量、避免 PR 爆炸，首批结构化认领**仅开放以下 12 个最高杠杆底座单库**（首页 `README.zh-CN.md` 保持极简高优缺口表，不堆砌占位）：

| # | 单库名 | LV 层级 | 所属域 | 核心可复用能力 | 主要下游复用场景 |
| :-: | :--- | :---: | :---: | :--- | :--- |
| **1** | `erasure` | **L1** | `T1` | `@NoGC` SIMD `GF(2^8)` Reed-Solomon 纠删码 + XOR FEC（仅公开数据流） | `lin-s3`、`lin-link`、`iot-media-hub`、`lin-bastion` |
| **2** | `text-rope` | **L1** | `T1` | Piece Table / Rope O(log N) 大文档文本缓冲核 | `lin-pad`、`lin-workspace`、`lin-office`、`gui-kit`(`CodeEditor`) |
| **3** | `storage-kit` | **L2** | `T2` | 4KB/8KB Page Cache、CRC32C WAL、崩溃恢复、Segment/Compaction、零 GC 扁平 Arena + Web IndexedDB 适配 | `lindb`、`lin-mq`、`lin-search`、`lin-s3`、`lin-olap`、`lin-tsdb` |
| **4** | `gui-kit` | **L2** | `T4` | 基于 `gui`/`draw2d`/`font`/`text` 的原生桌面全套 UI 控件与主题 | `lin-bastion`(PC)、`lin-pixel-studio`、`lin-studio-engine`、`lin-card-studio`、`lin-emu`、`lin-pad`、`lin-browser-core` |
| **5** | `loom-ui` | **L2** | `T4` | 基于 `loom`/`web` 的纯 Lin Web 响应式 UI 组件库与 RBAC 布局 | `lin-bastion`(Web)、`lin-cloud`、`iot-media-hub`、`local-ai-desk`、`lin-workspace`、`lin-smart-home` |
| **6** | `media-player` | **L2** | `T4` | 纯 Lin `@NoGC` PTS 主时钟同步音视频播放器核（桌面/Web/手机三端） | `iot-media-hub`、三端音乐视频播放器、轻量剪辑、`lin-workspace` |
| **7** | `vt100` | **L2** | `T5` | VT100 / xterm-256color 终端仿真状态机与网格缓冲核 | `lin-bastion` WebSSH/PC 终端、本地终端与 TUI 工具 |
| **8** | `geo` | **L2** | `T7` | 坐标投影、GeoHash/H3、R-Tree、MVT 矢量瓦片与路网算路 | `lin-maps-nav`、`lin-commerce-lbs`、海洋 AIS 电子海图 |
| **9** | `lin-link` | **L3** | `T3` | 纯 Lin ICE-lite/STUN/TURN 打洞 + `rudp`+`smux`+`lz4`+`erasure` FEC + AEAD | `lin-bastion`(模式 B 远控)、`iot-media-hub`、`p2p-sync`、`lin-tunnel` |
| **10** | `rtsp` | **L3** | `T4` | RTSP/RTMP/RTP/RTCP/SDP/ONVIF/GB/T 28181 推拉流与国标信令 | `iot-media-hub`、`lin-smart-home`、边缘 NVR |
| **11** | `smartcard` | **L3** | `T8` | 合规全标准 ISO 7816/14443/15693/FeliCa/NDEF/EMV/PBOC/PIV/FIDO2 协议核（严禁破解克隆） | `lin-card-studio`、`lin-bastion` PIV/FIDO2、`lin-kms` 硬件根 |
| **12** | `serial` | **L4** | `T8` | 基于 `dynload >=0.1.5` 的跨平台 UART/RS-232/RS-485 串口驱动 + 确定性 `MockSerialPort` | 工业 SCADA/Modbus RTU、光储充 EMS、海洋 NMEA、`lin-smart-home` |

---

## 纵轴（`T1–T8`）：长期可复用 LV 单库全景参考池

除上述 Phase 3-A 首批 12 个单库外，其余 `T1–T8` 单库作为**长期架构参考池**（新包须先上架 `linlang-dev/packages` 索引后再提 1 行收录 PR 进入首页 `README.zh-CN.md`）。全部单库须遵守五层无环架构（`L0 → L1 → L2 → L3 → L4`，可通过 `python3 scripts/check_lv.py` 验证）。`L4` 硬件 FFI 适配库统一基于 `lin-community/dynload >=0.1.5` 并内置确定性无头 `Mock*` 驱动，确保无物理硬件的 CI 100% 绿灯。

| 技术能力域 | L1 纯底层（0/极简依赖） | L2 核心引擎与双端 UI 组件库 | L3 领域协议与「可嵌入库+单二进制」核心 | L4 `dynload` 硬件 FFI（含无头 Mock） |
| :--- | :--- | :--- | :--- | :--- |
| **`T1` 算法 / 密码 / 基础结构** | `erasure`（`@NoGC` SIMD `GF(2^8)` RS 纠删码 + XOR FEC）、`text-rope`（Piece Table/Rope 大文本编辑核）、`net-pkt`（`@NoGC` L2–L4 网络报文编解码） | — | — | — |
| **`T2` 存储 / 数据库 / 大数据湖仓** | — | `storage-kit`（4KB/8KB Page Cache、CRC32C WAL、崩溃恢复、零 GC 扁平 Arena + Web IndexedDB 适配）、`arrow`（列式内存格式与 IPC） | `lindb`（SQLite 级单文件存储 + PG Wire v3）、`lin-redis`（RESP2/3）、`lin-search`（BM25/CJK + `vec-index` HNSW 混合检索）、`lin-mq`（CommitLog + 延迟/DLQ + `raft` + MQTT 桥）、`lin-s3`（S3 + RS 纠删码，替代旧 HDFS）、`lin-olap`（ClickHouse/Doris 级 MPP + MySQL 协议）、`lin-compute`（Spark/Flink 级批流一体 DAG）、`table-catalog`（Iceberg-lite 开放表目录）、`lin-tsdb`（InfluxDB/PromQL，基于 `tsdb-ring`） | — |
| **`T3` 网络 / 边缘 / 安全 / 云原生** | — | — | `lin-link`（ICE-lite/STUN/TURN 打洞 + `rudp`+`smux`+`lz4`+`erasure`+AEAD）、`oci`（跨平台 OCI Registry/Layer/Layout）、`mdns`（mDNS/DNS-SD 局域网发现）、`pcap`（PCAP/PCAPNG 抓包读写）、`lin-kms`（Shamir `t-of-n` + 信封加密 + 动态 PKI/SSH CA）、`lin-edge`（Nginx+Caddy+CDN + 内置 `lin-fn` WASM/5ms Serverless）、`lin-ctr`（Linux 零 libc 容器运行时）、`lin-cloud`（声明式云原生控制面）、`lin-tunnel`（frp/Mesh VPN 内网穿透）、`lin-router`（软路由/交换机/状态防火墙） | — |
| **`T4` 图形 / 音视频 / 流媒体 / 双端 UI** | — | `gui-kit`（基于 `gui`/`draw2d` 的原生桌面全套 UI 控件与主题）、`loom-ui`（基于 `loom`/`web` 的纯 Lin Web 响应式 UI 组件库）、`media-player`（桌面/Web/手机三端 PTS 同步播放器核）、`svg`、`dsp`（`@NoGC` FFT/滤波/VAD/AEC）、`crdt`（多人实时协作 RGA/LWW） | `rtsp`（RTSP/RTMP/RTP/RTCP/SDP/ONVIF/GB/T 28181）、`webrtc-lite`（`<200ms` 会议 SFU：ICE-lite + DTLS-SRTP + NACK/PLI/TWCC） | `hwcodec`（VideoToolbox/VAAPI/NVENC/FFmpeg 可选硬编解回退）、`openxr`（VR/XR 立体渲染与追踪） |
| **`T5` 文档 / 办公 / 终端 / 输入法** | — | `vt100`（VT100/xterm-256color 终端仿真核）、`ime-core`（Rime 级纯 Lin 跨端输入法引擎） | `docx`、`pptx`、`p2p-sync`（Syncthing/AirDrop 级文件同步）、`workflow`（DAG 审批流 / 状态机 / 分布式 Saga） | — |
| **`T6` AI / Agent Harness / 具身仿真** | — | `tensor`（纯 Lin N-D Tensor + INT4/INT8 量化算子）、`pointcloud`（LiDAR 点云 PCD/LAS/KD-Tree/ICP） | `agent-harness`（轨迹评测 + 工具预算护栏 + WASM/容器安全沙箱）、`robotics`（`@NoGC` URDF/FK/IK/PID/MPC/卡尔曼滤波）、`sim-env`（确定性世界模型仿真 Gym） | — |
| **`T7` 金融账本 / 地理空间 / 撮合** | — | `geo`（坐标投影/GeoHash/H3/R-Tree/MVT 矢量瓦片/路网路由）、`orderbook`（`@NoGC` 纳秒级限价单簿与撮合引擎） | `ledger`（基于 `decimal` 的复式记账总账与防篡改哈希链审计） | — |
| **`T8` 嵌入式 / OS / 工业能源海洋车控 / 外设** | — | `lin-rtos`（`--bare` 抢占式 RTOS）、`fs-bare`（`--bare` 掉电安全微文件系统） | `net-bare`（`--bare` TCP/IP 栈）、`smartcard`（合规全标准 ISO 7816/14443/15693/FeliCa/NDEF/EMV/PBOC/PIV/FIDO2）、`opcua`、`s7-plc`、`iec-power`（IEC-104/SunSpec/DLT645/OCPP）、`nmea`（NMEA 0183/2000 + AIS）、`auto-diag`（DBC/ISO-TP/UDS/SOME-IP）、`lin-os`（`--bare` QEMU 教学微内核 OS） | `pcsc`（macOS `PCSC.framework` / Linux `libpcsclite` / Win `winscard`）、`serial`（UART/RS-485）、`hid-usb`、`ble`、`wifi-ctrl` |

---

## 横轴（`V1–V8`）：长期全景参考池 / 成品 Showcase 展厅

> **展厅规则（只收已跑通成品，不设缺失催交占位表）**：以下 8 大行业场景矩阵作为**长期全景参考池与成品 Showcase 展厅**，**不在首页 `README.zh-CN.md` 设立缺失占位表**。无论源自下方种子池还是源自**社区自由脑补的全新行业创意**，只要基于可复用 `T1–T8` 单库跑通并满足 6 条硬验收标准，均欢迎以成品形式入驻 Showcase Projects！

以下场景全部通过组装上述 `T1–T8` 单库实现，覆盖 **6 端全景（云端服务端 Native · 边缘/CDN/Serverless · Web `loom-ui`/WASM · 原生桌面 `gui-kit` · 手机三端 Android/iOS/OHOS · 嵌入式裸机 MCU）**：

| 行业场景域 | 种子旗舰场景（开放认领 · *核心组仅领衔 2–3 个 S 档标杆样板*） | 核心复用的 `T1–T8` 单库 | 建议对拍的真实外部工具 / 标准向量 |
| :--- | :--- | :--- | :--- |
| **`V1` 云原生 · Serverless · 零 JVM 湖仓与金融** | **S 档**：`lin-edge`(+`lin-fn`)、`lindb`、`lin-redis` · **A 档**：`lin-kms`、`lin-s3`、`lin-search`、`lin-mq`、`lin-ctr`+`lin-cloud` · **湖仓与金融**：`lin-olap`、`lin-compute`、`table-catalog`、`lin-tsdb`、`orderbook`+`ledger` 撮合清结算 | `erasure`、`storage-kit`、`arrow`、`raft`、`oci`、`loom-ui`、`orderbook`、`ledger` | `wrk`/`h2load`、`psql`/`pgbench`、`redis-cli`/`redis-benchmark`、`aws-cli`/`mc`/`rclone`、`openssl`/`ssh-keygen`、`docker load`、3 节点故障转移、MySQL 客户端直连 `lin-olap` |
| **`V2` 零信任运维 · 全端远控 · 软路由与审计** | **S 档**：`lin-bastion`（模式 A 企业 WebSSH/RBAC 堡垒机 + 模式 B UU 远程/RustDesk 级 PC/手机/Web 控 PC）· `lin-router`（软路由/交换机/防火墙）· `lin-tunnel`（frp/Mesh VPN）· 防御抓包审计台 | `ssh`、`vt100`、`lin-link`、`lin-kms`、`video`、`net-pkt`、`pcap`、`smartcard`、`gui-kit`、`loom-ui`、移动端三桥接 | 真 `openssh`(`sshd`)、`known_hosts` Fail-Closed、Native vs `wasm32-none` 字节一致、15% 丢包 FEC 串流、Android 16KB `.so`/iOS `.a`/OHOS `.so`、Wireshark `.pcap` 互读 |
| **`V3` 直播 · 三端播放器 · 实时会议与剪辑** | **S 档**：`iot-media-hub`（抖音/快手级 RTMP/RTSP/GB28181 推拉流、GOP 首帧秒开、经 `lin-edge` CDN 分发 HTTP-FLV/LL-HLS + `lin-s3` 录像、`ws`/`lin-redis`/`lin-mq` 弹幕削峰，以及酷狗级三端音乐/视频播放器）· `<200ms` 实时会议 · 轻量剪辑与语音 VAD | `rtsp`、`lin-link`、`media-player`、`webrtc-lite`、`dsp`、`video`、`audio-mixer`、`gui-kit`、`loom-ui`、可选 `hwcodec` | `ffmpeg`/`ffprobe` 直播推拉流校验、音画 PTS 同步 `<=40ms`、15% 丢包 FEC 恢复、`mosquitto_pub/sub` 联动 |
| **`V4` 现代办公协同与数字创作引擎** | `lin-workspace`（开源飞书级 IM + `crdt` 协作文档 + `workflow` 审批 + 会议）、`lin-office`（`docx`/`xlsx`/`pptx`/`pdf`）、`lin-pad`（Notepad++/MD 编辑器）、`ime-core` 输入法、**B 档创作**：`lin-pixel-studio`（Mini-PS）、`lin-studio-engine`（Mini-Unity + `openxr` + `--hot-update`）、`lin-emu`（GBA/NES）+ `lin-mobile-sim`、`lin-browser-core`（静态文档/文章级 NetSurf 定位浏览器） | `text-rope`、`crdt`、`docx`、`pptx`、`ime-core`、`p2p-sync`、`workflow`、`gui-kit`、`loom-ui`、`openxr`、`std.hot` | LibreOffice/OOXML、ImageMagick/`psd-tools`、Blender `.glb` + 50 次 `.lbc` 热更熔断、`nestest.nes` + `jsmolka gba-tests` 开源 ROM、Acid1 + WPT Flexbox 子集 |
| **`V5` 地图导航与商业 LBS 交易派单** | `lin-maps-nav`（离线+在线矢量地图导航）· `lin-commerce-lbs`（电商商城 / 外卖配送 / 网约车滴滴统一高并发交易与 LBS 实时派单引擎） | `geo`、`ledger`、`lindb`、`lin-redis`、`lin-mq`、`lin-search`、`workflow`、`lin-edge`、`svg`、`gui-kit`、`loom-ui` | `wrk` 秒杀与地理围栏派单压测、`--race` 零超卖、复式账本借贷恒等校验、OSM/MVT 瓦片渲染 |
| **`V6` AI Agent Harness · 知识库与具身仿真** | `showcase/local-ai-desk` 原地升维（接入 `lin-search` + `lindb` + `loom-ui` + `agent-harness`）、Agent 轨迹评测与安全沙箱、具身控制与世界模型仿真 | `tensor`、`pointcloud`、`agent-harness`、`robotics`、`sim-env`、`lin-search`、`lindb`、`lin-ctr`、`render3d`、`physics3d` | 混合 RAG + MCP + 审计闭环、确定性轨迹复现、`@NoGC` 控制环抖动基准、标准 PCD/URDF 校验 |
| **`V7` 工业 · 能源 · 海洋与本地智能家居** | 工业 SCADA/PLC 网关、光伏光储充 EMS 能源管理、海洋 AIS 电子海图与浮标监测、本地优先零云依赖 `lin-smart-home` | `opcua`、`s7-plc`、`modbus`、`iec-power`、`nmea`、`geo`、`lin-tsdb`、`mdns`、`mqtt`、`coap`、`ble`、`serial`、`workflow`、`loom-ui` | 开源 Modbus/OPC UA/IEC-104/OCPP/AIS 协议报文与模拟器双向对拍、`mosquitto` 联动、无头 `Mock*` CI |
| **`V8` 车控仿真 · 读卡 · RTOS/OS 与自由提案** | 车控诊断与智驾 3D 仿真座舱、`lin-card-studio`（合规智能卡/NFC/RFID 工作台）、`lin-rtos`+`fs-bare`+`net-bare`、QEMU `lin-os` 教学微内核，**以及社区自由脑补垂直域**（医疗 DICOM/FHIR、联邦社交 ActivityPub/ATProto、科研工具等） | `auto-diag`、`can`、`pointcloud`、`smartcard`、`pcsc`、`lin-rtos`、`fs-bare`、`net-bare`、`lin-os`、`gui-kit` | 官方 ISO 7816/NDEF/EMV/PBOC/PIV/CTAP2 与 UDS/ISO-TP 向量、QEMU `riscv64`/`aarch64` 实跑引导、严格合规审查 |

---

## 不可逾越的安全与合规红线（零容忍）

1. **零作弊与内存/密码安全红线**：凡使用 `unsafe`/`fixed`/指针/SIMD 的热路径必须采用无溢出减法边界（`end - pos >= N`）；全部解析器/解压器必须保留防炸弹上限、嵌套深度上限与路径穿越阻断；密码学与 `lin-kms` 严禁秘密索引查表，必须常数时间实现、全路径 `Zeroize()` 且根密钥永不明文落盘；`lin-bastion` 强制 `known_hosts` Fail-Closed。
2. **智能卡 / NFC / RFID 绝对合规红线（`smartcard` / `pcsc` / `lin-card-studio`）**：仅支持合法授权的公开标准协议读写、标准认证与硬件安全密钥（ISO 7816、NDEF、EMV 公开目录、PBOC/JT/T 978、PIV/OpenPGP/FIDO2 CTAP2）交互；**绝对禁止任何非授权破解、密钥爆破、离线嗅探攻击或绕过防拷贝克隆功能**（如 MIFARE Classic Crypto-1 Darkside/Nested 攻击等）。
3. **汽车电子 ISO 26262 诚实安全红线（`auto-diag` 与智驾 3D 仿真座舱）**：明确限定为**科研原型、离线/在环仿真、实车诊断与非安全关键信息娱乐座舱**，**绝不宣称替代 ISO 26262 ASIL-D 车规功能安全认证量产线控系统**。
4. **版权与诚实定界**：`lin-emu` 严禁包含任何商业版权 ROM/BIOS（仅允许开源公域测试 ROM）；`lin-browser-core` 严禁套壳 WebView 冒充纯 Lin 渲染核；遇到编译器/标准库缺陷请向 `linlang-dev/lin` 提交 10–30 行最小复现 Issue。

---

## 6 条硬验收标准与 14 天认领释放规则

### 如何认领或自由脑补新提案

1. 点击 [**认领蓝图 / 自由脑补提案 Issue**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)，选择「认领现有蓝图项」或「社区自由脑补新库/新场景提案」。
2. 开始开发后在 Issue 下贴出你的仓库链接。**14 天自动释放规则**：认领后若连续 **14 天**无可见代码提交或进展更新，维护组可重新开放该项给其他贡献者。
3. 独立库完成后请先发布至 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/)（推送无 `v` 前缀 SemVer Tag，如 `0.1.0`），再向 `awesome-lin` 提交收录 PR。

### 6 条机审 + 人审硬验收标准

1. **工具链三件套与跨目标 0 告警**：通过 `lin fmt --check .`、`lin check --deny-warnings --include-tests`、`lin test --no-cache --race`，以及适用跨目标（`x86_64-linux`、`wasm32-wasi`/`wasm32-none`、`js-none` 或 `--bare`）全部 `0` 告警。
2. **LV 分层与纯 Lin / FFI 边界合规**：通过 `check_lv.py --strict`（零循环、零向上依赖）；纯 Lin 包在 `lin.toml` 中不手写 `pure` 且非测试 `src/` 零 `std.ffi`/`@Extern`/`@Link`；`L4` 硬件 FFI 库统一走 `dynload >=0.1.5` 并自带确定性无头 `Mock*` 驱动。
3. **安全、反作弊与合规红线**：通过 `unsafe`/`fixed`/密码热路径审查、`--opt none` vs `--opt size` vs `--opt speed` 差分测试、对抗边界单测（`0/1/7/8/15/16/17B`、截断、防炸弹）及上述全部安全合规红线。
4. **真实外部工具或标准向量对拍（零假壳）**：协议、存储、编解码与硬件类项目必须提供可复现的外部主流工具互操作对拍或官方公开测试向量验证。
5. **基准、双语文档与最小示例齐全**：提供核心热路径 `@Bench` 基准、诚实说明能力边界的中英文 `README` 与至少 1 个可运行示例。
6. **规范卫生与收录先后顺序**：UTF-8（无 BOM）+ LF、零本机绝对路径、库仓 `lin.toml` 零 `path =` 依赖、无 `v` 前缀 SemVer Tag，且**先上架 `linlang-dev/packages` 索引后再提 PR 写入 `README`「已有」表**。

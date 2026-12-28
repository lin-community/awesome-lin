<div align="center">

# Lin 社区纵横双维交叉互补能力网蓝图（Roadmap）

**纵轴 8 大技术能力域（`T1–T8`，严格 `L1 → L4` 可复用单库）× 横轴 8 大行业场景矩阵（`V1–V8`，跨行业交叉互补组装）**

[**返回 Awesome Lin 清单**](README.zh-CN.md) · [**自由认领任意项 / 脑补新提案**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**官方包索引**](https://linlang-dev.github.io/packages/) · [**贡献指南**](CONTRIBUTING.md)

[English](ROADMAP.md) | 简体中文

</div>

---

> **开放并行治理原则——用「客观质量门槛」而非「卡名额 / 卡时间」驱动社区起飞：**
> - **全量并发开放认领（不限时间、不限并发人数）**：清单内**任意 `T1–T8` 单库、任意 `V1–V8` 行业方向、以及跳出清单的任意全新脑补创意**均即日起全面开放并发认领——哪怕数百名开发者同时一人认领一个方向并行起飞也绝不设名额锁或排期锁！核心组仅用 **`★ 推荐优先`** 标注高复用底座单库作方向引导，绝不卡死社区。
> - **单库沉淀优先，绝不把通用核埋死在单个案例里**：所有通用算法、协议、存储核与双端 UI 组件库必须沉淀为严格遵守 `L1 → L4` 无环分层（`scripts/check_lv.py`）的独立单库，供多个行业反复交叉复用。
> - **三道客观质量闸门（防低质 PR 爆炸，绝不误伤高质量贡献者）**：
>   1. **先上架索引再提 1 行收录 PR**：独立库必须先发布并确认上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 索引，才允许向 `awesome-lin` 提交 1 行收录 PR（保持首页 `README.zh-CN.md` 极度克制，天然挡掉空壳与假仓）；
>   2. **先开 Issue 认领 + 强制勾选 5 项硬自检（严禁盲提占位 PR）**：开工前通过 [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 开 Issue 认领并确认 5 项硬自检（三件套+`--race` `0w`、`@Bench`、真实外部对拍或无头 `Mock*`、LV DAG `check_lv.py`、安全合规红线）；
>   3. **14 天无可见可编译进展自动释放认领**：连续 **14 天**无可见可编译提交即自动释放，防止占坑停滞。

---

## 核心维护组 vs 社区共建分工

- **核心维护组（Core Team）聚焦 3 件事**：
  1. **100% 收官 Phase 2 基础压榨**：先把现有 `181+` 社区仓与 7 个原缺失包的 29 目标跨端兼容性与性能压榨到极致；
  2. **守护 LV 分层与客观质量闸门**：维护 `scripts/check_lv.py`、可复用接口边界与下文 6 条硬验收标准；
  3. **打穿高杠杆共享底座单库 + 2–3 个 S 档标杆旗舰**（如 `erasure`、`storage-kit`、`gui-kit`、`loom-ui`、`media-player` 及 `lin-edge` / `lindb` / `lin-redis` / `lin-bastion` 中的标杆项目），为社区立下可直接参照的「Lin 顶配工程样板」。
- **全面并发开放社区认领与自由脑补**：
  - `T1–T8` 与 `V1–V8` 中**全部条目即日起均可并发自由认领**（不限时间、不限人数）；
  - **成品 Showcase 展厅规则**：行业应用类只以可运行成品形式收录进 `README.zh-CN.md` 实战案例（首页不堆砌缺失占位表），同时**永远欢迎社区自由脑补任何全新纯 Lin 单库或行业产品**！

---

## 纵横双维交叉互补能力网全景图（`T1–T8 × V1–V8`）

```mermaid
flowchart LR
    subgraph T["纵轴 · 8 大技术能力域 (T1-T8 严格 L1->L4 可复用单库)"]
        T1["T1 算法/基础: erasure · text-rope · net-pkt"]
        T2["T2 存储/湖仓: storage-kit · arrow · lindb · lin-redis · lin-search · lin-mq · lin-s3 · lin-olap · lin-compute · table-catalog · lin-tsdb"]
        T3["T3 网络/云原生/MicroVM: lin-link · oci · mdns · pcap · lin-kms · lin-edge(lin-fn) · lin-ctr · lin-vmm(vmm-kvm/hvf) · lin-cloud · lin-tunnel · lin-router"]
        T4["T4 图形/媒体/UI/图表: gui-kit · loom-ui · diagram-kit · media-player · svg · dsp · crdt · rtsp · webrtc-lite · hwcodec · openxr"]
        T5["T5 办公/终端/邮箱/流程: vt100 · ime-core · docx · pptx · p2p-sync · workflow(通用+AI) · lin-mail"]
        T6["T6 AI/具身仿真: tensor · pointcloud · agent-harness · robotics · sim-env"]
        T7["T7 金融/地理: geo · orderbook · fix-proto · ledger"]
        T8["T8 工业/能源/车控/OS/外设: lin-rtos · fs-bare · net-bare · smartcard · opcua/s7-plc · iec-power · nmea · auto-diag · pcsc/serial/hid/ble/wifi · lin-os"]
    end

    subgraph V["横轴 · 8 大行业场景矩阵 (V1-V8 跨行业交叉复用 + 自由脑补)"]
        V1["V1 云原生三栖(容器+MicroVM+Serverless) / 零 JVM 湖仓与金融撮合清结算"]
        V2["V2 零信任堡垒机 / 全端远控(UU级) / 软路由交换 / 内网穿透与防御审计"]
        V3["V3 抖音快手级直播 / 酷狗级三端播放器 / 实时会议 / 轻量剪辑与语音"]
        V4["V4 飞书协同 / 图表白板 / 云盘 / 自托管邮箱 / Office / 创作双璧与浏览器"]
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

## 纵轴（`T1–T8`）：5 要素可复用 LV 单库总表（全量并发开放认领）

> 标 **`★ 推荐优先`** 者为核心组重点引导的最高杠杆底座单库（但全部条目均可并发自由认领，**不限人数、不限时间**）。全部 `L4` 硬件 FFI 适配库统一基于 `lin-community/dynload >=0.1.5` 并自带确定性无头 `Mock*` 驱动。

| 能力域 | 缺什么（单库与 LV 层级） | 什么可以复用（既有 `L0–L4` 与同层） | 对标竞品是谁 | 量化性能与质量目标 · 1 分钟对拍 · 诚实边界 | 跨端目标与安全合规红线 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`T1` 算法与基础结构** | **L1**：`erasure` ★、`text-rope` ★、`net-pkt` | L0 `core.{simd,mem,bits}`（0 外部依赖） | `reed-solomon-simd` / `ropey` / `etherparse` | 热路径 `@NoGC` `0 allocs`；`erasure` SIMD `GF(2^8)` `>=1 GB/s`；`text-rope` 100MB 文本编辑 `<100 us`；`net-pkt` 零拷贝 L2–L4 解析；1 分钟 RFC/黄金向量校验 | Native 4 架构 · `wasm32` · `js` · `--bare`；无溢出减法边界（`end - pos >= N`）；`erasure` GF 表仅用于公开码流绝不触碰密钥 |
| **`T2` 存储 / 数据库 / 湖仓** | **L2**：`storage-kit` ★（含 Web IndexedDB）、`arrow`<br/>**L3**：`lindb` ★、`lin-redis` ★、`lin-search`、`lin-mq`、`lin-s3`、`lin-olap`、`lin-compute`、`table-catalog`、`lin-tsdb` | L1 `erasure`/`bytes`/`lz4`/`zstd-pure`/`decimal`；L2 `storage-kit`/`arrow`/`dataframe`/`vec-index`/`raft`/`kv`/`tls`/`smart-socket`；L3 `tsdb-ring`/`aws`/`smart-mqtt` | **SQLite/PostgreSQL**（`lindb`）· **Redis**（`lin-redis`）· **Elasticsearch/Qdrant**（`lin-search`）· **Kafka/NATS JetStream**（`lin-mq`）· **MinIO/RustFS**（`lin-s3`，替代旧 HDFS）· **ClickHouse/Doris**（`lin-olap`）· **Spark/DataFusion**（`lin-compute`）· **InfluxDB/VictoriaMetrics**（`lin-tsdb`） | `2–8 MB` 零 libc 单二进制、冷启 `<10 ms`、零 GC 扁平 Arena 控 RSS；`lindb` 真 `psql` + 截断 WAL 掉电恢复；`lin-redis` `redis-benchmark -P 16 -c 50`；`lin-s3` 200MB+ 恒定 RSS 流式上传 + `aws-cli`/`mc`/`rclone`；`lin-olap` MySQL 协议 + Arrow 向量化扫描；诚实边界：v0.1 不做 PB 级分布式大 Shuffle | Linux/macOS/Win Native · `storage-kit`/`lindb` 核编 `wasm32` 与移动端 `.so`/`.a` · 页编解码 `@NoGC`；严格 CRC32C、防 OOM 上限、常数时间认证与 `Zeroize()` |
| **`T3` 网络 / 边缘 / 安全 / 云原生** | **L3**：`lin-link` ★、`lin-edge` ★（含 `lin-fn`）、`lin-kms`、`oci`、`lin-ctr`、`lin-vmm`（VirtIO MicroVM 核 + `HypervisorBackend` DIP）、`lin-cloud`、`lin-tunnel`、`lin-router`、`mdns`、`pcap`<br/>**L4**：`vmm-kvm`、`vmm-hvf` | L1 `net-pkt`/`erasure`/`router`/`gzip`/`brotli`/`zstd-pure`/`tar`/`gm`/`pqc`/`argon2`/`ip-trie`；L2 `tls`/`tlcp`/`grpc`/`ws`/`rudp`/`smux`/`raft`/`loom-ui`；L3 `acme`/`config`/`resilience`/`prometheus`/`otel`；L4 `dynload >=0.1.5` | **Nginx/Caddy**（`lin-edge`）· **Cloudflare Workers**（`lin-fn`）· **HashiCorp Vault**（`lin-kms`）· **Docker/k3s**（`lin-ctr`/`lin-cloud`）· **Firecracker/Cloud-Hypervisor/Proxmox VE**（`lin-vmm`+`lin-cloud`）· **Tailscale/frp**（`lin-tunnel`）· **OpenWrt/FRR**（`lin-router`）· **tcpdump/Wireshark-lite**（`pcap`） | `lin-edge` `2–8 MB`、`wrk`/`h2load` 同机对标 Nginx/Caddy + Singleflight 回源合并；`lin-fn` **`5.1 ms` 原生冷启 / `1.56 MiB` RSS / `wasm32-wasi` / 亚毫秒 `.lbc`**；`lin-vmm` ~50ms 启 Linux MicroVM + 无头 `MockVmmBackend`；`lin-link` 15% 丢包 FEC 恢复；`lin-ctr` `docker load` + Linux NS/`cgroups v2`；`lin-kms` `openssl`/`ssh-keygen` + Shamir `t-of-n` | Linux 4 架构零 libc · macOS HVF（`vmm-hvf`）· `wasm32-wasi`（`lin-fn`）· 移动端 SDK（`lin-link`）；KMS 根密钥零明文落盘+常数时间；`lin-ctr` 防 Zip-Slip 与降权；`pcap` 纯防御审计 |
| **`T4` 图形 / 音视频 / 双端 UI / 图表** | **L2**：`gui-kit` ★（`UiSurface` DIP）、`loom-ui` ★、`diagram-kit`（DAG/力导向布局+正交路由+连接桩+泳道/ERD/时序图+SVG/PNG/PDF+`crdt`）、`media-player` ★（`VideoCodec` DIP）、`svg`、`dsp`、`crdt`<br/>**L3**：`rtsp` ★、`webrtc-lite`<br/>**L4**：`hwcodec`、`openxr` | L1 `xml`/`bytes`；L2 `gui`/`draw2d`/`font`/`text`/`image`/`loom`/`web`/`media`/`video`/`audio`/`mp3`/`audio-mixer`；L3 `lin-link`；L4 `dynload >=0.1.5` | **egui/ImGui**（`gui-kit`）· **Solid/Vue 组件库**（`loom-ui`）· **Visio/Excalidraw/Draw.io**（`diagram-kit`）· **MPV/酷狗**（`media-player`）· **SRS**（`rtsp`）· **LiveKit/Pion**（`webrtc-lite`）· **Yjs/Automerge**（`crdt`） | `media-player` `@NoGC` PTS 音画同步 `<=40 ms`；`dsp` `@NoGC` 零分配 FFT/VAD；`diagram-kit` 桌面+WASM 双端 SVG/CRDT 导出；`rtsp` `ffmpeg`/`ffprobe` 推拉流验证；`webrtc-lite` `<200 ms` SFU；诚实边界：纯 Lin 软编覆盖 720p–1080p/WASM，4K 120FPS 预留 `hwcodec` | 原生桌面（`gui-kit`）· Web（`loom-ui`/`wasm32-none` SIMD128）· 手机三端（`media-player`）；零 L2→L4 倒挂（7 大 DIP Trait）；`hwcodec`/`openxr` 零报错平滑回退纯 Lin/Mock；防帧炸弹上限 |
| **`T5` 文档 / 办公 / 终端 / 邮箱 / 流程** | **L2**：`vt100` ★、`ime-core`<br/>**L3**：`docx`、`pptx`、`p2p-sync`、`workflow`（通用 & AI 一库两吃：Checkpoint/Saga/`Human-in-the-Loop`/流式节点）、`lin-mail`（SMTP MTA + IMAP4rev2/JMAP + SPF/DKIM/DMARC 服务端） | L1 `text-rope`/`zip`/`xml`/`diff`/`bytes`；L2 `storage-kit`/`diagram-kit`/`loom-ui`；L3 `mdns`/`lin-link`/`llm`/`lin-search`/`mcp`/`lin-fn`/`lin-s3`/`lindb` | **xterm.js/vte**（`vt100`）· **Rime 中州韵**（`ime-core`）· **LibreOffice/python-docx**（`docx`/`pptx`）· **Syncthing/AirDrop**（`p2p-sync`）· **Temporal/n8n + Dify/Coze/LangGraph/ComfyUI**（`workflow`）· **Stalwart/Poste**（`lin-mail`，严格区别于客户端 `smtp`/`imap`） | `vt100` 零分配网格差分；`ime-core` `<1 ms` Trie/N-gram 候选出词；`workflow` 持久化 Checkpoint 与 HITL 断点恢复；`lin-mail` 与 `lin-community/smtp`+`imap` 互测+DKIM/DMARC；`docx`/`pptx` 与 LibreOffice 互读 | Native · `wasm32-none`（`vt100`/`ime-core`）· 移动端；严禁 XML XXE、Zip-Slip 与解压炸弹；`lin-mail` 禁 Open Relay 与防 SMTP 走私 |
| **`T6` AI / Agent Harness / 具身** | **L2**：`tensor`、`pointcloud`<br/>**L3**：`agent-harness`（`SandboxRunner` DIP）、`robotics`、`sim-env` | L1 `linalg`/`vecmath`/`ecs`；L2 `physics3d`/`render3d`/`vec-index`/`diagram-kit`；L3 `agent`/`mcp`/`llm`/`workflow`/`lin-ctr`/`lin-vmm`；L4 `llama`/`onnxruntime` | **Candle/llama.cpp 轻核**（`tensor`）· **PCL/Open3D**（`pointcloud`）· **OpenHands/LangGraph/E2B Harness**（`agent-harness`）· **ROS2 rclcpp**（`robotics`）· **MuJoCo/Gymnasium 轻核**（`sim-env`） | `tensor` SIMD `F32x4`/`I32x4` INT4/INT8 量化矩阵；`agent-harness` E2B 级 `lin-vmm` MicroVM / `lin-ctr` / WASM 沙箱；`robotics` `@NoGC` `<100 us` FK/IK/卡尔曼控制环；`sim-env` 多协程确定性 Gym 步进；诚实边界：不做万卡 CUDA 训练 | Native · `wasm32` · 移动端端侧推理 · `@NoGC` 硬实时控制环；`agent-harness` `SandboxRunner` 硬件隔离与最小权限工具白名单 |
| **`T7` 金融账本 / 地理空间 / 撮合** | **L2**：`geo` ★、`orderbook`<br/>**L3**：`fix-proto`（`@NoGC` FIX 4.4/5.0 & SBE）、`ledger` | L1 `decimal`/`bytes`；L2 `raft`/`storage-kit`；L3 `workflow`/`lin-kms`/`lindb`/`lin-tsdb` | **Uber H3 / Turf / OSRM**（`geo`）· **LMAX / C++ 撮合**（`orderbook`）· **QuickFIX / SBE**（`fix-proto`）· **TigerBeetle 级复式清结算**（`ledger`） | `orderbook` & `fix-proto` **`@NoGC` 零分配亚微秒撮合与金融二进制编解码**；`geo` H3/R-Tree/MVT 矢量瓦片与 A*/CH 算路；`ledger`+`workflow`+`lin-kms`+`lindb` 精确 `decimal` 清结算/对账/幂等 + 哈希链 | Native · `wasm32`（`geo`）· 移动端 · `@NoGC`（`orderbook`/`fix-proto`）；防溢出、`--race` 零超卖；**诚实红线：仅做技术清结算账务核，不涉及持牌支付通道** |
| **`T8` 嵌入式 / 工业能源海洋车控 / 外设** | **L2**：`lin-rtos`、`fs-bare`<br/>**L3**：`net-bare`、`smartcard` ★（`CardTransport` DIP）、`opcua`、`s7-plc`、`iec-power`、`nmea`（`ByteStreamPort` DIP）、`auto-diag` *(+ `--bare` 教学微内核 `lin-os`，共享 `lin-vmm` VirtIO 核)*<br/>**L4**：`serial` ★、`pcsc`、`hid-usb`、`ble`、`wifi-ctrl` | L0 `core.*`；L1 `net-pkt`/`gm`/`asn1`/`bytes`；L3 `modbus`/`can`/`mcu-hal`/`tsdb-ring`/`lin-vmm`；L4 `dynload >=0.1.5` | **FreeRTOS/Embassy**（`lin-rtos`）· **LittleFS**（`fs-bare`）· **OpenSC/libnfc**（`smartcard`/`pcsc`）· **Ignition/Node-RED**（`opcua`/`s7-plc`）· **OpenCPN/Signal K**（`nmea`）· **python-can/udsoncan**（`auto-diag`）· **xv6/rCore**（`lin-os`） | `lin-rtos`/`fs-bare`/`net-bare` `--bare` `@NoGC` 零堆固件；`lin-os` 实跑 QEMU `riscv64`/`aarch64`；`smartcard`/`iec-power`/`nmea`/`auto-diag` 100% 官方向量逐字节对拍；L4 外设库向上实现 L3 DIP Trait 并自带无头 `Mock*` 全绿 CI | `--bare` Cortex-M/RV32/RV64 · ARM 工业边缘盒 · 桌面/移动；**🔒 智能卡严禁任何非授权破解/克隆（禁 Crypto-1 Darkside/Nested）；🔒 车控严守非 ISO 26262 ASIL-D 红线** |

---

## 横轴（`V1–V8`）：5 要素行业场景矩阵（全量并发开放 · 成品 Showcase 展厅）

> **展厅政策（首页不设缺失占位表）**：以下 8 大行业场景与社区自由脑补方向均**即日起全量并发开放**；端到端成品通过 6 条硬验收标准后以成品形式收录入 `README.zh-CN.md` 实战案例。

| 行业场景域 | 缺什么（代表场景 · 全量并发开放） | 什么可以复用（`T1–T8` 单库） | 对标竞品是谁 | 量化性能与质量目标 · 1 分钟对拍 · 诚实边界 | 跨端目标与合规红线 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`V1` 云原生 · Serverless · 湖仓 · 金融** | `lin-edge`(+`lin-fn`)、`lindb`、`lin-redis`、`lin-kms`、`lin-s3`、`lin-search`、`lin-mq`、**`lin-ctr`+`lin-vmm`+`lin-cloud`（PVE 级三栖虚拟化）**、`lin-olap`、`lin-compute`、`table-catalog`、`lin-tsdb`、证券撮合与支付清结算核（`orderbook`+`fix-proto`+`ledger`+`workflow`） | `erasure`、`storage-kit`、`arrow`、`raft`、`oci`、`lin-vmm`、`vmm-kvm`/`vmm-hvf`、`loom-ui`、`workflow`、`orderbook`、`fix-proto`、`ledger` | **Nginx/Caddy · Cloudflare Workers · SQLite/PG · Redis · ES/Qdrant · Kafka · MinIO · Vault · Firecracker/PVE · ClickHouse/Doris · Spark · InfluxDB · LMAX/QuickFIX** | `2–8 MB` 零 libc 单二进制、`5.1 ms` 原生 / ~50ms MicroVM 冷启、零 JVM 内存税；1 分钟对拍：`wrk`/`h2load`、`psql`/`pgbench`、`redis-benchmark`、`aws-cli`/`mc`、`openssl`/`ssh-keygen`、`docker load`、3 节点故障转移、FIX 向量 | 云端 4 架构 Linux · macOS HVF · 边缘/Serverless · Web `loom-ui`；KMS Shamir 零明文、mTLS、防 SSRF/HTTP 走私；**仅做技术清结算账务核（非持牌支付通道）** |
| **`V2` 零信任运维 · 全端远控 · 软路由** | `lin-bastion`（模式 A 企业堡垒机 + 模式 B UU 远程/RustDesk 级 PC/手机/Web 控 PC）、`lin-router`、`lin-tunnel`、防御抓包审计台 | `ssh`、`vt100`、`lin-link`、`lin-kms`、`video`、`net-pkt`、`pcap`、`smartcard`、`gui-kit`、`loom-ui`、移动端三桥接 | **JumpServer + RustDesk / UU 远程 · OpenWrt / FRR · Tailscale / frp · tcpdump / Wireshark-lite** | 一码覆盖 Web（`wasm32-none`）、PC（`gui-kit`）与 **手机三端（Android 16KB `.so` / iOS `.a` / OHOS `.so`）**；15% 丢包 FEC 串流；1 分钟对拍：真 `openssh`（`sshd`）、Wireshark `.pcap`；诚实边界：纯 Lin 软编覆办公桌面/WASM，4K120 预留 `hwcodec` | 服务端 · Web WASM · 桌面 · **手机三端**；**`known_hosts` 强制 Fail-Closed**、中继不可见端到端密文、WASM `Zeroize()`、纯防御审计 |
| **`V3` 直播 · 三端播放器 · 会议 · 剪辑** | `iot-media-hub`（抖音/快手级直播 + 弹幕削峰 + 酷狗级音乐/视频三端播放器 + 摄像头网关）、`<200ms` 会议 SFU、轻量剪辑与语音 VAD | `rtsp`、`lin-link`、`media-player`、`webrtc-lite`、`dsp`、`video`、`audio-mixer`、`gui-kit`、`loom-ui`、`lin-edge`、`lin-s3`、`lin-redis`、`lin-mq`、可选 `hwcodec` | **SRS + 抖音/快手直播链路 · MPV / 酷狗 · LiveKit / Pion** | GOP 首帧秒开 `<1 s`、PTS 音画同步 `<=40 ms`、`ws` `50 GB/s` + `lin-redis`/`lin-mq` 弹幕削峰；1 分钟对拍：`ffmpeg`/`ffprobe` RTMP/RTSP/HTTP-FLV/LL-HLS、15% 丢包 FEC、`mosquitto_pub/sub` | 服务端 · 边缘 CDN · Web WASM · 桌面 · **手机三端** · 边缘 MCU；防帧炸弹上限、Digest/Token 防重放、防 UDP 放大 |
| **`V4` 现代办公协同、云盘邮箱与数字创作引擎** | `lin-workspace`（开源飞书+白板）、**`lin-diagram`**、**`lin-drive`**（纯拼装自托管云盘，0 新底层核）、**`lin-mail`**（自托管 MTA/IMAP/JMAP）、`lin-office`、`lin-pad`、`ime-core`、`lin-pixel-studio`（Mini-PS）、`lin-studio-engine`（Mini-Unity+VR+`--hot-update`）、`lin-emu`（GBA/NES）+`lin-mobile-sim`、`lin-browser-core` | `text-rope`、`crdt`、`diagram-kit`、`docx`、`pptx`、`ime-core`、`p2p-sync`、`workflow`、`lin-mail`、`lin-s3`、`lindb`、`lin-search`、`media-player`、`gui-kit`、`loom-ui`、`openxr`、`std.hot` | **飞书 · Visio/Excalidraw/Draw.io · Nextcloud/百度网盘 · Stalwart/Poste · WPS/LibreOffice · Notepad++/Obsidian · Rime 中州韵 · Photopea · Unity/Godot · NetSurf/Ladybird · mGBA** | `lin-studio-engine` `<2 ms` `.lbc` 热更 + `Ed25519` 熔断回滚；`lin-pixel-studio` 64×64 Tile CoW + Native==WASM SIMD128；`lin-drive` `blake3` 秒传去重；`lin-mail` `smtp`/`imap` 客户端互测+DKIM/DMARC；`lin-emu` 60FPS `@NoGC`；1 分钟对拍：LibreOffice、ImageMagick/`psd-tools`、Blender `.glb`、`nestest`/`gba-tests`、Acid1+WPT Flexbox；诚实边界：静态文档级浏览器（不做 V8/Chrome），不做完整手机 OS VM | 桌面 · Web WASM SIMD128 · 移动桥接（`lin-mobile-sim` & `.lbc`）；**0 商业版权 ROM/BIOS**、禁套壳 WebView、禁 Open Relay、DOM/OOM 上限 |
| **`V5` 地图导航与商业 LBS 交易派单** | `lin-maps-nav`（离线/在线矢量地图导航）、`lin-commerce-lbs`（商城秒杀 / 外卖骑手 / 网约车滴滴统一高并发交易与 LBS 派单） | `geo`、`ledger`、`lindb`、`lin-redis`、`lin-mq`、`lin-search`、`workflow`、`lin-edge`、`svg`、`gui-kit`、`loom-ui` | **OSRM / MapLibre · Uber H3 · 美团 / 滴滴 / 淘宝核心派单与秒杀骨架** | `wrk` 秒杀与地理围栏派单压测；`--race` 零超卖；`decimal` 复式账本借贷恒等；OSM/MVT 矢量瓦片渲染 | 服务端 · Web WASM · 桌面 · 移动端 `geo` 核；严格幂等、防溢出账本、限流防刷 |
| **`V6` AI Agent Harness · 知识库 · 具身仿真** | `showcase/local-ai-desk` 升维（`lin-search`+`lindb`+`loom-ui`+`agent-harness`+**`workflow`+`diagram-kit` AI 可视化流程画布**）、Agent 评测与 **`lin-vmm` E2B 级 MicroVM 沙箱**、具身机器人控制与世界模型仿真 | `tensor`、`pointcloud`、`agent-harness`、`workflow`、`diagram-kit`、`robotics`、`sim-env`、`lin-search`、`lindb`、`lin-ctr`、`lin-vmm`、`render3d`、`physics3d` | **OpenHands / LangGraph / E2B · Dify / Coze / ComfyUI · AnythingLLM · Candle / llama.cpp 轻核 · ROS2 rclcpp · MuJoCo / Gymnasium 轻核** | BM25+HNSW 混合 RAG+MCP+持久化 Checkpoint/HITL 流程闭环；确定性轨迹回放；`@NoGC` `<100 us` 控制环；标准 PCD/URDF 校验；诚实边界：端侧量化推理与确定性仿真（不做万卡 CUDA 训练） | 服务端 · 桌面 · Web `loom-ui` · 边缘 `@NoGC`；MCP 写工具默认 Fail-Closed 人工确认、`SandboxRunner` WASM/`lin-ctr`/`lin-vmm` 硬件隔离 |
| **`V7` 工业 · 能源 · 海洋与本地智能家居** | 工业 SCADA/PLC 边缘盒、光伏光储充 EMS、海洋 AIS 电子海图与浮标遥测、本地优先零云依赖 `lin-smart-home` | `opcua`、`s7-plc`、`modbus`、`iec-power`、`nmea`、`geo`、`lin-tsdb`、`mdns`、`mqtt`、`coap`、`ble`、`serial`、`wifi-ctrl`、`workflow`、`loom-ui` | **Ignition / Node-RED 边缘盒 · EMQX + Influx · OpenCPN / Signal K · Home Assistant** | `2–8 MB` ARM 边缘盒单二进制、断网本地优先、卫星/电台弱网 FEC 回传；1 分钟对拍：开源 Modbus/OPC UA/IEC-104/OCPP/AIS 模拟器、`mosquitto`、无头 `Mock*` CI | ARM 边缘 Linux · Web `loom-ui` · **`--bare` MCU**；严格报文上限、无头 `Mock*` 硬件驱动 |
| **`V8` 车控仿真 · 读卡 · RTOS/OS 与自由脑补** | 车控诊断与智驾 3D 仿真座舱、`lin-card-studio`、`lin-rtos`+`fs-bare`+`net-bare`、QEMU `lin-os`，**以及社区自由脑补垂直域**（医疗 DICOM/FHIR、联邦社交 ActivityPub/ATProto、科研工具等） | `auto-diag`、`can`、`pointcloud`、`smartcard`、`pcsc`、`lin-rtos`、`fs-bare`、`net-bare`、`lin-os`、`gui-kit` | **Foxglove Studio / python-can + udsoncan · OpenSC / libnfc · FreeRTOS / Embassy · xv6 / rCore** | 官方 ISO 7816/NDEF/EMV/PBOC/PIV/CTAP2 与 UDS/ISO-TP 报文向量；零堆 `--bare` 固件；QEMU `riscv64`/`aarch64` 实跑引导 | 桌面 · **`--bare` MCU/QEMU**；**🔒 严禁智能卡破解/克隆（禁 Crypto-1 Darkside/Nested）；🔒 车控严格限定科研/仿真/诊断/座舱，绝不宣称替代 ISO 26262 ASIL-D 量产线控** |

---

## `Built with Lin` 自举自用标杆与 7 大跨层 DIP Trait 防倒挂铁律

- **`Built with Lin` 全栈自举自用样板**：随着 Phase 3 成品陆续打穿，社区将以纯 Lin（零 JVM、零 Electron）自举自身日常底座——`lin-edge`(+`lin-fn`) 承载文档与包索引边缘缓存，`lin-workspace`+`lin-diagram`+`lin-drive`+`lin-mail` 承载协同、架构图、云盘与邮件，`lin-bastion`+`lin-kms`+`lin-cloud`（`lin-ctr`+`lin-vmm`+`lin-fn`）承载无头 CI 与 E2B 级 AI 评测沙箱，`lindb`+`lin-search`+`lin-tsdb`+`loom-ui` 实时观测全链路 RSS 与 P99 延迟。
- **严禁 `L2/L3 → L4` 反向倒挂（7 大跨层 DIP Trait 契约）**：较低纯 Lin 层定义稳定 Trait 与无头 `Mock*`，`L4` 硬件/OS 驱动向上实现——`CardTransport`（`smartcard`←`pcsc`）、`VideoCodec`（`media-player`←`video`/`hwcodec`）、`PageIo`/`BlockStore`（`storage-kit`←Native/IndexedDB）、`ByteStreamPort`（`modbus`/`nmea`←`serial`/`ble`）、`SandboxRunner`（`agent-harness`←`lin-fn`/`lin-ctr`/`lin-vmm`）、`UiSurface`（`gui-kit`←`window`/WASM）、`HypervisorBackend`（`lin-vmm`←`vmm-kvm`/`vmm-hvf`）。

---

## 不可逾越的安全与合规红线（零容忍）

1. **零作弊与内存/密码安全红线**：凡使用 `unsafe`/`fixed`/指针/SIMD 的热路径必须采用无溢出减法边界（`end - pos >= N`）；全部解析器/解压器必须保留防炸弹上限、嵌套深度上限与路径穿越阻断；密码学与 `lin-kms` 严禁秘密索引查表，必须常数时间实现、全路径 `Zeroize()` 且根密钥永不明文落盘；`lin-bastion` 强制 `known_hosts` Fail-Closed。
2. **智能卡 / NFC / RFID 绝对合规红线（`smartcard` / `pcsc` / `lin-card-studio`）**：仅支持合法授权的公开标准协议读写、标准认证与硬件安全密钥（ISO 7816、NDEF、EMV 公开目录、PBOC/JT/T 978、PIV/OpenPGP/FIDO2 CTAP2）交互；**绝对禁止任何非授权破解、密钥爆破、离线嗅探攻击或绕过防拷贝克隆功能**（如 MIFARE Classic Crypto-1 Darkside/Nested 攻击等）。
3. **汽车电子 ISO 26262 与金融清结算诚实红线（`auto-diag` & `ledger`/`fix-proto`）**：车控协议与智驾 3D 仿真座舱明确限定为**科研原型、离线/在环仿真、实车诊断与非安全关键信息娱乐座舱**，**绝不宣称替代 ISO 26262 ASIL-D 车规功能安全认证量产线控系统**；金融撮合与清结算栈（`orderbook`/`fix-proto`/`ledger`）明确限定为**技术撮合与复式清结算账务核，不涉及任何持牌支付通道与真实资金清算接入**。
4. **版权与诚实定界**：`lin-emu` 严禁包含任何商业版权 ROM/BIOS（仅允许开源公域测试 ROM）；`lin-browser-core` 严禁套壳 WebView 冒充纯 Lin 渲染核；遇到编译器/标准库缺陷请向 `linlang-dev/lin` 提交 10–30 行最小复现 Issue。

---

## 6 条硬验收标准与自由认领流程

### 如何并发认领任意方向或自由脑补新提案

1. 点击 [**自由认领任意项 / 脑补新提案 Issue**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)——自由选择任意 `T1–T8` 单库、任意 `V1–V8` 行业方向或跳出清单的全新脑补提案，并勾选 **5 项强制硬自检**。
2. 开工后在 Issue 下贴出你的仓库链接。**14 天自动释放规则**：连续 **14 天**无可见可编译提交即自动释放认领。
3. 独立库完成后请先发布并确认上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/)（推送无 `v` 前缀 SemVer Tag，如 `0.1.0`），再向 `awesome-lin` 提交清爽的 **1 行收录 PR**。

### 6 条机审 + 人审硬验收标准

1. **工具链三件套与跨目标 0 告警**：通过 `lin fmt --check .`、`lin check --deny-warnings --include-tests`、`lin test --no-cache --race`，以及适用跨目标（`x86_64-linux`、`wasm32-wasi`/`wasm32-none`、`js-none` 或 `--bare`）全部 `0` 告警。
2. **LV 分层与纯 Lin / FFI 边界合规**：通过 `check_lv.py --strict`（零循环、零向上依赖）；纯 Lin 包在 `lin.toml` 中不手写 `pure` 且非测试 `src/` 零 `std.ffi`/`@Extern`/`@Link`；`L4` 硬件 FFI 库统一走 `dynload >=0.1.5` 并自带确定性无头 `Mock*` 驱动。
3. **安全、反作弊与合规红线**：通过 `unsafe`/`fixed`/密码热路径审查、`--opt none` vs `--opt size` vs `--opt speed` 差分测试、对抗边界单测（`0/1/7/8/15/16/17B`、截断、防炸弹）及上述全部安全合规红线。
4. **真实外部工具或标准向量对拍（零假壳）**：协议、存储、编解码与硬件类项目必须提供可复现的 1 分钟外部主流工具互操作对拍或官方公开测试向量验证。
5. **基准、双语文档与最小示例齐全**：提供核心热路径 `@Bench` 基准、诚实说明能力边界的中英文 `README` 与至少 1 个可运行示例。
6. **规范卫生与收录先后顺序**：UTF-8（无 BOM）+ LF、零本机绝对路径、库仓 `lin.toml` 零 `path =` 依赖、无 `v` 前缀 SemVer Tag，且**先上架 `linlang-dev/packages` 索引后再提 1 行 PR 收录至 `README`**。

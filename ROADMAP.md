<div align="center">

# Lin Community 2D Capability Mesh Roadmap

**8 Vertical Technical Capability Domains (`T1–T8`, strict `L1 → L4` reusable libraries) × 8 Horizontal Industry Scenario Matrices (`V1–V8`, cross-industry composition)**

[**Awesome Lin Index**](README.md) · [**Claim Any Item / Free Proposal**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**Package Index**](https://linlang-dev.github.io/packages/) · [**Contributing Guide**](CONTRIBUTING.md)

English | [简体中文](ROADMAP.zh-CN.md)

</div>

---

> **Open Parallel Governance — Quality Gates, NOT Artificial Quotas or Schedules:**
> - **Unlimited Parallel Open Claiming (No Quotas, No Artificial Timelines):** Any number of developers may claim and build **any** library in `T1–T8`, **any** industry scenario in `V1–V8`, or **any brand-new free-brainstorm idea** simultaneously in parallel. Core Maintainers mark **Recommended Priority Foundations** purely as directional guidance — never as a lock or quota cap.
> - **Build Reusable Libraries First:** General-purpose algorithms, protocols, storage cores, and UI kits belong in clean `L1 → L4` single-purpose packages (zero cycles, verified via `scripts/check_lv.py`), never buried inside one showcase.
> - **Three Objective Quality Gates (Preventing PR Floods Without Blocking Contributors):**
>   1. **Registry-First (1-Line Listing PR Only):** Publish and confirm indexing on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) **before** opening a 1-line listing PR to `awesome-lin` (keeps `README.md` clean and blocks empty shells);
>   2. **Issue Claim + 5 Mandatory Hard Self-Checks (No Blind Placeholder PRs):** Open an issue via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) and confirm all 5 objective checks (`fmt`/`check`/`test --race` `0w`, `@Bench`, real external tool/vector interop or headless `Mock*`, LV DAG `check_lv.py`, safety & compliance redlines);
>   3. **14-Day Inactivity Auto-Release:** Claims with no visible, compilable progress for **14 days** automatically reopen so no slot stays parked.

---

## Core Team vs. Community Ownership

- **Core Maintainers focus on:**
  1. **Finishing Phase 2 (100% baseline polish first):** driving all `181+` existing community packages and the 7 original Wanted packages to peak performance and 29-target cross-platform maturity;
  2. **Stewarding LV layering & objective quality gates:** maintaining `scripts/check_lv.py`, reusable interfaces, and the 6 acceptance criteria;
  3. **Leading high-leverage shared foundations + 2–3 S-tier reference implementations** (e.g. `erasure`, `storage-kit`, `gui-kit`, `loom-ui`, `media-player`, plus 2–3 reference systems such as `lin-edge`, `lindb`/`lin-redis`, or `lin-bastion`) as "gold-standard Lin engineering" templates.
- **Fully Open for Parallel Community Claiming & Free Brainstorming:**
  - **Every single item** in `T1–T8` and `V1–V8` is open for immediate parallel claiming (no queue, no batch lock);
  - **Finished Showcase Gallery:** Industry applications enter `README.md` Showcase Projects only as runnable finished products (no placeholder Wanted tables in `README.md`), and **brand-new proposals outside this seed pool** are always welcome!

---

## Cross-Complementing 2D Capability Mesh (`T1–T8 × V1–V8`)

```mermaid
flowchart LR
    subgraph T["Vertical Axis · 8 Technical Capability Domains (L1->L4 Reusable Libraries)"]
        T1["T1 Core Algorithms: erasure · text-rope · net-pkt"]
        T2["T2 Storage & Lakehouse: storage-kit · arrow · lindb · lin-redis · lin-search · lin-mq · lin-s3 · lin-olap · lin-compute · table-catalog · lin-tsdb"]
        T3["T3 Network, Edge & Cloud: lin-link · oci · mdns · pcap · lin-kms · lin-edge(lin-fn) · lin-ctr · lin-cloud · lin-tunnel · lin-router"]
        T4["T4 Graphics, Media & Dual-UI: gui-kit · loom-ui · media-player · svg · dsp · crdt · rtsp · webrtc-lite · hwcodec · openxr"]
        T5["T5 Office, Terminal & Input: vt100 · ime-core · docx · pptx · p2p-sync · workflow"]
        T6["T6 AI, Agent Harness & Embodied: tensor · pointcloud · agent-harness · robotics · sim-env"]
        T7["T7 Finance & Geospatial: geo · orderbook · ledger"]
        T8["T8 Embedded, Industrial, Energy, Marine, Auto & Peripherals: lin-rtos · fs-bare · net-bare · smartcard · opcua/s7-plc · iec-power · nmea · auto-diag · pcsc/serial/hid/ble/wifi · lin-os"]
    end

    subgraph V["Horizontal Axis · 8 Industry Scenario Matrices (Cross-Industry Composition)"]
        V1["V1 Cloud Native, Serverless, Zero-JVM Lakehouse & FinTech"]
        V2["V2 Zero-Trust Bastion, Cross-Platform Remote Control, Soft-Router & Audit"]
        V3["V3 Live Streaming, Tri-Platform Media Player, Conferencing & Light Editing"]
        V4["V4 Collaborative Workspace, Office, Code/MD Editor, Input & Creative Engines"]
        V5["V5 Offline/Online Maps & Unified Commerce / Delivery / Ride-Hailing LBS"]
        V6["V6 AI Agent Harness, Hybrid RAG Desk, Robotics Control & World-Model Sim"]
        V7["V7 Industrial SCADA/PLC, Solar/Storage EMS, Marine AIS & Local Smart Home"]
        V8["V8 Auto Diagnostics & Sim Cockpit (non-ASIL-D), Smartcard Studio, RTOS/OS & Free Proposals"]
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

## Vertical Axis (`T1–T8`): 5-Element Reusable LV Library Matrix (All Open in Parallel)

> Items marked **`★ Recommended Priority`** are highest-leverage shared foundations guided first by Core Maintainers (still open for parallel community claims — **zero quota caps**). Every L4 FFI hardware library must build on `lin-community/dynload >=0.1.5` and include a deterministic headless `Mock*` driver.

| Domain | What's Missing (Single-Purpose LV Library) | What to Reuse (Existing L0–L4 & Intra-Layer) | Benchmark Rival(s) | Quantitative Perf / Quality Targets & 1-Min Interop (Honest Bounds) | Cross-Platform Targets & Redlines |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`T1` Core Algorithms** | **L1**: `erasure` ★, `text-rope` ★, `net-pkt` | L0 `core.{simd,mem,bits}` (0 external deps) | `reed-solomon-simd` / `ropey` / `etherparse` | `@NoGC` `0 allocs` hot paths; `erasure` SIMD `GF(2^8)` `>=1 GB/s`; `text-rope` `O(log N)` 100MB edit `<100 us`; `net-pkt` zero-copy L2–L4 parse; 1-min RFC/golden vector checks | Native 4-arch · `wasm32` · `js` · `--bare`; subtraction bounds (`end - pos >= N`); `erasure` GF tables for public data only (never crypto secrets) |
| **`T2` Storage, DB & Lakehouse** | **L2**: `storage-kit` ★ (w/ Web IndexedDB), `arrow`<br/>**L3**: `lindb` ★, `lin-redis` ★, `lin-search`, `lin-mq`, `lin-s3`, `lin-olap`, `lin-compute`, `table-catalog`, `lin-tsdb` | L1 `erasure`/`bytes`/`lz4`/`zstd-pure`/`decimal`; L2 `storage-kit`/`arrow`/`dataframe`/`vec-index`/`raft`/`kv`/`tls`/`smart-socket`; L3 `tsdb-ring`/`aws`/`smart-mqtt` | **SQLite/PostgreSQL** (`lindb`) · **Redis** (`lin-redis`) · **Elasticsearch/Qdrant** (`lin-search`) · **Kafka/NATS JetStream** (`lin-mq`) · **MinIO/RustFS** (`lin-s3`, replacing HDFS) · **ClickHouse/Doris** (`lin-olap`) · **Spark/DataFusion** (`lin-compute`) · **InfluxDB/VictoriaMetrics** (`lin-tsdb`) | Single binary `2–8 MB` zero-libc, `<10 ms` cold start, zero-GC flat Arena RSS; `lindb` `psql` + truncated-WAL crash recovery; `lin-redis` `redis-benchmark -P 16 -c 50`; `lin-s3` 200MB+ constant-RSS streaming + `aws-cli`/`mc`/`rclone`; `lin-olap` MySQL wire + Arrow vectorized scan; honest bound: no petabyte distributed shuffle v0.1 | Linux/macOS/Win Native · `storage-kit`/`lindb` core `wasm32` & Mobile `.so`/`.a` · page codec `@NoGC`; strict CRC32C, anti-OOM caps, constant-time auth & `Zeroize()` |
| **`T3` Network, Edge, Security & Cloud** | **L3**: `lin-link` ★, `lin-edge` ★ (w/ `lin-fn`), `lin-kms`, `oci`, `lin-ctr`, `lin-cloud`, `lin-tunnel`, `lin-router`, `mdns`, `pcap` | L1 `net-pkt`/`erasure`/`router`/`gzip`/`brotli`/`zstd-pure`/`tar`/`gm`/`pqc`/`argon2`/`ip-trie`; L2 `tls`/`tlcp`/`grpc`/`ws`/`rudp`/`smux`/`raft`/`loom-ui`; L3 `acme`/`config`/`resilience`/`prometheus`/`otel` | **Nginx/Caddy** (`lin-edge`) · **Cloudflare Workers** (`lin-fn`) · **HashiCorp Vault** (`lin-kms`) · **Docker/K8s** (`lin-ctr`/`lin-cloud`) · **Tailscale/frp** (`lin-tunnel`) · **OpenWrt/FRR** (`lin-router`) · **tcpdump/Wireshark-lite** (`pcap`) | `lin-edge` `2–8 MB`, `wrk`/`h2load` vs Nginx/Caddy + Singleflight 1x origin fetch; `lin-fn` **`5.1 ms` Native / `1.56 MiB` RSS / `wasm32-wasi` / sub-ms `.lbc`**; `lin-link` 15% loss FEC recovery; `lin-ctr` `docker load` + Linux NS/`cgroups v2`; `lin-kms` `openssl`/`ssh-keygen` + Shamir `t-of-n` | Linux 4-arch zero-libc · `wasm32-wasi` (`lin-fn`) · Mobile SDK (`lin-link`); KMS zero plaintext root key + constant-time crypto; `lin-ctr` Zip-Slip & capability drop; defensive `pcap` only |
| **`T4` Graphics, Media & Dual-UI** | **L2**: `gui-kit` ★, `loom-ui` ★, `media-player` ★, `svg`, `dsp`, `crdt`<br/>**L3**: `rtsp` ★, `webrtc-lite`<br/>**L4**: `hwcodec`, `openxr` | L1 `xml`/`bytes`; L2 `gui`/`draw2d`/`font`/`text`/`image`/`loom`/`web`/`media`/`video`/`audio`/`mp3`/`audio-mixer`; L3 `lin-link`; L4 `dynload >=0.1.5` | **egui/ImGui** (`gui-kit`) · **Solid/Vue UI kits** (`loom-ui`) · **MPV/Kugou** (`media-player`) · **SRS** (`rtsp`) · **LiveKit/Pion** (`webrtc-lite`) · **Yjs/Automerge** (`crdt`) | `media-player` `@NoGC` PTS A/V sync `<=40 ms`; `dsp` `@NoGC` zero-alloc FFT/VAD; `rtsp` `ffmpeg`/`ffprobe` RTMP/RTSP/GB28181 ingest; `webrtc-lite` `<200 ms` SFU; honest bound: pure-Lin software codec targets 720p–1080p/WASM, 4K 120FPS hooks optional `hwcodec` | Native Desktop (`gui-kit`) · Web (`loom-ui`/`wasm32-none` SIMD128) · Mobile 3-target (`media-player`); `hwcodec`/`openxr` graceful pure-Lin/Mock fallback; anti-frame-bomb caps |
| **`T5` Office, Terminal & Input** | **L2**: `vt100` ★, `ime-core`<br/>**L3**: `docx`, `pptx`, `p2p-sync`, `workflow` | L1 `text-rope`/`zip`/`xml`/`diff`/`bytes`; L3 `mdns`/`lin-link` | **xterm.js/vte** (`vt100`) · **Rime** (`ime-core`) · **LibreOffice/python-docx** (`docx`/`pptx`) · **Syncthing/AirDrop** (`p2p-sync`) · **Temporal-lite** (`workflow`) | `vt100` zero-alloc cell grid diff; `ime-core` `<1 ms` Trie/N-gram candidate lookup; `docx`/`pptx` LibreOffice round-trip; `p2p-sync` rolling-hash chunk dedup over LAN/WAN | Native · `wasm32-none` (`vt100`/`ime-core`) · Mobile; strict XML XXE disable, Zip-Slip & decompression-bomb caps |
| **`T6` AI, Agent Harness & Embodied** | **L2**: `tensor`, `pointcloud`<br/>**L3**: `agent-harness`, `robotics`, `sim-env` | L1 `linalg`/`vecmath`/`ecs`; L2 `physics3d`/`render3d`/`vec-index`; L3 `agent`/`mcp`/`llm`/`lin-ctr`; L4 `llama`/`onnxruntime` | **Candle/llama.cpp light core** (`tensor`) · **PCL/Open3D** (`pointcloud`) · **OpenHands/LangGraph Harness** (`agent-harness`) · **ROS2 rclcpp** (`robotics`) · **MuJoCo/Gymnasium light core** (`sim-env`) | `tensor` SIMD `F32x4`/`I32x4` INT4/INT8 quantized matmul; `robotics` `@NoGC` `<100 us` FK/IK/Kalman control loop; `sim-env` deterministic multi-coroutine Gym step; honest bound: no multi-node CUDA training | Native · `wasm32` · Mobile edge inference · `@NoGC` real-time control (`robotics`); `agent-harness` sandbox isolation & least-privilege tool allowlists |
| **`T7` Finance & Geospatial** | **L2**: `geo` ★, `orderbook`<br/>**L3**: `ledger` | L1 `decimal`/`bytes`; L2 `raft`/`storage-kit` | **Uber H3 / Turf / OSRM** (`geo`) · **LMAX / C++ matching** (`orderbook`) · **TigerBeetle-style double-entry** (`ledger`) | `orderbook` **`@NoGC` `0 allocs` sub-microsecond match** + deterministic replay; `geo` H3/R-Tree/MVT tile encode & A*/CH routing; `ledger` exact `decimal` zero-float-drift debit==credit invariant + hash chain | Native · `wasm32` (`geo`) · Mobile · `@NoGC` (`orderbook`); strict overflow-safe arithmetic, `--race` zero-oversell, tamper-evident audit |
| **`T8` Embedded, Industrial, Energy, Marine, Auto & Peripherals** | **L2**: `lin-rtos`, `fs-bare`<br/>**L3**: `net-bare`, `smartcard` ★, `opcua`, `s7-plc`, `iec-power`, `nmea`, `auto-diag`, `lin-os`<br/>**L4**: `serial` ★, `pcsc`, `hid-usb`, `ble`, `wifi-ctrl` | L0 `core.*`; L1 `net-pkt`/`gm`/`asn1`/`bytes`; L3 `modbus`/`can`/`mcu-hal`/`tsdb-ring`; L4 `dynload >=0.1.5` | **FreeRTOS/Embassy** (`lin-rtos`) · **LittleFS** (`fs-bare`) · **OpenSC/libnfc** (`smartcard`/`pcsc`) · **Ignition/Node-RED** (`opcua`/`s7-plc`) · **Signal K/OpenCPN** (`nmea`) · **python-can/udsoncan** (`auto-diag`) · **xv6/rCore** (`lin-os`) | `lin-rtos`/`fs-bare`/`net-bare` `--bare` `@NoGC` zero-heap firmware; `lin-os` boots QEMU `riscv64`/`aarch64`; `smartcard`/`iec-power`/`nmea`/`auto-diag` 100% official protocol vector byte-exact checks; L4 peripheral drivers pass headless `Mock*` CI | `--bare` Cortex-M/RV32/RV64 · Linux ARM edge boxes · Desktop/Mobile; **🔒 NO smartcard/NFC cracking or cloning (Crypto-1 Darkside/Nested banned); 🔒 Auto stacks strictly non-ISO 26262 ASIL-D** |

---

## Horizontal Axis (`V1–V8`): 5-Element Industry Scenario Matrix (Finished Showcase Gallery & Open Claims)

> **Gallery Policy (No Placeholder Tables in `README.md`):** Every scenario below is open for parallel claiming or community free brainstorming. End-to-end applications join `README.md` **Showcase Projects** only once runnable and verified against the 6 acceptance criteria.

| Industry Domain | Seed Flagship Scenarios (Open in Parallel — *Core Team Leads 2–3 S-Tier Templates*) | Reused `T1–T8` Libraries | Benchmark Rival(s) | Quantitative Perf / Quality Targets & 1-Min Interop (Honest Bounds) | Cross-Platform & Compliance Redlines |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`V1` Cloud Native, Serverless, Lakehouse & FinTech** | `lin-edge`(+`lin-fn`), `lindb`, `lin-redis`, `lin-kms`, `lin-s3`, `lin-search`, `lin-mq`, `lin-ctr`+`lin-cloud`, `lin-olap`, `lin-compute`, `table-catalog`, `lin-tsdb`, FinTech matching demo (`orderbook`+`ledger`) | `erasure`, `storage-kit`, `arrow`, `raft`, `oci`, `loom-ui`, `orderbook`, `ledger` | **Nginx/Caddy · Cloudflare Workers · SQLite/PG · Redis · ES/Qdrant · Kafka · MinIO · Vault · ClickHouse/Doris · Spark · InfluxDB · LMAX** | `2–8 MB` zero-libc static binaries, `5.1 ms` cold start, zero JVM memory tax; 1-min interop: `wrk`/`h2load`, `psql`/`pgbench`, `redis-benchmark`, `aws-cli`/`mc`, `openssl`/`ssh-keygen`, `docker load`, 3-node failover | Cloud 4-arch Linux · Edge/Serverless · Web `loom-ui`; KMS Shamir zero plaintext, mTLS, anti-SSRF/smuggling |
| **`V2` Zero-Trust Ops, Remote Control & Soft-Router** | `lin-bastion` (Mode A enterprise bastion + Mode B UU-Remote/RustDesk desktop control), `lin-router`, `lin-tunnel`, defensive packet audit | `ssh`, `vt100`, `lin-link`, `lin-kms`, `video`, `net-pkt`, `pcap`, `smartcard`, `gui-kit`, `loom-ui`, mobile bridges | **JumpServer + RustDesk / UU-Remote · OpenWrt / FRR · Tailscale / frp · tcpdump / Wireshark-lite** | Single core across Web (`wasm32-none`), PC (`gui-kit`), and **Mobile (Android 16KB `.so` / iOS `.a` / OHOS `.so`)**; 15% loss FEC streaming; 1-min interop: real `openssh` (`sshd`), Wireshark `.pcap`; honest bound: pure-Lin soft codec for office/WASM, 4K120 via `hwcodec` | Server · Web WASM · Desktop · **Mobile 3-target**; **`known_hosts` Fail-Closed**, E2E encrypted relay, WASM `Zeroize()`, defensive audit only |
| **`V3` Live Streaming, Tri-Platform Player & Conferencing** | `iot-media-hub` (Douyin/Kuaishou-class live + danmaku burst + Kugou-class music/video player + camera hub), `<200ms` conferencing SFU, lightweight NLE & VAD | `rtsp`, `lin-link`, `media-player`, `webrtc-lite`, `dsp`, `video`, `audio-mixer`, `gui-kit`, `loom-ui`, `lin-edge`, `lin-s3`, `lin-redis`, `lin-mq`, optional `hwcodec` | **SRS + Douyin/Kuaishou live stack · MPV / Kugou · LiveKit / Pion** | GOP instant-start `<1 s`, PTS A/V sync `<=40 ms`, `ws` `50 GB/s` mask + `lin-redis`/`lin-mq` danmaku burst; 1-min interop: `ffmpeg`/`ffprobe` RTMP/RTSP/HTTP-FLV/LL-HLS, 15% loss FEC, `mosquitto_pub/sub` | Server · Edge CDN · Web WASM · Desktop · **Mobile 3-target** · Edge MCU; anti-frame-bomb caps, Digest/Token auth, anti-amplification Cookie |
| **`V4` Collaborative Workspace, Office & Creative Engines** | `lin-workspace` (Lark/Feishu), `lin-office`, `lin-pad`, `ime-core`, `lin-pixel-studio` (Mini-PS), `lin-studio-engine` (Mini-Unity+VR+`--hot-update`), `lin-emu` (GBA/NES)+`lin-mobile-sim`, `lin-browser-core` | `text-rope`, `crdt`, `docx`, `pptx`, `ime-core`, `p2p-sync`, `workflow`, `gui-kit`, `loom-ui`, `openxr`, `std.hot` | **Lark(Feishu) / Mattermost · WPS / LibreOffice · Notepad++ / Obsidian · Rime · Photopea · Unity / Godot · NetSurf / Ladybird · mGBA** | `lin-studio-engine` `<2 ms` `.lbc` hot-update + `Ed25519` auto-revert; `lin-pixel-studio` 64×64 Tile CoW + Native==WASM SIMD128; `lin-emu` 60FPS `@NoGC`; 1-min interop: LibreOffice, ImageMagick/`psd-tools`, Blender `.glb`, `nestest`/`gba-tests`, Acid1+WPT Flexbox; honest bound: static docs/articles browser (no V8/Chrome), no full mobile OS VM | Desktop · Web WASM SIMD128 · Mobile bridge (`lin-mobile-sim` & `.lbc`); **0 commercial ROMs/BIOS**, no fake WebView browser, DOM/OOM caps |
| **`V5` Maps, Navigation & Commerce / LBS Dispatch** | `lin-maps-nav` (offline/online vector maps & routing), `lin-commerce-lbs` (unified high-concurrency e-commerce, delivery & ride-hailing LBS dispatch) | `geo`, `ledger`, `lindb`, `lin-redis`, `lin-mq`, `lin-search`, `workflow`, `lin-edge`, `svg`, `gui-kit`, `loom-ui` | **OSRM / MapLibre · Uber H3 · Meituan / Didi / Taobao core flash-sale & dispatch skeleton** | `wrk` flash-sale & geofence dispatch load test; `--race` zero oversell; `decimal` double-entry debit==credit invariant; OSM/MVT vector tile render | Server · Web WASM · Desktop · Mobile `geo` core; strict idempotency, overflow-safe accounting, rate limiting |
| **`V6` AI Agent Harness, Knowledge Desk & Embodied Sim** | `showcase/local-ai-desk` upgrade (`lin-search`+`lindb`+`loom-ui`+`agent-harness`), Agent eval/sandbox platform, embodied robotics control & world-model sim | `tensor`, `pointcloud`, `agent-harness`, `robotics`, `sim-env`, `lin-search`, `lindb`, `lin-ctr`, `render3d`, `physics3d` | **OpenHands / LangGraph Harness · Dify / AnythingLLM · Candle / llama.cpp light core · ROS2 rclcpp · MuJoCo / Gymnasium light core** | Hybrid BM25+HNSW RAG + MCP loop; deterministic trajectory replay; `@NoGC` `<100 us` control loop; standard PCD/URDF checks; honest bound: edge quantized inference & deterministic sim (not massive CUDA training) | Server · Desktop · Web `loom-ui` · Edge `@NoGC`; MCP write tools Fail-Closed human approval, WASM/`lin-ctr` sandbox isolation |
| **`V7` Industrial, Energy, Marine & Local Smart Home** | Industrial SCADA/PLC box, Solar/Storage/EV EMS, Marine AIS chart & buoy telemetry, local-first zero-cloud `lin-smart-home` | `opcua`, `s7-plc`, `modbus`, `iec-power`, `nmea`, `geo`, `lin-tsdb`, `mdns`, `mqtt`, `coap`, `ble`, `serial`, `wifi-ctrl`, `workflow`, `loom-ui` | **Ignition / Node-RED edge box · EMQX + Influx · OpenCPN / Signal K · Home Assistant** | `2–8 MB` ARM edge binary, zero-cloud offline resilience, satellite/radio FEC telemetry; 1-min interop: open-source Modbus/OPC UA/IEC-104/OCPP/AIS simulators, `mosquitto`, headless `Mock*` CI | Edge Linux ARM · Web `loom-ui` · **`--bare` MCU**; strict protocol bounds, headless `Mock*` hardware drivers |
| **`V8` Auto Sim/Diag, Smartcard, RTOS/OS & Free Proposals** | Auto diagnostics & 3D sim cockpit, `lin-card-studio`, `lin-rtos`+`fs-bare`+`net-bare`, QEMU `lin-os`, **plus community free-brainstorm verticals** (medical DICOM/FHIR, ActivityPub/ATProto, scientific tools, etc.) | `auto-diag`, `can`, `pointcloud`, `smartcard`, `pcsc`, `lin-rtos`, `fs-bare`, `net-bare`, `lin-os`, `gui-kit` | **Foxglove Studio / python-can + udsoncan · OpenSC / libnfc · FreeRTOS / Embassy · xv6 / rCore** | Official ISO 7816/NDEF/EMV/PBOC/PIV/CTAP2 & UDS/ISO-TP vectors; zero-heap `--bare` firmware; QEMU `riscv64`/`aarch64` boot | Desktop · **`--bare` MCU/QEMU**; **🔒 NO smartcard cracking/cloning (Crypto-1 Darkside/Nested banned); 🔒 Auto stacks strictly research/sim/diag/infotainment — NEVER ISO 26262 ASIL-D production drive-by-wire** |

---

## Mandatory Compliance & Safety Redlines (Zero-Tolerance)

1. **Zero Cheating & Memory/Crypto Safety:** Every `unsafe`/`fixed`/pointer/SIMD loop must use overflow-safe subtraction bounds (`end - pos >= N`); all decoders/parsers must enforce anti-bomb caps, recursion depth limits, and path-traversal guards; cryptography and `lin-kms` must use constant-time implementations (no secret-indexed lookup tables), `Zeroize()`, and zero plaintext root-key storage; `lin-bastion` must enforce Fail-Closed `known_hosts`.
2. **Smartcard / NFC / RFID Legal Compliance (`smartcard` / `pcsc` / `lin-card-studio`):** Only authorized, publicly documented standards and hardware security keys (ISO 7816, NDEF, EMV public directories, PBOC/JT/T 978, PIV/OpenPGP/FIDO2 CTAP2) are allowed. **Any unauthorized cracking, key brute-forcing, sniffing attacks, or copy-protection bypass/cloning (e.g., MIFARE Classic Crypto-1 Darkside/Nested attacks) is strictly prohibited.**
3. **Automotive Safety Honesty (`auto-diag` & 3D Sim Cockpit):** Explicitly scoped to **research prototypes, offline/HIL simulation, diagnostics, and non-safety-critical infotainment cockpits** — **never** claimed as a substitute for **ISO 26262 ASIL-D** certified production drive-by-wire systems.
4. **Copyright & Scope Honesty:** No proprietary/commercial game ROMs or BIOS images in `lin-emu` (open-source/public-domain test ROMs only); no fake WebView wrappers claiming to be a pure-Lin browser engine; report compiler/std bugs as minimal 10–30 line reproducer issues to `linlang-dev/lin`.

---

## 6 Hard Acceptance Criteria & How to Claim

### How to Claim Any Direction or Propose Something New (Unlimited Parallel)

1. Open an issue via [**Claim Any Item / Free Proposal**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) — pick any `T1–T8` library, any `V1–V8` industry scenario, or propose a brand-new idea outside the roadmap, and check all **5 mandatory hard self-checks**.
2. Share your repository URL when starting. **14-Day Auto-Release Rule:** Claims with no visible, compilable progress for **14 days** reopen automatically.
3. Publish finished libraries to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) first (plain SemVer tag without `v`, e.g. `0.1.0`), then submit a clean **1-line listing PR** to `awesome-lin`.

### 6 Automated + Manual Acceptance Criteria

1. **Toolchain 3-Piece & Cross-Target Zero Warnings:** Passes `lin fmt --check .`, `lin check --deny-warnings --include-tests`, `lin test --no-cache --race`, and applicable cross-targets (`x86_64-linux`, `wasm32-wasi`/`wasm32-none`, `js-none`, or `--bare`) with `0` warnings.
2. **LV Layering & Pure-Lin / FFI Boundaries:** Passes `check_lv.py --strict` (zero cycles, zero upward edges); pure-Lin packages omit `pure` in `lin.toml` and have zero `std.ffi`/`@Extern`/`@Link` in non-test `src/`; `L4` FFI adapters use `dynload >=0.1.5` and provide deterministic headless `Mock*` drivers for CI.
3. **Security, Anti-Cheat & Compliance Redlines:** Passes line-by-line review of `unsafe`/`fixed`/crypto paths, `--opt none` vs `--opt size` vs `--opt speed` differential tests, adversarial boundary tests (`0/1/7/8/15/16/17B`, truncation, bombs), and all compliance redlines above.
4. **Real External Tool / Standard Vector Interop (No Fake Shells):** Protocols, storage engines, codecs, and hardware stacks must provide reproducible 1-minute interop with mainstream external tools or published official test vectors.
5. **Benchmarks, Bilingual Docs & Runnable Example:** Ships `@Bench` benchmarks for core hot paths, honest EN/ZH READMEs documenting capabilities and boundaries, and at least one runnable example.
6. **Hygiene & Registry Order:** UTF-8 (no BOM) + LF, zero machine-local absolute paths, zero `path =` dependencies in library `lin.toml`, plain SemVer tags, and indexed on `linlang-dev/packages` **before** opening a 1-line `awesome-lin` listing PR.

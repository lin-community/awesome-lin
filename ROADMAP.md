<div align="center">

# Lin Community 2D Capability Mesh Roadmap

**8 Vertical Technical Capability Domains (`T1–T8`, strict `L1 → L4` reusable libraries) × 8 Horizontal Industry Scenario Matrices (`V1–V8`, cross-industry composition)**

[**Awesome Lin Index**](README.md) · [**Claim / Propose via Issue**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**Package Index**](https://linlang-dev.github.io/packages/) · [**Contributing Guide**](CONTRIBUTING.md)

English | [简体中文](ROADMAP.zh-CN.md)

</div>

---

> **How to use this roadmap:**
> - **Build reusable libraries first — never trap general-purpose cores inside a single showcase.** Every capability along the vertical axis (`T1–T8`) belongs to a clean `L1 → L4` single-purpose package with zero circular dependencies, so multiple industries (`V1–V8`) compose and amplify the same foundation.
> - **The 8 industry matrices & 16 flagship seeds below are a starting seed pool, NOT a ceiling.** Community contributors are warmly encouraged to **brainstorm and propose brand-new pure-Lin libraries, niche protocols, or vertical applications** using the [Roadmap Claim / Free Proposal template](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml).
> - **Registry-first discipline:** Items listed here are roadmap targets (not yet listed as `Available` in [`README.md`](README.md)). A package moves to `Available` in `README.md` only **after** it is published and indexed on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/).

---

## Core Team vs. Community Ownership

To avoid sprawling half-finished prototypes while keeping the door wide open for contributors:

- **Core Maintainers focus on:**
  1. **Finishing Phase 2 (100% baseline polish first):** pushing all `181+` existing community packages and the 7 original Wanted packages to peak performance and 29-target cross-platform maturity;
  2. **Stewarding LV layering rules & quality gates:** maintaining `scripts/check_lv.py`, reusable library boundaries, and the 6 acceptance criteria below;
  3. **Building critical shared foundations + 2–3 S-tier flagship reference implementations** (e.g. `erasure`, `storage-kit`, `gui-kit`, `loom-ui`, `media-player`, and reference S-tier systems like `lin-edge`, `lindb`/`lin-redis`, or `lin-bastion`) to establish clear "gold-standard Lin engineering" templates.
- **Open for Community Claiming & Free Brainstorming:**
  - Every other single-purpose library in `T1–T8` and every scenario in `V1–V8` is **open to claim today**;
  - Contributors are equally welcome to **invent and pitch entirely new libraries or industry scenarios** outside the seed pool!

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

## Vertical Axis (`T1–T8`): Claimable Reusable LV Libraries

All libraries must follow the five-layer DAG (`L0 → L1 → L2 → L3 → L4`, zero cycles, verified via `python3 scripts/check_lv.py`). FFI hardware adapters in `L4` must use `lin-community/dynload >=0.1.5` and include a deterministic headless `Mock*` implementation so CI passes without physical hardware.

| Domain | L1 Pure Primitives (`0`/minimal deps) | L2 Core Engines & Dual-UI Kits | L3 Domain Protocols & Embeddable Service Cores | L4 `dynload` Hardware FFI (with Headless Mock) |
| :--- | :--- | :--- | :--- | :--- |
| **`T1` Algorithms & Core Structures** | `erasure` (`@NoGC` SIMD `GF(2^8)` RS + XOR FEC), `text-rope` (Piece Table/Rope), `net-pkt` (`@NoGC` L2–L4 packet codec) | — | — | — |
| **`T2` Storage, Databases & Lakehouse** | — | `storage-kit` (4KB/8KB Page Cache, CRC32C WAL, recovery, zero-GC flat Arena + Web IndexedDB adapter), `arrow` (columnar memory & IPC) | `lindb` (SQLite-grade file core + PG Wire v3), `lin-redis` (RESP2/3), `lin-search` (BM25/CJK + `vec-index` HNSW), `lin-mq` (CommitLog + DLQ + `raft` + MQTT bridge), `lin-s3` (S3 + RS erasure, replacing legacy HDFS), `lin-olap` (MPP columnar + MySQL wire), `lin-compute` (batch/stream DAG), `table-catalog` (Iceberg-lite catalog), `lin-tsdb` (PromQL/TSDB on `tsdb-ring`) | — |
| **`T3` Network, Edge, Security & Cloud** | — | — | `lin-link` (ICE-lite/STUN/TURN + `rudp`+`smux`+`lz4`+`erasure`+AEAD), `oci` (OCI Registry/Layer/Layout), `mdns` (mDNS/DNS-SD), `pcap` (PCAP/PCAPNG), `lin-kms` (Shamir `t-of-n` + envelope encryption + dynamic PKI/SSH CA), `lin-edge` (Nginx+Caddy+CDN + built-in `lin-fn` WASM/5ms Serverless), `lin-ctr` (Linux zero-libc containers), `lin-cloud` (control plane), `lin-tunnel` (frp/Mesh VPN), `lin-router` (soft-router/switch/firewall) | — |
| **`T4` Graphics, Media, Streaming & Dual-UI** | — | `gui-kit` (native desktop UI widgets & themes on `gui`/`draw2d`), `loom-ui` (pure-Lin reactive Web UI kit on `loom`/`web`), `media-player` (tri-platform PTS-synced player core), `svg`, `dsp` (`@NoGC` FFT/filters/VAD/AEC), `crdt` (collaborative RGA/LWW) | `rtsp` (RTSP/RTMP/RTP/RTCP/SDP/ONVIF/GB28181), `webrtc-lite` (`<200ms` SFU: ICE-lite + DTLS-SRTP + NACK/PLI/TWCC) | `hwcodec` (VideoToolbox/VAAPI/NVENC/FFmpeg optional fallback), `openxr` (VR/XR) |
| **`T5` Office, Terminal & Input** | — | `vt100` (VT100/xterm-256color terminal emulator core), `ime-core` (Rime-grade pure-Lin IME engine) | `docx`, `pptx`, `p2p-sync` (Syncthing/AirDrop-grade sync), `workflow` (DAG approval / state machine / Saga) | — |
| **`T6` AI, Agent Harness & Embodied** | — | `tensor` (pure-Lin N-D Tensor + INT4/INT8 quantized ops), `pointcloud` (LiDAR PCD/LAS/KD-Tree/ICP) | `agent-harness` (trajectory eval + tool guardrails + WASM/container sandbox), `robotics` (`@NoGC` URDF/FK/IK/PID/MPC/Kalman), `sim-env` (deterministic world-model Gym) | — |
| **`T7` Finance & Geospatial** | — | `geo` (projections, GeoHash/H3, R-Tree, MVT tiles, routing), `orderbook` (`@NoGC` nanosecond matching engine) | `ledger` (`decimal` double-entry ledger + tamper-evident hash chain) | — |
| **`T8` Embedded, Industrial, Energy, Marine, Auto & Peripherals** | — | `lin-rtos` (`--bare` preemptive RTOS), `fs-bare` (`--bare` power-loss-safe micro-FS) | `net-bare` (`--bare` TCP/IP), `smartcard` (standards-compliant ISO 7816/14443/15693/FeliCa/NDEF/EMV/PBOC/PIV/FIDO2), `opcua`, `s7-plc`, `iec-power` (IEC-104/SunSpec/DLT645/OCPP), `nmea` (NMEA 0183/2000 + AIS), `auto-diag` (DBC/ISO-TP/UDS/SOME-IP), `lin-os` (`--bare` QEMU teaching microkernel) | `pcsc` (`PCSC.framework`/`libpcsclite`/`winscard`), `serial` (UART/RS-485), `hid-usb`, `ble`, `wifi-ctrl` |

---

## Horizontal Axis (`V1–V8`): Industry Scenario Seed Pool

All scenarios below compose the reusable `T1–T8` libraries above and target 6 platforms (**Server Native · Edge/CDN/Serverless · Web `loom-ui`/WASM · Desktop `gui-kit` · Mobile Android/iOS/OHOS · Bare-Metal MCU**).

| Industry Domain | Seed Flagship Scenarios (Open to Claim — *Core Team Leads 2–3 S-Tier Templates*) | Key Reused `T1–T8` Libraries | Required Real-World Interop / Verification |
| :--- | :--- | :--- | :--- |
| **`V1` Cloud Native, Serverless, Lakehouse & FinTech** | **S-Tier**: `lin-edge` (+`lin-fn`), `lindb`, `lin-redis` · **A-Tier**: `lin-kms`, `lin-s3`, `lin-search`, `lin-mq`, `lin-ctr` + `lin-cloud` · **Lakehouse & FinTech**: `lin-olap`, `lin-compute`, `table-catalog`, `lin-tsdb`, `orderbook` + `ledger` matching engine | `erasure`, `storage-kit`, `arrow`, `raft`, `oci`, `loom-ui`, `orderbook`, `ledger` | `wrk`/`h2load`, `psql`/`pgbench`, `redis-cli`/`redis-benchmark`, `aws-cli`/`mc`/`rclone`, `openssl`/`ssh-keygen`, `docker load`, 3-node failover, MySQL client -> `lin-olap` |
| **`V2` Zero-Trust Ops, Remote Control & Soft-Router** | **S-Tier**: `lin-bastion` (Mode A: enterprise WebSSH/RBAC bastion + Mode B: UU-Remote/RustDesk-class PC/Mobile/Web remote desktop) · `lin-router` (soft-router/switch/firewall) · `lin-tunnel` (frp/Mesh VPN) · defensive packet audit console | `ssh`, `vt100`, `lin-link`, `lin-kms`, `video`, `net-pkt`, `pcap`, `smartcard`, `gui-kit`, `loom-ui`, mobile bridges | Real `openssh` (`sshd`), `known_hosts` Fail-Closed, native vs `wasm32-none` byte parity, 15% packet-loss FEC streaming, Android 16KB `.so`/iOS `.a`/OHOS `.so`, `.pcap` Wireshark interop |
| **`V3` Live Streaming, Tri-Platform Player & Conferencing** | **S-Tier**: `iot-media-hub` (SRS/TikTok-class RTMP/RTSP/GB28181 ingest, GOP instant-start, HTTP-FLV/LL-HLS via `lin-edge` CDN + `lin-s3`, danmaku burst via `ws`/`lin-redis`/`lin-mq`, plus tri-platform music/video player) · `<200ms` conferencing SFU · lightweight NLE & VAD | `rtsp`, `lin-link`, `media-player`, `webrtc-lite`, `dsp`, `video`, `audio-mixer`, `gui-kit`, `loom-ui`, optional `hwcodec` | `ffmpeg`/`ffprobe` live ingest & playback, PTS A/V sync `<=40ms`, 15% packet-loss FEC recovery, `mosquitto_pub/sub` alerts |
| **`V4` Collaborative Workspace, Office & Creative Engines** | `lin-workspace` (open-source Lark/Feishu-class IM + `crdt` docs + `workflow` + `webrtc-lite`), `lin-office` (`docx`/`xlsx`/`pptx`/`pdf`), `lin-pad` (Notepad++/MD editor), `ime-core`, **B-Tier Creative**: `lin-pixel-studio` (Mini-PS), `lin-studio-engine` (Mini-Unity + `openxr` + `--hot-update`), `lin-emu` (GBA/NES) + `lin-mobile-sim`, `lin-browser-core` (static docs/articles NetSurf-grade browser) | `text-rope`, `crdt`, `docx`, `pptx`, `ime-core`, `p2p-sync`, `workflow`, `gui-kit`, `loom-ui`, `openxr`, `std.hot` | LibreOffice/OOXML, ImageMagick/`psd-tools`, Blender `.glb` + 50x `.lbc` hot-update guard, `nestest.nes` + `jsmolka gba-tests` open-source ROMs, Acid1 + WPT Flexbox subset |
| **`V5` Maps, Navigation & Commerce / LBS Dispatch** | `lin-maps-nav` (offline/online vector tile map & routing) · `lin-commerce-lbs` (unified high-concurrency e-commerce, food delivery, and ride-hailing LBS dispatch engine) | `geo`, `ledger`, `lindb`, `lin-redis`, `lin-mq`, `lin-search`, `workflow`, `lin-edge`, `svg`, `gui-kit`, `loom-ui` | `wrk` flash-sale & geofence dispatch load test, zero oversell under `--race`, double-entry invariant verification, OSM/MVT tile rendering |
| **`V6` AI Agent Harness, Knowledge Desk & Embodied Sim** | `showcase/local-ai-desk` upgrade (`lin-search` + `lindb` + `loom-ui` + `agent-harness`), deterministic Agent eval/sandbox platform, embodied robotics control & world-model simulation | `tensor`, `pointcloud`, `agent-harness`, `robotics`, `sim-env`, `lin-search`, `lindb`, `lin-ctr`, `render3d`, `physics3d` | End-to-end hybrid RAG + MCP + audit query loop, deterministic trajectory replay, `@NoGC` control-loop jitter benchmark, standard PCD/URDF checks |
| **`V7` Industrial, Energy, Marine & Local Smart Home** | Industrial SCADA/PLC gateway, Solar/Storage/EV-Charger EMS, Marine AIS chart & buoy telemetry, local-first zero-cloud `lin-smart-home` | `opcua`, `s7-plc`, `modbus`, `iec-power`, `nmea`, `geo`, `lin-tsdb`, `mdns`, `mqtt`, `coap`, `ble`, `serial`, `workflow`, `loom-ui` | Open-source Modbus/OPC UA/IEC-104/OCPP/AIS protocol vectors & simulators, `mosquitto` interop, headless `Mock*` CI |
| **`V8` Auto Sim/Diag, Smartcard, RTOS/OS & Free Proposals** | Automotive diagnostics & 3D sim cockpit, `lin-card-studio` (compliant smartcard/NFC/RFID studio), `lin-rtos` + `fs-bare` + `net-bare`, QEMU `lin-os` microkernel, **plus community free-brainstorm verticals** (medical DICOM/FHIR, federated social ActivityPub/ATProto, scientific tools, etc.) | `auto-diag`, `can`, `pointcloud`, `smartcard`, `pcsc`, `lin-rtos`, `fs-bare`, `net-bare`, `lin-os`, `gui-kit` | Official ISO 7816/NDEF/EMV/PBOC/PIV/CTAP2 & UDS/ISO-TP vectors, QEMU `riscv64`/`aarch64` boot, strict compliance audit |

---

## Mandatory Compliance & Safety Redlines (Zero-Tolerance)

1. **Zero Cheating & Memory/Crypto Safety:** Every `unsafe`/`fixed`/pointer/SIMD loop must use overflow-safe subtraction bounds (`end - pos >= N`); all decoders/parsers must enforce anti-bomb caps, recursion depth limits, and path-traversal guards; cryptography and `lin-kms` must use constant-time implementations (no secret-indexed lookup tables), `Zeroize()`, and no plaintext root-key storage; `lin-bastion` must enforce Fail-Closed `known_hosts`.
2. **Smartcard / NFC / RFID Legal Compliance (`smartcard` / `pcsc` / `lin-card-studio`):** Only authorized, publicly documented standards and hardware security keys (ISO 7816, NDEF, EMV public directories, PBOC/JT/T 978, PIV/OpenPGP/FIDO2 CTAP2) are allowed. **Any unauthorized cracking, key brute-forcing, sniffing attacks, or copy-protection bypass/cloning (e.g., MIFARE Classic Crypto-1 Darkside/Nested attacks) is strictly prohibited.**
3. **Automotive Safety Honesty (`auto-diag` & 3D Sim Cockpit):** Explicitly scoped to **research prototypes, offline/HIL simulation, diagnostics, and non-safety-critical infotainment cockpits** — **never** claimed as a substitute for **ISO 26262 ASIL-D** certified production drive-by-wire systems.
4. **Copyright & Scope Honesty:** No proprietary/commercial game ROMs or BIOS images in `lin-emu` (open-source/public-domain test ROMs only); no fake WebView wrappers claiming to be a pure-Lin browser engine; never touch upstream `lin/` compiler source from community package PRs (report minimal 10–30 line reproducers as Issues to `linlang-dev/lin`).

---

## 6 Hard Acceptance Criteria & 14-Day Claim Policy

### How to Claim or Propose Something New

1. Open an issue via [**Claim Roadmap / Propose Idea**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) — choose either **"Claim an existing Roadmap item"** or **"Propose a brand-new library or industry scenario"**.
2. Link your repository URL once you begin. **14-Day Auto-Release Rule:** Claims inactive for **14 days** without visible commits or progress updates may be automatically reopened so other contributors can step in.
3. Publish finished libraries to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) first (plain SemVer tag without `v`, e.g. `0.1.0`), then open a PR to `awesome-lin`.

### 6 Automated + Manual Acceptance Criteria

1. **Toolchain Quality Gates & Cross-Target Zero Warnings:** Passes `lin fmt --check .`, `lin check --deny-warnings --include-tests`, `lin test --no-cache --race`, and applicable cross-targets (`x86_64-linux`, `wasm32-wasi`/`wasm32-none`, `js-none`, or `--bare`) with `0` warnings.
2. **LV Layering & Pure-Lin / FFI Boundaries:** Passes `check_lv.py --strict` (zero cycles, zero upward edges); pure-Lin packages omit `pure` in `lin.toml` and have zero `std.ffi`/`@Extern`/`@Link` in non-test `src/`; `L4` FFI adapters use `dynload >=0.1.5` and provide deterministic headless `Mock*` drivers for CI.
3. **Security, Anti-Cheat & Compliance Redlines:** Passes line-by-line review of `unsafe`/`fixed`/crypto paths, `--opt none` vs `--opt size` vs `--opt speed` differential tests, adversarial boundary tests (`0/1/7/8/15/16/17B`, truncation, bombs), and all compliance redlines above.
4. **Real External Tool / Standard Vector Interop (No Fake Shells):** Protocols, storage engines, codecs, and hardware stacks must demonstrate reproducible interop with mainstream external tools or published official test vectors.
5. **Benchmarks, Bilingual Docs & Runnable Example:** Ships `@Bench` benchmarks for core hot paths, honest EN/ZH READMEs documenting capabilities and boundaries, and at least one runnable example.
6. **Hygiene & Registry Order:** UTF-8 (no BOM) + LF, zero machine-local absolute paths, zero `path =` dependencies in library `lin.toml`, plain SemVer tags, and published on `linlang-dev/packages` **before** moving to `Available` in `README.md`.

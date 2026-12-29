<div align="center">

# Lin Ecosystem Fractal Roadmap v3.0

**One Flower, One World — 6 Core Pillars Advancing in Parallel × Cross-Pillar Mutual Verification × 10 Shared Arteries × 18 Deep Design Cards**

[**Awesome Lin Index**](README.md) · [**Claim Any Item / Free Proposal**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**Package Index**](https://linlang-dev.github.io/packages/) · [**Contributing Guide**](CONTRIBUTING.md)

English | [简体中文](ROADMAP.zh-CN.md)

</div>

---

> **Core Philosophy: High Compatibility, Extensible by Design, Disciplined Scope — Never Skimp on Core Essentials, Zero Showcase-Only Shells.**
> - **Unlimited Parallel Open Claiming (No Quotas, No Artificial Timelines):** Every library, flagship upgrade, incubator entry, and design card below — plus any brand-new community proposal — is immediately open for unlimited parallel claiming.
> - **Three Objective Quality Gates (Anti-PR-Flood by Quality, Never by Quotas):**
>   1. **Registry-First (1-Line Listing PR Only):** Publish and confirm indexing on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) **before** opening a 1-line listing PR to `awesome-lin` (keeps `README.md` clean and blocks empty shells);
>   2. **Issue Claim + 5 Mandatory Hard Self-Checks (No Blind Placeholder PRs):** Open an issue via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) and confirm all 5 checks (`fmt`/`check`/`test --race` `0w`, `@Bench`, real external tool/vector interop or headless `Mock*`, LV DAG `scripts/check_lv.py`, safety & compliance redlines);
>   3. **14-Day Inactivity Auto-Release:** Claims without visible, compilable commits for **14 days** automatically reopen.

---

## Core Team Progress & Honest Baseline (Lin `0.22.0` Cycle)

- **Milestones Completed:**
  - Strict acyclic `LV` layering and performance optimization across `180+` existing community packages;
  - First wave of **10 high-leverage shared foundation libraries** (`erasure`, `storage-kit`, `loom-ui`, `gui-kit`, `lin-link`, `text-rope`, `net-pkt`, `vt100`, `media-player`, `rtsp`) and **5 reference flagship systems** (`lin-edge`, `lindb`, `lin-redis`, `lin-bastion`, `iot-media-hub`) are built and verified locally (4-profile differential + `--race` + real external tool interop), **queued for registry publication once `lin 0.22.0` releases**.
- **v3.0 Next-Wave Focus (Honest Gaps → Production-Ready):**
  - Measured ruthlessly against production benchmarks (Nginx/Caddy, RustFS/MinIO, SQLite/PostgreSQL, Redis, JumpServer/RustDesk, SRS/ZLMediaKit, excelize, Bevy/wgpu), v3.0 closes concrete remaining production gaps (real TLS/TLCP/H2/WS on `lin-edge`, live WebSocket→SSH TCP proxying on `lin-bastion`, real UDP RTP/playable HLS segments on `iot-media-hub`, styles/merges/streaming on `xlsx`, 12+ BI charts on `chart`, and real `wgpu`+`window`+`miniaudio` GPU/window/audio pipelines feeding back into the entire ecosystem).

---

## 4-Level Fractal Architecture (Level 0 → Level 3)

```mermaid
flowchart TD
    L0["Level 0: ROADMAP.md / ROADMAP.zh-CN.md (Master Mesh · 6 Pillars · 10 Arteries · Open Charter)"]
    P1["01 Pillar 1: Microservices · Cloud Native · Distributed Storage"]
    P2["02 Pillar 2: Lin-OS · RTOS · MicroVM Virtualization"]
    P3["03 Pillar 3: Industrial PLC · Energy · Marine · Auto · Smartcard"]
    P4["04 Pillar 4: AV · Live Streaming · Full GB28181 · RTC"]
    P5["05 Pillar 5: Games · 3D/Physics · GPU & Window Pipeline"]
    P6["06 Pillar 6: Office · Excel · BI Charts · Reporting"]
    P7["07 Long-Tail Incubator: 14 Essential Niche Libs + Future Verticals"]
    Cards["Level 2: roadmap/cards/*.md (18 Deep Design Cards · 3D Rival Matrix · Gate 1-7)"]
    LV["Level 3: L4 App/FFI -> L3 Protocol/Middleware -> L2 Engine/Core -> L1 Primitives"]

    L0 --> P1 & P2 & P3 & P4 & P5 & P6 & P7
    P1 & P2 & P3 & P4 & P5 & P6 & P7 --> Cards --> LV
```

---

## 6 Core Pillars Advancing Together × Cross-Pillar Mutual Verification

The 6 pillars are not silos — each pillar stress-tests and feeds real production primitives back into the others:

```mermaid
flowchart LR
    P1["Pillar 1: Microservices · Cloud · Storage"]
    P2["Pillar 2: Lin-OS · RTOS · VMM"]
    P3["Pillar 3: Industrial · Energy · Marine · Auto"]
    P4["Pillar 4: AV · Live · GB28181 · RTC"]
    P5["Pillar 5: Games · 3D · GPU & Window"]
    P6["Pillar 6: Office · BI · Reporting"]

    P1 <-->|"MicroVM sandboxes for lin-edge/lin-fn; lin-vmm reuses net-pkt/storage-kit"| P2
    P2 <-->|"Shared --bare kernel/fs-bare/net-bare/mcu-hal verified on QEMU & MCU"| P3
    P3 <-->|"Modbus/OPC-UA alarms trigger GB28181 snapshots; smart-mqtt/tsdb-ring"| P4
    P5 -->|"Real wgpu/window/miniaudio/TrueType feeds desktop media player"| P4
    P5 -->|"GPU+OS Window+IME+Typography feeds gui-kit desktop Office"| P6
    P6 -->|"loom-ui+chart+svg+icons+xlsx/pdf reporting feeds all admin consoles"| P1
    P6 -->|"SCADA/Energy/Security daily reports & dashboards"| P3
    P4 <-->|"lin-edge CDN delivery + lin-s3 recordings + lin-redis danmaku"| P1
```

### Cross-Pillar Synergy Matrix

| Pillar | Core Focus | Cross-Pillar Mutual Verification |
| :--- | :--- | :--- |
| **[01 Microservices · Cloud · Storage](roadmap/01-microservices-cloud.md)** | Clarifies Edge LB (`lin-edge`) vs. Client LB (`service-kit`+`grpc`), unified `nacos`/`etcd` discovery, **new RustFS/MinIO-class `lin-s3` (with `loom-ui` Web Console)**, v0.2 upgrades for `lin-edge`/`lindb`/`lin-redis`/`lin-bastion`, `otel`+2FA/Passkey+`cbor`, `quic`/HTTP3 | Supplies gateway, S3 storage, DB, cache, and auth to Pillars 4/5/6; adopts Pillar 2 `lin-vmm` sandboxes and Pillar 6 charts/Excel exports |
| **[02 Lin-OS · RTOS · Virtualization](roadmap/02-lin-os-virtualization.md)** | `lin-os` bare-metal microkernel, `lin-rtos` hard-RT kernel, `fs-bare`/`net-bare` zero-heap cores, Firecracker-class `lin-vmm` (`vmm-kvm`/`vmm-hvf`), `lin-ctr` | Stress-tests `virtio-blk/net` with Pillar 1 `lindb`/`lin-redis`/`lin-fn`; shares `--bare` `@NoGC` firmware stack with Pillar 3 |
| **[03 Industrial · Energy · Marine · Auto](roadmap/03-industrial-iot-edge.md)** | Deepens `modbus`/`can`/`smart-mqtt`/`tsdb-ring`/`mcu-hal`; builds `opcua`, `s7-plc`, `iec-power`, `nmea`, `auto-diag`, `smartcard`+`pcsc`, `serial`, `ble` | Sensor alarms trigger Pillar 4 GB28181 clips; telemetry archives to Pillar 1 `lin-s3` & exports via Pillar 6; runs on Pillar 2 `--bare` RTOS |
| **[04 AV · Live · GB28181 · RTC](roadmap/04-av-live-rtc.md)** | `iot-media-hub` v0.2 (real UDP RTP/RTCP + playable HLS `.ts`/fMP4), full **`gb28181`** (MPEG-PS + SIP + GB 35114), `webrtc-lite`, `hwcodec`, tri-platform `media-player` | Consumes Pillar 5 `wgpu`+`window`+`miniaudio` for real desktop playback; uses Pillar 1 `lin-edge` CDN + `lin-s3` storage + `lin-redis` danmaku |
| **[05 Games · 3D · GPU & Window Pipeline](roadmap/05-games-3d-creative.md)** | Completes **`window` + `wgpu` + `miniaudio` + `GfxSurface` unified GPU/window/IME/audio stack**, upgrades `render3d`/`physics2d/3d`/`tilemap`/`godot`, 5 playable Showcases & `--hot-update` | **Graphics Heart of the Ecosystem:** feeds real GPU + OS windows + IME + lock-free audio to Pillar 4 players and Pillar 6 desktop Office; assets/patches deploy via Pillar 1 `lin-s3`+`lin-edge` |
| **[06 Office · BI · Reporting](roadmap/06-office-bi-workspace.md)** | `xlsx` v0.2 (styles/merges/formulas/1M-row streaming), `chart` (12+ BI charts), new `svg`, `icons`, `report`, `docx`, `pptx`, `crdt`, `diagram-kit`, `ime-core` | Provides unified `DataFrame → Report → XLSX/PDF/HTML/SVG` exports & icon dashboards to all 6 pillars; desktop shell runs on Pillar 5 GPU windowing |

---

## 10 Cross-Pillar Shared Arteries

Zero wheel reinvention — every new package and flagship builds upon 10 strictly layered (`L1 → L4`) shared arteries:

| # | Shared Artery | Core Packages | LV Layer | Primary Contract & Responsibility |
| :-: | :--- | :--- | :---: | :--- |
| 1 | **Microservice Governance** | `service-kit` + `resilience` + `config` | L1/L2/L3 | 5 orthogonal Traits (`Registry`/`LoadBalancer`/`Middleware`/`Codec`/`HealthProbe`) unifying Edge & Client LB |
| 2 | **Transport & Cryptography** | `smart-socket` ↔ `tls` / `tlcp` ↔ `grpc` / `ws` / `quic` | L2 | Native TLS 1.3 + GM/T TLCP dual-compliance channels (eliminating external `curl` subprocess wrappers) |
| 3 | **Persistence & Erasure Coding** | `storage-kit` + `erasure` + `raft` | L1/L2 | `PageIo` + CRC32C WAL + LRU `PageCache` + SIMD RS bit-rot self-healing + Sans-IO Raft |
| 4 | **Zero-Trust Auth & Observability** | `otel` + `prometheus` + `auth-extra` + `jwt` + `oauth2` + `webauthn` + `cbor` | L1/L3 | W3C TraceContext, OTLP/gRPC+HTTP, 2FA/Passkey identity, standalone RFC 8949 `cbor` |
| 5 | **Web/Desktop UI & Charts** | `loom-ui` + `gui-kit` + `svg` + `icons` + `chart` | L2/L3 | Lin Cyan dual-theme Web Consoles (`lin-s3`/`lin-edge`/`lin-bastion`/`iot-media-hub`) + 12+ BI chart types |
| 6 | **Packet & Loss-Resilient Tunnel** | `net-pkt` + `lin-link` + `smux` + `rudp` | L2/L3 | Zero-copy L2–L4 packets (for OS/VMM) + X25519/RS-FEC 15% packet-loss recovery mux |
| 7 | **Native GPU / Window / Audio** | `window` + `wgpu` + `miniaudio` + `font` + `text` | L2/L4 | Led by Pillar 5 (`GfxSurface` + native IME + lock-free audio ring) feeding back into Pillars 4 & 6 |
| 8 | **Time-Series & Messaging** | `tsdb-ring` + `smart-mqtt` + `nats` + `kafka` | L3 | `@NoGC` edge time-series compression + single-binary MQTT broker + cloud event streaming |
| 9 | **Data & Business Reporting** | `dataframe` + `xlsx` + `pdf-gen` + `report` + `barcode` | L2/L3 | Unified `DataFrame → Report → XLSX/PDF/HTML/SVG` pipeline with constant-memory 1M-row streaming |
| 10 | **Bare-Metal & Safe Primitives** | `bytes` + `encoding` + `zstd-pure`/`lz4`/`gzip` + `gm` + `mcu-hal` | L1/L3 | Zero-FFI deterministic foundations spanning native, `wasm32`, `js-none`, mobile 3-target, and `--bare` |

---

## Open Extension Charter (Zero-Breakage Pillar 7 / 8 / N Growth)

1. **Strict Acyclic LV Layering (`scripts/check_lv.py --strict`):** `L4 (App/FFI/Flagship) → L3 (Protocol/Middleware) → L2 (Engine/Core) → L1 (Primitives) → std/core`. Cross-layer extensions MUST inject upward via DIP Traits (`PageIo`, `VideoCodec`, `Registry`, `GfxSurface`, `CardTransport`, `ByteStreamPort`, `HypervisorBackend`).
2. **Three-Question Admission for New Pillars:** Any proposed new pillar documents: (1) which `>=3` shared arteries it reuses; (2) which existing pillars it cross-validates; and (3) explicit non-goals plus real external-tool Gate 1–7 acceptance checks.
3. **Long-Tail Incubator:** High-leverage niche primitives (14 production essentials like `cbor`, `magic-mime`, `validator`, `migrate`, `job-queue`, `casbin`, `webhook`, `pinyin`) and future verticals live in [07-longtail-incubator.md](roadmap/07-longtail-incubator.md), open for immediate community claiming and promotion.

---

## Complete Fractal Navigation Index (7 Domain Volumes + 18 Deep Design Cards)

> *Note: The detailed Level 1 domain volumes and Level 2 design cards under `roadmap/` are currently maintained in Chinese with bilingual technical terms, code contracts, and benchmark tables; community English translations are welcome!*

### Level 1 — 6 Core Pillars & Long-Tail Incubator (7 Volumes)

| # | Domain Volume | Scope |
| :---: | :--- | :--- |
| `01` | [roadmap/01-microservices-cloud.md](roadmap/01-microservices-cloud.md) | Pillar 1: `service-kit`, `lin-s3`, `lin-edge`/`lindb`/`lin-redis`/`lin-bastion` v0.2, `nacos`/`etcd`/`grpc`/`otel`/`quic` |
| `02` | [roadmap/02-lin-os-virtualization.md](roadmap/02-lin-os-virtualization.md) | Pillar 2: `lin-os` microkernel, `lin-rtos`, `fs-bare`/`net-bare`, `lin-vmm` (`vmm-kvm`/`vmm-hvf`), `lin-ctr` |
| `03` | [roadmap/03-industrial-iot-edge.md](roadmap/03-industrial-iot-edge.md) | Pillar 3: Industrial PLC (`modbus`/`opcua`/`s7-plc`), Energy (`iec-power`), Marine (`nmea`), Auto (`can`/`auto-diag`), Smartcard (`smartcard`/`pcsc`) |
| `04` | [roadmap/04-av-live-rtc.md](roadmap/04-av-live-rtc.md) | Pillar 4: `iot-media-hub` v0.2, full `gb28181`, `rtsp`, `webrtc-lite`, `hwcodec`, tri-platform `media-player` |
| `05` | [roadmap/05-games-3d-creative.md](roadmap/05-games-3d-creative.md) | Pillar 5: `window`+`wgpu`+`miniaudio` GPU pipeline, `render3d`/`physics2d/3d`/`tilemap`/`godot`, 5 playable Showcases & `--hot-update` |
| `06` | [roadmap/06-office-bi-workspace.md](roadmap/06-office-bi-workspace.md) | Pillar 6: `xlsx` v0.2, `chart` 12+ BI charts, `svg`/`icons`/`report`, `pdf`/`pdf-gen`, `docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` |
| `07` | [roadmap/07-longtail-incubator.md](roadmap/07-longtail-incubator.md) | Long-Tail Incubator: 14 essential niche libraries (`cbor`/`magic-mime`/`validator`/`migrate`/`job-queue`/`webhook`, etc.) + future verticals |

### Level 2 — 19 Single-Library / System Deep Design Cards (6-Section Standard: 3D Rival Matrix · Non-Goals · LV Tree · Cross-Pillar Loop · Gate 1–7)

| # | Design Card | Pillar | Upgrade / Build Objective |
| :-: | :--- | :---: | :--- |
| 01 | [service-kit-and-lb.md](roadmap/cards/service-kit-and-lb.md) | Pillar 1 | New `L2` microservice governance skeleton (5 Traits + P2C/EWMA unified Edge & Client LB) |
| 02 | [grpc-smart-socket-and-nacos.md](roadmap/cards/grpc-smart-socket-and-nacos.md) | Pillar 1 | Native TLS/TLCP in `smart-socket`, full-duplex `BidiStream` in `grpc`, Nacos 2.x gRPC 9848 push |
| 03 | [lin-s3-rustfs-minio.md](roadmap/cards/lin-s3-rustfs-minio.md) | Pillar 1 | New RustFS/MinIO-class `lin-s3` (Multipart + `erasure` bit-rot self-heal + `loom-ui` Console + IAM/Webhook) |
| 04 | [lin-edge-v02.md](roadmap/cards/lin-edge-v02.md) | Pillar 1 | `lin-edge` v0.2: real TLS 1.3 / TLCP termination + HTTP/2 + WebSocket proxy + zero-buffer streaming |
| 05 | [lindb-and-lin-redis-v02.md](roadmap/cards/lindb-and-lin-redis-v02.md) | Pillar 1 | `lindb` (PG TLS/ALTER/FK/Window/CTE/Group Commit) + `lin-redis` (TLS/Replication `PSYNC`/Streams/Blocking) |
| 06 | [lin-bastion-v02.md](roadmap/cards/lin-bastion-v02.md) | Pillar 1 | `lin-bastion` v0.2: real HTTPS + WebSocket↔target SSH TCP proxy + SFTP + real desktop capture/input |
| 07 | [auth-otel-cbor-stack.md](roadmap/cards/auth-otel-cbor-stack.md) | Pillar 1 / All | Standalone L1 `cbor` unblocking `webauthn`, `otel` OTLP/gRPC + Logs, `jwt` RS256/ES256 signing |
| 08 | [lin-os-rtos-and-vmm.md](roadmap/cards/lin-os-rtos-and-vmm.md) | Pillar 2 | `lin-os` + `lin-rtos` + `fs-bare`/`net-bare` + `lin-vmm` (`vmm-kvm`/`vmm-hvf`) + `lin-ctr` |
| 09 | [quic-and-http3.md](roadmap/cards/quic-and-http3.md) | Pillar 1 / 4 | Pure-Lin RFC 9000–9114 `quic` + HTTP/3 (QPACK + connection migration + HOL-free streams) |
| 10 | [game-gpu-window-stack.md](roadmap/cards/game-gpu-window-stack.md) | Pillar 5 → 4/6 | `wgpu` + `window` (IME/clipboard) + `miniaudio` + `GfxSurface` feeding players & desktop Office |
| 11 | [gb28181-full-stack.md](roadmap/cards/gb28181-full-stack.md) | Pillar 4 / 3 | Full `gb28181` (MPEG-PS + UDP/TCP SIP + PTZ/playback + GB 35114 SM-crypto auth) |
| 12 | [iot-media-hub-v02-and-webrtc.md](roadmap/cards/iot-media-hub-v02-and-webrtc.md) | Pillar 4 | `iot-media-hub` v0.2 (real UDP RTP/RTCP + playable HLS `.ts`/fMP4 + `webrtc-lite` + hardware codec) |
| 13 | [industrial-protocols-stack.md](roadmap/cards/industrial-protocols-stack.md) | Pillar 3 | `opcua`/`s7-plc`/`iec-power`/`nmea`/`auto-diag`/`smartcard`/`pcsc` + deeper `modbus`/`can`/`smart-mqtt` |
| 14 | [xlsx-v02-enterprise.md](roadmap/cards/xlsx-v02-enterprise.md) | Pillar 6 | `xlsx` v0.2 vs `excelize`/EasyExcel: `styles.xml` + `mergeCells` + formulas + 1M-row streaming |
| 15 | [chart-svg-icons-report.md](roadmap/cards/chart-svg-icons-report.md) | Pillar 6 | `chart` 12+ BI charts + `svg`/`icons`/`report` unified reporting + `pdf`/`pdf-gen` font subsetting & crypto |
| 16 | [office-docx-pptx-crdt-diagram.md](roadmap/cards/office-docx-pptx-crdt-diagram.md) | Pillar 6 | `docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` + GPU-accelerated `gui-kit` → open-source WPS/Office |
| 17 | [middleware-b-to-a-batch.md](roadmap/cards/middleware-b-to-a-batch.md) | Pillar 1 / All | Batch middleware upgrades: `kafka`/`mongo`/`k8s`/`s3`/`llm` (native TLS, zero `curl`)/`agent`/`git`/`db`/`orm` |
| 18 | [c-tier-clearance-and-l1-b-upgrade.md](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md) | All Wave 0 | Clear weak packages (`sysinfo`/`ansi`/`ffmpeg`, etc.) + L1 upgrades (`zip` ZIP64, `csv`/`uuid`/`semver`/`ulid`) |
| 19 | [lin-on-rails-framework.md](roadmap/cards/lin-on-rails-framework.md) | Pillar 1 / All | New `lin-rails` full-stack framework (vertical slices + `@Embed` rolling migrations + dual views + `starter`/`pro`/`gov-pqc`) |

---

## Mandatory Compliance & Safety Redlines (Zero-Tolerance)

1. **Memory & Crypto Safety:** Overflow-safe subtraction bounds (`end - pos >= N`) in all `unsafe`/pointer/SIMD paths; strict anti-bomb and path-traversal guards in all parsers/decompressors; constant-time crypto without secret-indexed tables, `Zeroize()`, Fail-Closed `known_hosts`, and zero plaintext KMS root keys.
2. **Smartcard / NFC / RFID Compliance (`smartcard`/`pcsc`):** Authorized public standards only (ISO 7816, NDEF, EMV public directories, PBOC/JT/T 978, PIV/OpenPGP/FIDO2 CTAP2). **Unauthorized cracking, key brute-forcing, sniffing, or copy-protection cloning (e.g. Crypto-1 Darkside/Nested) is strictly banned.**
3. **Automotive & FinTech Honesty (`auto-diag` / `orderbook` / `ledger`):** Automotive stacks are strictly research/diagnostics/simulation — **never ISO 26262 ASIL-D certified drive-by-wire**; financial stacks are technical clearing/matching cores — **never licensed payment rails**.
4. **Copyright & Honest Platform Support:** Zero commercial ROMs/BIOS in emulators; zero fake WebView wrappers; unsupported OS platforms must return explicit `.Unsupported` errors rather than silent zeros.

---

## 6 Hard Acceptance Criteria (Gate 1–7) & Claiming Workflow

1. **Toolchain 3-Piece + Cross-Target `0w`:** `lin fmt --check .`, `lin check --deny-warnings --include-tests`, `lin test --no-cache` (`--opt none/size/speed` + `--race`), and applicable cross-targets (`x86_64-linux`/`wasm32-wasi`/`js-none`/`--bare`) all `0` warnings.
2. **LV Layering & Pure-Lin Boundaries:** Passes `scripts/check_lv.py --strict`; pure-Lin packages omit `pure` in `lin.toml` and have zero FFI in non-test `src/`; `L4` FFI adapters build on `dynload >=0.1.5` with headless `Mock*` drivers.
3. **Security & Adversarial Tests:** Covers `0/1/7/8/15/16/17B`, truncation, malformed frames, anti-bomb caps, and `--race` concurrency, adhering to all compliance redlines.
4. **Real External Tool or Published Vector Interop:** Reproducible 1-minute interop with mainstream external clients/tools (`curl`, `psql`, `redis-cli`, `aws-cli`, `ffmpeg`, `LibreOffice`, `QEMU`) or official RFC/ISO test vectors.
5. **Benchmarks & Bilingual Docs:** Reproducible `@Bench` hot-path suites, honest EN/ZH READMEs documenting non-goals, and runnable examples.
6. **Hygiene & Registry Order:** UTF-8 (no BOM) + LF, zero local absolute paths, zero `path =` in library `lin.toml`, plain SemVer tags (no `v`), published on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) **before** opening a 1-line `awesome-lin` listing PR.

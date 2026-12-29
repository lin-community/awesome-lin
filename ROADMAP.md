<div align="center">

# Lin Ecosystem Fractal Roadmap v3.0

**One Flower, One World — 6 Core Pillars Advancing in Parallel × Cross-Pillar Mutual Verification × 10 Shared Arteries × 19 Deep Design Cards**

[**Awesome Lin Index**](README.md) · [**Claim Any Item / Free Proposal**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**Package Index**](https://linlang-dev.github.io/packages/) · [**Contributing Guide**](CONTRIBUTING.md)

English | [简体中文](ROADMAP.zh-CN.md)

</div>

---

> **Core Philosophy: High Compatibility, Extensible by Design, Disciplined Scope — Never Skimp on Core Essentials, Zero Showcase-Only Shells.**
> - **Unlimited Parallel Open Claiming (No Quotas, No Artificial Timelines):** Every open library, Stage 2 hardening target, incubator entry, and design card below — plus any brand-new community proposal — is immediately open for unlimited parallel claiming.
> - **Three Objective Quality Gates (Anti-PR-Flood by Quality, Never by Quotas):**
>   1. **Registry-First (1-Line Listing PR Only):** Publish and confirm indexing on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) **before** opening a 1-line listing PR to `awesome-lin` (keeps `README.md` clean and blocks empty shells);
>   2. **Issue Claim + 5 Mandatory Hard Self-Checks (No Blind Placeholder PRs):** Open an issue via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) and confirm all 5 checks (`fmt`/`check`/`test --race` `0w`, `@Bench`, real external tool/vector interop or headless `Mock*`, LV DAG `scripts/check_lv.py`, safety & compliance redlines);
>   3. **14-Day Inactivity Auto-Release:** Claims without visible, compilable commits for **14 days** automatically reopen.

---

## Current Progress Snapshot (`2026-12-29` · Lin `0.22.0` Pre-Release Cycle)

> **Status Legend:**
> - `✅ Local A (pending 0.22.0 GA)` — Implemented, 4-profile + `--race` + cross-target `0w` verified locally against `lin 0.22.0-dev`; queued for publication after `0.22.0` GA.
> - `🚧 Stage 2 → S` — Hardening in progress: load/soak testing, fault injection, real GPU/upstream binary checks, and Gate 7 cross-implementation interop.
> - `🌱 Open to Claim` — Not yet built; open for immediate community claiming via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml).

### Stage 1 (`All-to-A`): Locally Completed (`217/220` Active Repos)

- **Maturity Baseline (`220` active repos across L1–L4, Showcases, Flagships & Campaign 4):** **`38 S` + `179 A` = `217/220`**, **`0` fixable `C`**, **`0` remaining `B`** across audited tiers.
- **Release Graph & CI Hygiene:** `199` libraries arranged in `4` release waves with **`0` dependency cycles**; `203` repos pass local LV layering checks; `167` repos (`168` workflow files) upgraded to stable CI.
- **Only 3 Non-Active-Fix Repos Pending `0.22.0` GA:** `msgpack` and `protobuf` (both blocked by upstream compiler bugs already fixed on upstream `main`, awaiting `beta.4`/GA re-verification) plus `lin-pkg-template` (empty repository template).
- **Newly Completed Local Deliverables (Queued for `Lin 0.22.0` GA Publication):**
  - **`tram` v0.2.0 (`L4`, 6-layer acyclic DAG):** 5-layer hardened `/_install` setup wizard (HMAC-signed `install.lock` permanent 404 fuse), zero-CDN `/_docs` interactive docs, OpenAPI 3.1 `components.schemas`, `tram docs gen [--check]`, `TRAM001–TRAM010` static guardrails, `starter` / `pro` (11 adapters) / `gov-pqc` presets; CLI `1.64 MiB`, demo `5.17 MiB`, `10x` cross-target `check --deny-warnings` `0w`, `pro,gov-pqc 30/30` (3 opt profiles), `starter 21/21 ×4`.
  - **`lin-s3` v0.2.0 (`L4`, RustFS/MinIO-class):** S3 core + Multipart + RS(`4+2`) erasure bit-rot auto-heal + WORM + TOTP anti-replay + AES-256-GCM encrypted `iam.wal` + `loom-ui` Web Console; `5.57 MiB` stripped binary, `7/7 ×4`, HTTP `/healthz` `85.9k req/s`, OpenSSL 3 TLS 1.3 mTLS verified.
  - **`service-kit` v0.1.0 (`L2`, new):** Zero-cycle microservice chassis (4-layer config, LIFO drain, Nacos/etcd/Memory discovery + LB, non-idempotent zero-retry resilience caller, Prometheus Golden Signals + OTel W3C `traceparent`, mandatory `X25519MLKEM768` TLS 1.3 mTLS policy); `5/5 ×4`.
  - **5 Flagships v0.2.0 (all modularized into acyclic DAGs):**
    - `lin-edge` (`3.8 MiB`, `13/13 ×4`, `/healthz` `50.3k req/s`, CLI TLS 1.3/mTLS fail-closed flags, WS/gRPC 5B/streaming 2 MiB proxy, Nacos/etcd, OTel);
    - `lindb` (`4.13 MiB`, `10/10 ×4`, PG Wire v3.0 TLS 1.3/mTLS + SCRAM-SHA-256, composite indexes, `ALTER TABLE` WAL recovery, FK, subqueries, live `SIGKILL` recovery);
    - `lin-redis` (`3.33 MiB`, `8/8 ×4`, Streams + WaiterHub blocking ops + TLS 1.3/mTLS + `PSYNC` master-replica, `457.9k SET / 574.7k GET ops/s`, `SIGKILL` RDB+AOF+Stream recovery);
    - `lin-bastion` (`5.5 MiB`, `12/12 ×4`, HTTPS TLS 1.3 mTLS, Passkey WebAuthn + TOTP, live SSH/WS→SSH-2 TCP proxy, SSRF hardening, host seed zeroization);
    - `iot-media-hub` (`4.0 MiB`, `15/15 ×4`, 6 concurrent listeners, `22.4k req/s` HLS `.m3u8`, valid 188B MPEG-TS, GB/T 28181 PS/SIP Digest replay guard, TLS 1.3 mTLS HTTPS/RTMPS).
  - **5-Process Fullstack Live E2E (`lin-edge` + `tram` + `lindb` + `lin-redis` + `lin-s3`):** Total stripped binaries **`21.69 MiB`**, total idle RSS **`38.70 MiB`**, post-E2E RSS **`55.59 MiB`**, all checks passed with zero leftover processes/ports.
  - **Campaign 4 — `10/10` New Pure-Lin Libraries:** `pinyin`, `i18n`, `svg` (XSS/SSRF hardened), `icons` (208 original 24×24 `.rodata` icons), `report` (4 renderers), `quic` (QUIC v1 + H3 + QPACK), `webrtc-lite` (ICE-Lite/DTLS/SRTP/WHIP/WHEP), `policy-auth` (RBAC/ABAC/ReBAC + Casbin), `webhook` (Standard Webhooks 1.0 + SSRF fail-closed), `job-queue` (Memory/Redis/SQL DIP + DLQ + cron).
  - **`12` Modularized Acyclic-DAG Apps/Flagships (`0` cycles):** `tram`, `lin-s3`, `lin-edge`, `lindb`, `lin-redis`, `lin-bastion`, `iot-media-hub`, plus 5 showcases (`ops-tui`, `grove-pulse`, `local-ai-desk`, `api-gateway-example`, `secure-core-multiplatform`).
  - **L4 FFI `7/7` Clearance:** `ffmpeg` (`C → A`, 12-symbol auditable C shim), `gfx-ffi` (76 Vulkan 1.3 refs), `window` (+16-sym Wayland client with X11 fallback), `raylib` (273 syms), `sdl3` (169 syms), `dialogs` (tinyfd + tray + zero-DLL fallbacks), `godot` (17 Godot 4 classes + `extension_api.json` codegen). Verified via headless `Mock*` drivers and strict `clang -O2 -Wall -Wextra -Werror` native C ABI shims; `raylib` and `sdl3` await `dynload 0.1.5` publication before release.
  - **Foundations, Middlewares & Bridges:** `db` (thread-safe `ConnectionPool`), `migrate` (`@Embed` rolling engine, `ROLL001–ROLL006`), `cbor` (RFC 8949), `webauthn` (migrated off `msgpack` to `cbor`), `magic-mime` (29-format `@NoGC` sniffer), `bridge-core` + `ios`/`android`/`ohos`-bridge, `gui-kit`/`media-player`/`gui`/`video`/`media`, `wasm32-wasi` upgrades (`cache`, `resilience`, `prometheus`, `grove`), Campaign 1 L1/L3 upgrades (`ansi`, `semver`, `ulid`, `sysinfo`, `zip`, `csv`, `search`, `tilemap`, `cmdkit`, `memcached`, `graphql`, `aws`, `coap`, `imap`, `cdp`, `uuid`, `mongo`, `kafka`, `k8s`, `git`, `repl`, `fsnotify`, `llm` [native TLS, zero `curl`], `s3`, `xlsx`, `chart`, `tui`, `pdf`, `orm`, `nacos`, `clickhouse`, `tls` `A→S`, `agent`), plus 4 retired package redirect banners (`crypto`, `hmac`, `prop-test`, `web-api`).

### Stage 2 (`A → S` Production Hardening & Gate 7 Cross-Implementation Interop)

| Workstream | Current State | Honest `A → S` Gaps to Close |
| :--- | :--- | :--- |
| **`0.22.0` GA Re-Verify & Publication** | `🚧 Stage 2 → S` | Re-run full suites on `lin 0.22.0` GA; unfreeze `msgpack` and `protobuf` after upstream fixes land; publish `dynload 0.1.5` prior to `raylib`/`sdl3`; publish 4-wave release graph in DAG order. |
| **Gate 7 External Binary Interop** | `🚧 Stage 2 → S` | External `curl --http3-only` / `quic-go` for `quic`; browser WHIP/WHEP for `webrtc-lite`; real `psql`/`redis-cli`/`aws-cli`/Nacos/etcd/Kafka/Mongo containers against live binaries; live `S3TlcpServer` / `EdgeTlcpServer` / `lin-bastion` SM2 dual-cert loops; `tsc --noEmit` on generated `tram` TS SDK. |
| **Real GPU / Window / Upstream FFI Testing** | `🚧 Stage 2 → S` | Attach real upstream FFmpeg, Vulkan/Metal GPU (`wgpu` + `window` + `miniaudio`), Raylib, SDL3, Godot 4, Wayland/Win32 hosts beyond headless C ABI shims; resolve AAPCS64 >8-float spill cases on `raylib` (`DrawTexturePro`/`DrawModelEx`) once compiler fix lands. |
| **Flagship v0.3 Hardening & Soak** | `🚧 Stage 2 → S` | Inter-node TLS for `lin-redis` `PSYNC`; HTTP `/metrics` listener & CTE/window functions on `lindb`; HTTP/2 multiplexing on `lin-edge` gRPC proxy; persistent console sessions on `lin-s3`; full async duplex WS→SSH relay on `lin-bastion`; `std.os` graceful `SIGTERM` signal hooks once upstream lands. |

### Open for Community Claim (`🌱 Open to Claim`)

These domains are **not yet built** and are immediately open for parallel claiming via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml):

| Pillar / Area | Open Packages & Systems | Notes |
| :--- | :--- | :--- |
| **Pillar 2 — OS / RTOS / VMM** | `lin-os`, `lin-rtos`, `fs-bare`, `net-bare`, `lin-vmm`, `vmm-kvm`, `vmm-hvf`, `lin-ctr` | Start with `--bare` `@NoGC` `fs-bare` and `net-bare` foundations before QEMU/KVM/HVF boot tests. |
| **Pillar 3 — Industrial / Energy / Auto / Card** | `opcua`, `s7-plc`, `iec-power`, `nmea`, `auto-diag`, `smartcard`, `pcsc`, `serial`, `ble` | Strictly follow ISO 26262 non-ASIL-D and authorized-only smartcard redlines. |
| **Pillar 4 — Full GB28181 & Hardware Codec** | Full standalone `gb28181` (SIP + MPEG-PS + PTZ + GB 35114), `hwcodec` (VideoToolbox/VAAPI/MediaCodec) | `iot-media-hub` v0.2 already includes baseline PS/SIP Digest replay guard; full state machine is open. |
| **Pillar 6 — Collaborative Office & Docs** | `docx`, `pptx`, `crdt`, `diagram-kit`, `ime-core` | Reuse `zip`, `xml`, `text-rope`, `svg`, `icons`, `gui-kit`. |
| **Long-Tail Essentials & Verticals** | `html-sanitize`, `ua-parser`, `validator`, `captcha`, `feature-flag`, `ldap`/`saml`, plus 7 long-term vertical incubators (`workflow`, `orderbook`, `arrow`, `lin-mail`, `lin-drive`, `lin-emu`, `pcap`/`mdns`, etc.) | Note: `cbor`, `migrate`, `magic-mime`, `i18n`, `pinyin`, `policy-auth`, `job-queue`, `webhook` are **already built locally (A)**. |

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
    P7["07 Long-Tail Incubator: 14 Essential Niche Libs (8 Local A · 6 Open) + 7 Verticals"]
    Cards["Level 2: roadmap/cards/*.md (19 Deep Design Cards · 3D Rival Matrix · Gate 1-7)"]
    LV["Level 3: L4 App/FFI -> L3 Protocol/Middleware -> L2 Engine/Core -> L1 Primitives"]

    L0 --> P1 & P2 & P3 & P4 & P5 & P6 & P7
    P1 & P2 & P3 & P4 & P5 & P6 & P7 --> Cards --> LV
```

---

## 6 Core Pillars Advancing Together × Cross-Pillar Mutual Verification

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

| Pillar | Status (`2026-12-29`) | Core Focus & Cross-Pillar Mutual Verification |
| :--- | :---: | :--- |
| **[01 Microservices · Cloud · Storage](roadmap/01-microservices-cloud.md)** | `✅ Local A · 🚧 Stage 2 → S` | `tram` v0.2.0, `lin-s3` v0.2.0, `service-kit` v0.1.0, `lin-edge`/`lindb`/`lin-redis`/`lin-bastion` v0.2.0, `quic`, `policy-auth`, `webhook`, `job-queue`, `cbor`/`webauthn`/`migrate`/`magic-mime`, Campaign 1 middlewares all locally verified. Stage 2: Gate 7 live container interop & v0.3 TLS/H2 hardening. |
| **[02 Lin-OS · RTOS · Virtualization](roadmap/02-lin-os-virtualization.md)** | `🌱 Open to Claim` | `lin-os` bare-metal microkernel, `lin-rtos` hard-RT kernel, `fs-bare`/`net-bare` zero-heap cores, Firecracker-class `lin-vmm` (`vmm-kvm`/`vmm-hvf`), `lin-ctr`. All components open for claiming. |
| **[03 Industrial · Energy · Marine · Auto](roadmap/03-industrial-iot-edge.md)** | `✅ Core A · 🌱 New Protocols Open` | Existing `tsdb-ring`/`modbus`/`can`/`smart-mqtt`/`mqtt`/`mcu-hal`/`coap` upgraded locally; `opcua`, `s7-plc`, `iec-power`, `nmea`, `auto-diag`, `smartcard`+`pcsc`, `serial`, `ble` remain open for claiming. |
| **[04 AV · Live · GB28181 · RTC](roadmap/04-av-live-rtc.md)** | `✅ Local A · 🚧 Stage 2 → S · 🌱 GB28181 Open` | `iot-media-hub` v0.2.0, `webrtc-lite`, `ffmpeg` (`C→A`), `media`, `video`, `media-player` all locally verified; Stage 2: browser WHIP/WHEP & real FFmpeg/GPU interop; standalone full `gb28181` & `hwcodec` open for claiming. |
| **[05 Games · 3D · GPU & Window Pipeline](roadmap/05-games-3d-creative.md)** | `✅ Local A · 🚧 Stage 2 → S` | L4 FFI `7/7` cleared (`gfx-ffi`, `window`+Wayland, `raylib`, `sdl3`, `dialogs`, `godot`, `ffmpeg`), `gui-kit`/`gui`/`tilemap` at A, 7 showcases verified; Stage 2: live GPU/Metal/Vulkan/upstream binary E2E & `wgpu`+`miniaudio` integration. |
| **[06 Office · BI · Reporting](roadmap/06-office-bi-workspace.md)** | `✅ Core A · 🌱 Collab Open` | `xlsx`, `chart`, `svg`, `icons`, `report`, `pdf`, `pdf-gen`, `pinyin`, `i18n`, `zip`, `csv` all locally verified; `docx`, `pptx`, `crdt`, `diagram-kit`, `ime-core` open for claiming. |

---

## 10 Cross-Pillar Shared Arteries

| # | Shared Artery | Core Packages | LV Layer | Status |
| :-: | :--- | :--- | :---: | :---: |
| 1 | **Microservice Governance** | `service-kit` + `resilience` + `config` | L1/L2/L3 | `✅ Local A` |
| 2 | **Transport & Cryptography** | `smart-socket` ↔ `tls` / `tlcp` ↔ `grpc` / `ws` / `quic` | L2 | `✅ Local A / S` |
| 3 | **Persistence & Erasure Coding** | `storage-kit` + `erasure` + `raft` | L1/L2 | `✅ Local A / S` |
| 4 | **Zero-Trust Auth & Observability** | `otel` + `prometheus` + `auth-extra` + `jwt` + `oauth2` + `webauthn` + `cbor` + `policy-auth` | L1/L3 | `✅ Local A / S` |
| 5 | **Web/Desktop UI & Charts** | `loom-ui` + `gui-kit` + `svg` + `icons` + `chart` | L2/L3 | `✅ Local A` |
| 6 | **Packet & Loss-Resilient Tunnel** | `net-pkt` + `lin-link` + `smux` + `rudp` | L2/L3 | `✅ Local A / S` |
| 7 | **Native GPU / Window / Audio** | `window` + `wgpu` + `miniaudio` + `font` + `text` + `gfx-ffi` | L2/L4 | `🚧 Stage 2 → S` |
| 8 | **Time-Series & Messaging** | `tsdb-ring` + `smart-mqtt` + `nats` + `kafka` | L3 | `✅ Local A / S` |
| 9 | **Data & Business Reporting** | `dataframe` + `xlsx` + `pdf-gen` + `report` + `barcode` | L2/L3 | `✅ Local A / S` |
| 10 | **Bare-Metal & Safe Primitives** | `bytes` + `encoding` + `zstd-pure`/`lz4`/`gzip` + `gm` + `mcu-hal` + `magic-mime` | L1/L3 | `✅ Local A / S` |

---

## Open Extension Charter (Zero-Breakage Pillar 7 / 8 / N Growth)

1. **Strict Acyclic LV Layering (`scripts/check_lv.py --strict`):** `L4 (App/FFI/Flagship) → L3 (Protocol/Middleware) → L2 (Engine/Core) → L1 (Primitives) → std/core`. Cross-layer extensions MUST inject upward via DIP Traits (`PageIo`, `VideoCodec`, `Registry`, `GfxSurface`, `CardTransport`, `ByteStreamPort`, `HypervisorBackend`).
2. **Three-Question Admission for New Pillars:** Any proposed new pillar documents: (1) which `>=3` shared arteries it reuses; (2) which existing pillars it cross-validates; and (3) explicit non-goals plus real external-tool Gate 1–7 acceptance checks.
3. **Long-Tail Incubator:** Of the 14 high-leverage niche essentials, `8` are already built locally (`cbor`, `magic-mime`, `i18n`, `pinyin`, `policy-auth`, `migrate`, `job-queue`, `webhook`), while `6` essentials (`html-sanitize`, `ua-parser`, `validator`, `captcha`, `feature-flag`, `ldap`/`saml`) and `7` vertical directions remain open in [07-longtail-incubator.md](roadmap/07-longtail-incubator.md).

---

## Complete Fractal Navigation Index (7 Domain Volumes + 19 Deep Design Cards)

> *Note: The detailed Level 1 domain volumes and Level 2 design cards under `roadmap/` are maintained in Chinese with bilingual technical terms, code contracts, and benchmark tables; community English translations are welcome!*

### Level 1 — 6 Core Pillars & Long-Tail Incubator (7 Volumes)

| # | Domain Volume | Status | Scope |
| :---: | :--- | :---: | :--- |
| `01` | [roadmap/01-microservices-cloud.md](roadmap/01-microservices-cloud.md) | `✅ Local A · 🚧 Stage 2 → S` | Pillar 1: `tram`, `service-kit`, `lin-s3`, `lin-edge`/`lindb`/`lin-redis`/`lin-bastion` v0.2, `nacos`/`etcd`/`grpc`/`otel`/`quic` |
| `02` | [roadmap/02-lin-os-virtualization.md](roadmap/02-lin-os-virtualization.md) | `🌱 Open to Claim` | Pillar 2: `lin-os` microkernel, `lin-rtos`, `fs-bare`/`net-bare`, `lin-vmm` (`vmm-kvm`/`vmm-hvf`), `lin-ctr` |
| `03` | [roadmap/03-industrial-iot-edge.md](roadmap/03-industrial-iot-edge.md) | `✅ Core A · 🌱 New Open` | Pillar 3: `modbus`/`can`/`smart-mqtt`/`tsdb-ring`/`mcu-hal`/`coap` + open `opcua`/`s7-plc`/`iec-power`/`nmea`/`auto-diag`/`smartcard`/`pcsc`/`serial`/`ble` |
| `04` | [roadmap/04-av-live-rtc.md](roadmap/04-av-live-rtc.md) | `✅ Local A · 🚧 Stage 2 → S · 🌱 GB28181 Open` | Pillar 4: `iot-media-hub` v0.2, `webrtc-lite`, `ffmpeg` (`C→A`), `media`/`video`/`media-player` + open full `gb28181`/`hwcodec` |
| `05` | [roadmap/05-games-3d-creative.md](roadmap/05-games-3d-creative.md) | `✅ Local A · 🚧 Stage 2 → S` | Pillar 5: L4 FFI `7/7`, `gui-kit`/`gui`/`tilemap`, showcases + Stage 2 real GPU/audio/`wgpu`/`miniaudio` E2E |
| `06` | [roadmap/06-office-bi-workspace.md](roadmap/06-office-bi-workspace.md) | `✅ Core A · 🌱 Collab Open` | Pillar 6: `xlsx`, `chart`, `svg`, `icons`, `report`, `pdf`/`pdf-gen`, `pinyin`/`i18n` + open `docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` |
| `07` | [roadmap/07-longtail-incubator.md](roadmap/07-longtail-incubator.md) | `✅ 8/14 Local A · 🌱 6 + 7 Verticals Open` | Long-Tail Incubator: 14 essential niche libraries + 7 future vertical directions |

### Level 2 — 19 Deep Design Cards

| # | Design Card | Pillar | Status | Objective |
| :-: | :--- | :---: | :---: | :--- |
| 01 | [service-kit-and-lb.md](roadmap/cards/service-kit-and-lb.md) | Pillar 1 | `✅ Local A` | `service-kit` v0.1.0 microservice chassis (5 Traits + P2C/EWMA + PQ TLS policy) |
| 02 | [grpc-smart-socket-and-nacos.md](roadmap/cards/grpc-smart-socket-and-nacos.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `smart-socket`, `grpc`, `nacos` 2.x upgraded; Stage 2 live Nacos/grpcurl interop |
| 03 | [lin-s3-rustfs-minio.md](roadmap/cards/lin-s3-rustfs-minio.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `lin-s3` v0.2.0 (RS(4+2) self-heal, WORM, encrypted `iam.wal`, Web Console) |
| 04 | [lin-edge-v02.md](roadmap/cards/lin-edge-v02.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `lin-edge` v0.2.0 (TLS 1.3/mTLS CLI flags, WS/gRPC 5B/streaming, Nacos/etcd, OTel) |
| 05 | [lindb-and-lin-redis-v02.md](roadmap/cards/lindb-and-lin-redis-v02.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `lindb` v0.2.0 & `lin-redis` v0.2.0 (TLS 1.3/mTLS, DDL/FK, Streams, `PSYNC`, `SIGKILL` recovery) |
| 06 | [lin-bastion-v02.md](roadmap/cards/lin-bastion-v02.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `lin-bastion` v0.2.0 (HTTPS mTLS, Passkey/TOTP, live WS→SSH-2 TCP proxy, SSRF guard) |
| 07 | [auth-otel-cbor-stack.md](roadmap/cards/auth-otel-cbor-stack.md) | Pillar 1 / All | `✅ Local A · 🚧 Stage 2 → S` | Standalone `cbor` unblocked `webauthn`; `otel`/`jwt`/`oauth2`/`auth-extra` ready for live Collector tests |
| 08 | [lin-os-rtos-and-vmm.md](roadmap/cards/lin-os-rtos-and-vmm.md) | Pillar 2 | `🌱 Open to Claim` | `lin-os` + `lin-rtos` + `fs-bare`/`net-bare` + `lin-vmm` (`vmm-kvm`/`vmm-hvf`) + `lin-ctr` |
| 09 | [quic-and-http3.md](roadmap/cards/quic-and-http3.md) | Pillar 1 / 4 | `✅ Local A · 🚧 Stage 2 → S` | Pure-Lin `quic` + H3 + QPACK (`8/8 ×4`, loopback); Stage 2 `curl --http3-only`/`quic-go` interop |
| 10 | [game-gpu-window-stack.md](roadmap/cards/game-gpu-window-stack.md) | Pillar 5 → 4/6 | `✅ FFI 7/7 A · 🚧 Stage 2 → S` | `window`+Wayland, `gfx-ffi`, `raylib`, `sdl3`, `dialogs`, `godot`, `gui-kit`/`gui`/`tilemap`; Stage 2 live GPU/audio E2E |
| 11 | [gb28181-full-stack.md](roadmap/cards/gb28181-full-stack.md) | Pillar 4 / 3 | `🌱 Open to Claim` | Full standalone `gb28181` (MPEG-PS + UDP/TCP SIP + PTZ/playback + GB 35114) |
| 12 | [iot-media-hub-v02-and-webrtc.md](roadmap/cards/iot-media-hub-v02-and-webrtc.md) | Pillar 4 | `✅ Local A · 🚧 Stage 2 → S · 🌱 hwcodec Open` | `iot-media-hub` v0.2.0 (`15/15 ×4`), `webrtc-lite` (`9/9 ×4`), `ffmpeg` (`C→A`), `media`/`video`/`media-player` |
| 13 | [industrial-protocols-stack.md](roadmap/cards/industrial-protocols-stack.md) | Pillar 3 | `✅ Core A · 🌱 9 New Open` | `coap`/`modbus`/`can`/`smart-mqtt`/`mcu-hal` ready; `opcua`/`s7-plc`/`iec-power`/`nmea`/`auto-diag`/`smartcard`/`pcsc`/`serial`/`ble` open |
| 14 | [xlsx-v02-enterprise.md](roadmap/cards/xlsx-v02-enterprise.md) | Pillar 6 | `✅ Local A · 🚧 Stage 2 → S` | `xlsx` upgraded (`20/20 ×4`, streaming `6.9 ms/1k×6`); Stage 2 LibreOffice/1M-row Gate 7 |
| 15 | [chart-svg-icons-report.md](roadmap/cards/chart-svg-icons-report.md) | Pillar 6 | `✅ Local A · 🚧 Stage 2 → S` | `chart` (`11/11`), `svg` (XSS hardened), `icons` (208), `report` (4 renderers), `pdf` (`17/17`), `pdf-gen` |
| 16 | [office-docx-pptx-crdt-diagram.md](roadmap/cards/office-docx-pptx-crdt-diagram.md) | Pillar 6 | `✅ gui-kit A · 🌱 5 New Open` | `gui-kit` (`7/7 ×4`) & `gui` (`27/27 ×4`) at A; `docx`/`pptx`/`crdt`/`diagram-kit`/`ime-core` open |
| 17 | [middleware-b-to-a-batch.md](roadmap/cards/middleware-b-to-a-batch.md) | Pillar 1 / All | `✅ Local A · 🚧 Stage 2 → S` | `db`, `orm`, `kafka`, `mongo`, `k8s` (live TLS 1.3 mTLS), `s3`, `llm` (zero `curl`), `agent`, `git` all A |
| 18 | [c-tier-clearance-and-l1-b-upgrade.md](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md) | All Wave 0 | `✅ 0 Fixable C · 0 Remaining B` | `ffmpeg`/`sysinfo`/`ansi` + `zip`/`csv`/`uuid`/`semver`/`ulid` + `cbor` cleared; only `msgpack`/`protobuf` await `0.22.0` GA |
| 19 | [tram-framework.md](roadmap/cards/tram-framework.md) | Pillar 1 / All | `✅ Local A · 🚧 Stage 2 → S` | `tram` v0.2.0 (`6`-layer DAG, `/_install`, `/_docs`, OpenAPI 3.1, `TRAM001–TRAM010`, `starter`/`pro`/`gov-pqc`) |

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

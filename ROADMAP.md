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
> - `✅ Local A (pending 0.22.0 GA)` — Implemented, 4-profile + `--race` + cross-target `0w` verified locally against frozen `lin 0.22.0-dev` (`d511180`); queued for unified official re-verification & 4-wave topological release upon `0.22.0` GA (Option A).
> - `🚧 Phase B → S` — Flagship `v0.3` upgrades, `smart-http`/`smart-socket` unification, load/soak testing, real GPU/upstream binary checks, and Gate 7 cross-implementation interop.
> - `🌱 Open to Claim` — Long-term vertical incubators not yet built; open for immediate community claiming via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml).

### Phase A (`All-to-A` + `31 / 31` Blueprint Clearance): SEALED PASS (`248/251` Active Repos)

- **Maturity Baseline (`251` active repos across L1–L4, Showcases, Flagships, Campaign 4 & Phase A Blueprints):** **`38 S` + `210 A` = `248/251`**, **`0` fixable `C`**, **`0` remaining `B`** across audited tiers.
- **Blueprint Core Gap Count = `0 / 31` (Gates A + B + C SEALED PASS!):** All 31 newly built repos are locally verified `A`-tier awaiting `0.22.0 GA` unified official re-verification & topological release (Option A):
  - **Stage A (`10/10` Gate A PASS):** `fs-bare`, `net-bare`, `crdt`, `diagram`, `ime`, `iso7816`, `sanitize`, `ua`, `validator`, `captcha`
  - **Stage B (`13/13` Gate B PASS):** `smart-http`, `rtos`, `vmm`, `gb28181`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `docx`, `pptx`, `flags`, `ldap`
  - **Stage C (`8/8` Gate C PASS):** `lin-os`, `hvf`, `kvm`, `oci`, `pcsc`, `serial`, `ble`, `video-hw`
- **Release Graph & CI Hygiene:** `199+` libraries arranged in `4` topological waves with **`0` dependency cycles**; `203+` repos pass local LV layering checks; `167` repos (`168` workflow files) upgraded to stable CI.
- **Only 3 Non-Active-Fix Repos Pending `0.22.0` GA:** `msgpack` (`#128`) and `protobuf` (`#133`) (both blocked by upstream compiler bugs already fixed on upstream `main`, awaiting `beta.4`/GA re-verification) plus `lin-pkg-template` (empty repository template). Upstream `linlang-dev/lin` issues `#1–#148` are all closed (`0` open; `#146`/`#147`/`#148` fixed on main pending `beta.4`/GA re-verify).
- **Phase B (`9/9` Independently Verified PASS on frozen `lin 0.22.0-dev @ d511180`):**
  - **Wave 1 (`4/4` PASS):** `zip` (`7fc8ac8`, `js-none 0w`, `23/23 ×4`), `dotenv` (`32bf833`, `js-none 0w`, `12/12 ×4`), **`edge v0.3`** (`49e065d`: `smart-http ^0.1.0` + `quic ^0.1.0` H3/Alt-Svc + SM2 `tlcp ^0.1.4` dual-cert + zero-CDN console, `18/18 ×4`, `10` benches), **`tram v0.3`** (`5bd4580`: `smart-http ^0.1.0` + `std.http` `ka=0` + 7 LEGO adapters, default `24/24 ×4` / `lego` `27/27 ×4`, `10` benches).
  - **Wave 2 (`5/5` PASS):** **`bastion v0.3`** (`52eb446`: `smart-http ^0.1.0` + SM2 `tlcp ^0.1.4` + zero-CDN console & compliance exporter, `15/15 ×4`, `6` benches), **`lindb v0.3`** (`666be34`: `smart-socket ^0.2.3` PG-Wire v3 + `SSLRequest` TLS 1.3 + WAL chaos soak, `13/13 ×4`, `5` benches), **`lin-redis v0.3`** (`8834e33`: `smart-socket ^0.2.3` RESP2/3 + TLS 1.3 `PSYNC` failover, `11/11 ×4`, `5` benches), **`media-hub v0.3`** (`a99bab4`: `gb28181 ^0.1.0` + `webrtc ^0.1.0` WHIP/WHEP SFU + zero-CDN console, `18/18 ×4`, `7` benches), **`lin-s3 v0.3`** (`0090f50`: `smart-http ^0.1.0` S3 ingress + SM2 `tlcp ^0.1.4` dual-cert + zero-CDN console, `12/12 ×4`, `3` benches).
  - **Stage 1 L3 `smart-socket`/`smart-http` Unification (`14/14` Independently Verified PASS on `d511180`):**
    - *Web (`smart-http ^0.1.0`):* `router` (`ca95069`, `28/28 ×4`), `engine-io` (`8ce7689`, `46/46 ×4`), `mcp` (`1249510`, `25/25 ×4`), `grove` (`8652c18`, opt-in `smart_http`, `26/26` pkgs / `grove/web 34/34 ×4`).
    - *MQ (`smart-socket ^0.2.3`):* `kafka` (`b8f8c08`, `42+1s ×4`), `amqp` (`19d84af`, `28+1s ×4`), `nats` (`836c4b5`, `28/28 ×4`), `mqtt` (`23eda3c`, `26/26 ×4`).
    - *DB / Cache / Industrial (`smart-socket ^0.2.3`):* `mysql` (`0431ace`, `42/42 ×4`), `postgres` (`6ec6517`, `30+1s ×4`), `mongo` (`aea2a4c`, `16/16 ×4`), `redis` (`afab408`, `23/23 ×4`), `memcached` (`54866d9`, `15/15 ×4`), `modbus` (`289df1a`, `9/9 ×4`, `--bare 0w`).
  - **Stage 2 & Naming Sync:** Upstream zero-`libc` Linux `ioctl` shim (`feat/runtime-linux-ioctl-shim` @ `bb4ace3`, verified across `x86_64`/`aarch64`/`riscv64`/`loongarch64`, local-only pending push/PR confirmation); finalized **Option B 15-repo short naming** (`webrtc`, `service`, `storage`, `ime`, `oci`, `player`, `queue`, `authz`, `flags`, `sanitize`, `ua`, `energy`, `edge`, `bastion`, `media-hub`; `lin-s3`/`lin-redis`/`lindb`/`lin-os`/`tram` unchanged).
  - **Active Next Stage:** **Stage 3A** Gate 7 external interop & quiet-CPU multi-core bench.
- **Verified Stage 1 Local Deliverables (Queued for `Lin 0.22.0` GA Publication):**
  - **`tram` v0.2.0 (`L4`, 6-layer acyclic DAG):** 5-layer hardened `/_install` setup wizard (HMAC-signed `install.lock` permanent 404 fuse), zero-CDN `/_docs` interactive docs, OpenAPI 3.1 `components.schemas`, `tram docs gen [--check]`, `TRAM001–TRAM010` static guardrails, `starter` / `pro` (11 adapters) / `gov-pqc` presets; CLI `1.64 MiB`, demo `5.17 MiB`, `10x` cross-target `check --deny-warnings` `0w`, `pro,gov-pqc 30/30` (3 opt profiles), `starter 21/21 ×4`.
  - **`lin-s3` v0.2.0 (`L4`, RustFS/MinIO-class):** S3 core + Multipart + RS(`4+2`) erasure bit-rot auto-heal + WORM + TOTP anti-replay + AES-256-GCM encrypted `iam.wal` + `loom-ui` Web Console; `5.57 MiB` stripped binary, `7/7 ×4`, HTTP `/healthz` `85.9k req/s`, OpenSSL 3 TLS 1.3 mTLS verified.
  - **`service` v0.1.0 (`L2`, new):** Zero-cycle microservice chassis (4-layer config, LIFO drain, Nacos/etcd/Memory discovery + LB, non-idempotent zero-retry resilience caller, Prometheus Golden Signals + OTel W3C `traceparent`, mandatory `X25519MLKEM768` TLS 1.3 mTLS policy); `5/5 ×4`.
  - **5 Flagships v0.2.0 (all modularized into acyclic DAGs):**
    - `edge` (`3.8 MiB`, `13/13 ×4`, `/healthz` `50.3k req/s`, CLI TLS 1.3/mTLS fail-closed flags, WS/gRPC 5B/streaming 2 MiB proxy, Nacos/etcd, OTel — now upgraded to `v0.3` `49e065d`);
    - `lindb` (`4.13 MiB`, `10/10 ×4`, PG Wire v3.0 TLS 1.3/mTLS + SCRAM-SHA-256, composite indexes, `ALTER TABLE` WAL recovery, FK, subqueries, live `SIGKILL` recovery — now upgraded to `v0.3` `666be34`);
    - `lin-redis` (`3.33 MiB`, `8/8 ×4`, Streams + WaiterHub blocking ops + TLS 1.3/mTLS + `PSYNC` master-replica, `457.9k SET / 574.7k GET ops/s`, `SIGKILL` RDB+AOF+Stream recovery — now upgraded to `v0.3` `8834e33`);
    - `bastion` (`5.5 MiB`, `12/12 ×4`, HTTPS TLS 1.3 mTLS, Passkey WebAuthn + TOTP, live SSH/WS→SSH-2 TCP proxy, SSRF hardening, host seed zeroization — now upgraded to `v0.3` `52eb446`);
    - `media-hub` (`4.0 MiB`, `15/15 ×4`, 6 concurrent listeners, `22.4k req/s` HLS `.m3u8`, valid 188B MPEG-TS, GB/T 28181 PS/SIP Digest replay guard, TLS 1.3 mTLS HTTPS/RTMPS — now upgraded to `v0.3` `a99bab4`).
  - **5-Process Fullstack Live E2E (`edge` + `tram` + `lindb` + `lin-redis` + `lin-s3`):** Total stripped binaries **`21.69 MiB`**, total idle RSS **`38.70 MiB`**, post-E2E RSS **`55.59 MiB`**, all checks passed with zero leftover processes/ports.
  - **Campaign 4 — `10/10` New Pure-Lin Libraries:** `pinyin`, `i18n`, `svg` (XSS/SSRF hardened), `icons` (208 original 24×24 `.rodata` icons), `report` (4 renderers), `quic` (QUIC v1 + H3 + QPACK), `webrtc` (ICE-Lite/DTLS/SRTP/WHIP/WHEP), `authz` (RBAC/ABAC/ReBAC + Casbin), `webhook` (Standard Webhooks 1.0 + SSRF fail-closed), `queue` (Memory/Redis/SQL DIP + DLQ + cron).
  - **Phase A — `31/31` Blueprint Repos (Gates A+B+C PASS):**
    - *Bare-Metal / OS / Virtualization:* `fs-bare`, `net-bare`, `rtos`, `vmm` (`HypervisorBackend` DIP), `lin-os` (layered DAG, mounts `fs-bare`+`net-bare`+`rtos`), `hvf` (`774L`, `dynload ^0.1.5`), `kvm` (`792L`, `dynload ^0.1.5`), `oci` (layered DAG, reuses `vmm`/`tar`/`gzip`/`zstd-pure`/`s3`);
    - *High-Perf HTTP & Network:* `smart-http` (on `smart-socket` + `tls` 0.5.0 + optional `tlcp`, RFC 9112 smuggling guards, pooled `RequestCtx`, radix router, `SwitchableProtocol`);
    - *Industrial / Energy / Auto / Card / Hardware:* `gb28181`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` (`CardTransport` DIP), `pcsc`, `serial`, `ble`, `video-hw` (`player.VideoCodec` DIP);
    - *Office / Collab / Web Essentials:* `docx`, `pptx`, `crdt`, `diagram`, `ime`, `sanitize`, `ua`, `validator`, `captcha`, `flags`, `ldap`.
  - **`14` Modularized Acyclic-DAG Apps/Systems (`0` cycles):** `tram`, `lin-s3`, `edge`, `lindb`, `lin-redis`, `bastion`, `media-hub`, `lin-os`, `oci`, plus 5 showcases (`ops-tui`, `grove-pulse`, `local-ai-desk`, `api-gateway-example`, `secure-core-multiplatform`).
  - **L4 FFI `7/7` Clearance:** `ffmpeg` (`C → A`, 12-symbol auditable C shim), `gfx-ffi` (76 Vulkan 1.3 refs), `window` (+16-sym Wayland client with X11 fallback), `raylib` (273 syms), `sdl3` (169 syms), `dialogs` (tinyfd + tray + zero-DLL fallbacks), `godot` (17 Godot 4 classes + `extension_api.json` codegen). Verified via headless `Mock*` drivers and strict `clang -O2 -Wall -Wextra -Werror` native C ABI shims; `raylib`, `sdl3`, `hvf`, `kvm`, `pcsc`, `serial`, `ble`, and `video-hw` await `dynload 0.1.5` publication before release.
  - **Foundations, Middlewares & Bridges:** `db` (thread-safe `ConnectionPool`), `migrate` (`@Embed` rolling engine, `ROLL001–ROLL006`), `cbor` (RFC 8949), `webauthn` (migrated off `msgpack` to `cbor`), `magic-mime` (29-format `@NoGC` sniffer), `bridge-core` + `ios`/`android`/`ohos`-bridge, `gui-kit`/`player`/`gui`/`video`/`media`, `wasm32-wasi` upgrades (`cache`, `resilience`, `prometheus`, `grove`), Campaign 1 L1/L3 upgrades (`ansi`, `semver`, `ulid`, `sysinfo`, `zip`, `csv`, `search`, `tilemap`, `cmdkit`, `memcached`, `graphql`, `aws`, `coap`, `imap`, `cdp`, `uuid`, `mongo`, `kafka`, `k8s`, `git`, `repl`, `fsnotify`, `llm` [native TLS, zero `curl`], `s3`, `xlsx`, `chart`, `tui`, `pdf`, `orm`, `nacos`, `clickhouse`, `tls` `A→S`, `agent`), plus 4 retired package redirect banners (`crypto`, `hmac`, `prop-test`, `web-api`).

### Phase B (`A → S` Production Hardening & Gate 7 Cross-Implementation Interop)

| Workstream | Current State | Honest `A → S` Gaps to Close |
| :--- | :---: | :--- |
| **`0.22.0` GA Re-Verify & Publication (Option A)** | `🚧 Phase B → S` | Keep community packages on frozen `d511180` through Phase B; run unified official re-verification on `lin 0.22.0` GA; unfreeze `msgpack` (`#128`) and `protobuf` (`#133`); publish `dynload 0.1.5` first, then publish 4-wave release graph in DAG order. |
| **Gate 7 External Binary Interop** | `🚧 Phase B → S` | External `curl --http3-only` / `quic-go` for `quic`; browser WHIP/WHEP for `webrtc`; real `psql`/`redis-cli`/`aws-cli`/Nacos/etcd/Kafka/Mongo/QEMU/LibreOffice containers & tools against live binaries; live `S3TlcpServer` / `EdgeTlcpServer` / `bastion` SM2 dual-cert loops; `tsc --noEmit` on generated `tram` TS SDK. |
| **Real GPU / Window / Upstream FFI Testing** | `🚧 Phase B → S` | Attach real upstream FFmpeg, Vulkan/Metal GPU (`wgpu` + `window` + `miniaudio`), Raylib, SDL3, Godot 4, Wayland/Win32, PC/SC, BLE, serial & hardware codec hosts beyond headless C ABI shims; resolve AAPCS64 >8-float spill cases on `raylib` (`DrawTexturePro`/`DrawModelEx`) after `0.22.0` GA re-verify. |
| **Flagship `v0.3` Hardening & Unification** | `✅ Phase B 9/9 & Stage 1 14/14 PASS` | All 9 Phase B upgrades + all 14 L3 `smart-socket`/`smart-http` unifications PASS; Stage 2 zero-libc Linux `ioctl` @ `bb4ace3` verified locally (no push/PR yet); now active: **Stage 3A** Gate 7 external interop & bench. |

### Open for Community Claim (`🌱 Open to Claim` — Long-Term Verticals)

All **31 / 31** core blueprint repos are now **locally built and verified `A`-tier** (`0 / 31` gaps remaining)! The following long-term vertical incubators and extensions remain open for parallel claiming via [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml):

| Area | Open Proposals & Extensions | Notes |
| :--- | :--- | :--- |
| **Enterprise Identity Extension** | `saml` (SAML 2.0 SP Metadata/AuthnRequest/Assertion XML-DSig) | Companion to newly built `ldap` (`A`-tier) and `authz`/`oauth2`/`webauthn`. |
| **7 Long-Term Vertical Incubators** | `workflow`/`agent-harness`, `orderbook`/`ledger`, `geo`/`lin-maps-nav`, `lin-mail`/`lin-drive`, `lin-emu`/`lin-browser-core`, `arrow`/`lin-olap`, `pcap`/`mdns`/`lin-tunnel` | See [07-longtail-incubator.md](roadmap/07-longtail-incubator.md) for admission triggers and compliance redlines. |
| **Hardening & Real-Device Contributions** | Gate 7 external tool interop scripts, real QEMU/KVM/HVF/MCU/PLC/smart card hardware test logs, and `A → S` profiling PRs | Pick any existing `A`-tier package across Pillars 1–6 to help drive it to `S`. |

---

## 4-Level Fractal Architecture (Level 0 → Level 3)

```mermaid
flowchart TD
    L0["Level 0: ROADMAP.md / ROADMAP.zh-CN.md (Master Mesh · 6 Pillars · 10 Arteries · Open Charter)"]
    P1["01 Pillar 1: Microservices · Cloud Native · Distributed Storage"]
    P2["02 Pillar 2: Lin-OS · RTOS · MicroVM Virtualization"]
    P3["03 Pillar 3: Industrial PLC · Energy · Marine · Auto · Smart Card"]
    P4["04 Pillar 4: AV · Live Streaming · Full GB28181 · RTC"]
    P5["05 Pillar 5: Games · 3D/Physics · GPU & Window Pipeline"]
    P6["06 Pillar 6: Office · Excel · BI Charts · Reporting"]
    P7["07 Long-Tail Incubator: 14 Essential Niche Libs (14/14 Local A) + 7 Verticals"]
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

    P1 <-->|"MicroVM sandboxes for edge/lin-fn; vmm reuses net-pkt/storage"| P2
    P2 <-->|"Shared --bare kernel/fs-bare/net-bare/mcu-hal verified on QEMU & MCU"| P3
    P3 <-->|"Modbus/OPC-UA alarms trigger GB28181 snapshots; smart-mqtt/tsdb-ring"| P4
    P5 -->|"Real wgpu/window/miniaudio/TrueType feeds desktop media player"| P4
    P5 -->|"GPU+OS Window+IME+Typography feeds gui-kit desktop Office"| P6
    P6 -->|"loom-ui+chart+svg+icons+xlsx/pdf reporting feeds all admin consoles"| P1
    P6 -->|"SCADA/Energy/Security daily reports & dashboards"| P3
    P4 <-->|"edge CDN delivery + lin-s3 recordings + lin-redis danmaku"| P1
```

### Cross-Pillar Synergy Matrix

| Pillar | Status (`2026-12-29`) | Core Focus & Cross-Pillar Mutual Verification |
| :--- | :---: | :--- |
| **[01 Microservices · Cloud · Storage](roadmap/01-microservices-cloud.md)** | `✅ v0.3 Local A · 🚧 Stage 1/3A` | `smart-http`, `tram v0.3`, `edge v0.3`, `lin-s3 v0.3`, `lindb v0.3`, `lin-redis v0.3`, `bastion v0.3` all **PASS** alongside `service`, `quic`, `authz`, `webhook`, `queue`, `flags`, `ldap`, `validator`, `captcha`, `sanitize`, `ua`. Active: Stage 1 L3 14-repo unification & Stage 3A Gate 7 bench. |
| **[02 Lin-OS · RTOS · Virtualization](roadmap/02-lin-os-virtualization.md)** | `✅ 8/8 Local A (pending GA)` | **Phase A cleared!** `fs-bare`, `net-bare`, `rtos`, `lin-os` (DAG), `vmm` (`HypervisorBackend`), `hvf` (`774L`), `kvm` (`792L`), and `oci` (DAG) all independently verified PASS (Gates A–C). Phase B: real QEMU/KVM/HVF boot smoke. |
| **[03 Industrial · Energy · Marine · Auto](roadmap/03-industrial-iot-edge.md)** | `✅ Core + 9/9 New Local A` | **Phase A cleared!** `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816`, `pcsc`, `serial`, `ble` all locally verified `A`-tier alongside `tsdb-ring`/`modbus`/`can`/`smart-mqtt`/`mqtt`/`mcu-hal`/`coap`. Phase B: real PLC/device/hardware interop. |
| **[04 AV · Live · GB28181 · RTC](roadmap/04-av-live-rtc.md)** | `✅ v0.3 Local A · 🚧 Stage 3A → S` | **Phase A & B cleared!** `media-hub v0.3` (`a99bab4`: `gb28181` + `webrtc` WHIP/WHEP SFU + zero-CDN console) **PASS** alongside `gb28181`, `video-hw`, `webrtc`, `ffmpeg` (`C→A`), `media`, `video`, `player`. Active: Stage 3A browser WHIP/WHEP & real FFmpeg/hardware codec tests. |
| **[05 Games · 3D · GPU & Window Pipeline](roadmap/05-games-3d-creative.md)** | `✅ Local A · 🚧 Phase B → S` | L4 FFI `7/7` cleared (`gfx-ffi`, `window`+Wayland, `raylib`, `sdl3`, `dialogs`, `godot`, `ffmpeg`), `gui-kit`/`gui`/`tilemap` at A, 7 showcases verified; Phase B: live GPU/Metal/Vulkan/upstream binary E2E & `wgpu`+`miniaudio` integration. |
| **[06 Office · BI · Reporting](roadmap/06-office-bi-workspace.md)** | `✅ Core + 5/5 Collab Local A` | **Phase A cleared!** `docx`, `pptx`, `crdt`, `diagram`, and `ime` locally verified `A`-tier alongside `xlsx`, `chart`, `svg`, `icons`, `report`, `pdf`, `pdf-gen`, `pinyin`, `i18n`, `zip` (`js-none 0w` PASS), `csv`. Phase B: LibreOffice/MS Office & live GPU/IME E2E. |

---

## 10 Cross-Pillar Shared Arteries

| # | Shared Artery | Core Packages | LV Layer | Status |
| :-: | :--- | :--- | :---: | :---: |
| 1 | **Microservice Governance** | `service` + `resilience` + `config` | L1/L2/L3 | `✅ Local A` |
| 2 | **Transport & Cryptography** | `smart-socket` ↔ `smart-http` ↔ `tls` / `tlcp` ↔ `grpc` / `ws` / `quic` | L2 | `✅ Local A / S` |
| 3 | **Persistence & Erasure Coding** | `storage` + `erasure` + `raft` | L1/L2 | `✅ Local A / S` |
| 4 | **Zero-Trust Auth & Observability** | `otel` + `prometheus` + `auth-extra` + `jwt` + `oauth2` + `webauthn` + `cbor` + `authz` | L1/L3 | `✅ Local A / S` |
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
3. **Long-Tail Incubator:** All **14 / 14** high-leverage niche essentials are now locally verified `A`-tier (`cbor`, `magic-mime`, `i18n`, `pinyin`, `authz`, `migrate`, `queue`, `webhook`, `sanitize`, `ua`, `validator`, `captcha`, `flags`, `ldap`); optional `saml` and **7 vertical directions** remain open in [07-longtail-incubator.md](roadmap/07-longtail-incubator.md).

---

## Complete Fractal Navigation Index (7 Domain Volumes + 19 Deep Design Cards)

> *Note: The detailed Level 1 domain volumes and Level 2 design cards under `roadmap/` are maintained in Chinese with bilingual technical terms, code contracts, and benchmark tables; community English translations are welcome!*

### Level 1 — 6 Core Pillars & Long-Tail Incubator (7 Volumes)

| # | Domain Volume | Status | Scope |
| :---: | :--- | :---: | :--- |
| `01` | [roadmap/01-microservices-cloud.md](roadmap/01-microservices-cloud.md) | `✅ Local A · 🚧 Phase B → S` | Pillar 1: `smart-http`, `tram`, `service`, `lin-s3`, `edge v0.3`, `lindb`/`lin-redis`/`bastion`, `nacos`/`etcd`/`grpc`/`otel`/`quic` |
| `02` | [roadmap/02-lin-os-virtualization.md](roadmap/02-lin-os-virtualization.md) | `✅ 8/8 Local A (pending GA)` | Pillar 2: `lin-os` microkernel, `rtos`, `fs-bare`/`net-bare`, `vmm` (`kvm`/`hvf`), `oci` |
| `03` | [roadmap/03-industrial-iot-edge.md](roadmap/03-industrial-iot-edge.md) | `✅ Core + 9/9 Local A` | Pillar 3: `modbus`/`can`/`smart-mqtt`/`tsdb-ring`/`mcu-hal`/`coap` + `opcua`/`s7comm`/`energy`/`nmea`/`uds`/`iso7816`/`pcsc`/`serial`/`ble` |
| `04` | [roadmap/04-av-live-rtc.md](roadmap/04-av-live-rtc.md) | `✅ Local A · 🚧 Phase B → S` | Pillar 4: `media-hub`, `webrtc`, `ffmpeg` (`C→A`), `media`/`video`/`player` + `gb28181`/`video-hw` |
| `05` | [roadmap/05-games-3d-creative.md](roadmap/05-games-3d-creative.md) | `✅ Local A · 🚧 Phase B → S` | Pillar 5: L4 FFI `7/7`, `gui-kit`/`gui`/`tilemap`, showcases + Phase B real GPU/audio/`wgpu`/`miniaudio` E2E |
| `06` | [roadmap/06-office-bi-workspace.md](roadmap/06-office-bi-workspace.md) | `✅ Core + 5/5 Local A` | Pillar 6: `xlsx`, `chart`, `svg`, `icons`, `report`, `pdf`/`pdf-gen`, `pinyin`/`i18n` + `docx`/`pptx`/`crdt`/`diagram`/`ime` |
| `07` | [roadmap/07-longtail-incubator.md](roadmap/07-longtail-incubator.md) | `✅ 14/14 Local A · 🌱 7 Verticals Open` | Long-Tail Incubator: 14/14 essential niche libraries cleared (`saml` extension + 7 future vertical directions open) |

### Level 2 — 19 Deep Design Cards

| # | Design Card | Pillar | Status | Objective |
| :-: | :--- | :---: | :---: | :--- |
| 01 | [service-kit-and-lb.md](roadmap/cards/service-kit-and-lb.md) | Pillar 1 | `✅ Local A` | `service` v0.1.0 microservice chassis (5 Traits + P2C/EWMA + PQ TLS policy) |
| 02 | [grpc-smart-socket-and-nacos.md](roadmap/cards/grpc-smart-socket-and-nacos.md) | Pillar 1 | `✅ Local A · 🚧 Stage 2 → S` | `smart-socket`, `grpc`, `nacos` 2.x upgraded; Stage 2 live Nacos/grpcurl interop |
| 03 | [lin-s3-rustfs-minio.md](roadmap/cards/lin-s3-rustfs-minio.md) | Pillar 1 | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `lin-s3 v0.3` (`0090f50`: `smart-http`, SM2 `tlcp` dual-cert, zero-CDN console, `12/12 ×4`) |
| 04 | [lin-edge-v02.md](roadmap/cards/lin-edge-v02.md) | Pillar 1 | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `edge v0.3` (`49e065d`: `smart-http`, `quic` H3, SM2 `tlcp`, zero-CDN dashboard, `18/18 ×4`) |
| 05 | [lindb-and-lin-redis-v02.md](roadmap/cards/lindb-and-lin-redis-v02.md) | Pillar 1 | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `lindb v0.3` (`666be34`, `13/13 ×4`) & `lin-redis v0.3` (`8834e33`, `11/11 ×4`): `smart-socket`, TLS 1.3 `PSYNC`, WAL chaos soak |
| 06 | [lin-bastion-v02.md](roadmap/cards/lin-bastion-v02.md) | Pillar 1 | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `bastion v0.3` (`52eb446`: `smart-http`, SM2 `tlcp`, zero-CDN console & compliance report, `15/15 ×4`) |
| 07 | [auth-otel-cbor-stack.md](roadmap/cards/auth-otel-cbor-stack.md) | Pillar 1 / All | `✅ Local A · 🚧 Phase B → S` | Standalone `cbor` unblocked `webauthn`; `otel`/`jwt`/`oauth2`/`auth-extra`/`ldap` ready for live tests |
| 08 | [lin-os-rtos-and-vmm.md](roadmap/cards/lin-os-rtos-and-vmm.md) | Pillar 2 | `✅ 8/8 Local A (pending GA)` | `lin-os` + `rtos` + `fs-bare`/`net-bare` + `vmm` (`kvm`/`hvf`) + `oci` (Gates A–C PASS) |
| 09 | [quic-and-http3.md](roadmap/cards/quic-and-http3.md) | Pillar 1 / 4 | `✅ Local A · 🚧 Phase B → S` | Pure-Lin `quic` + H3 + QPACK (`8/8 ×4`, integrated into `edge v0.3`); Phase B `curl --http3-only`/`quic-go` interop |
| 10 | [game-gpu-window-stack.md](roadmap/cards/game-gpu-window-stack.md) | Pillar 5 → 4/6 | `✅ FFI 7/7 A · 🚧 Phase B → S` | `window`+Wayland, `gfx-ffi`, `raylib`, `sdl3`, `dialogs`, `godot`, `gui-kit`/`gui`/`tilemap`; Phase B live GPU/audio E2E |
| 11 | [gb28181-full-stack.md](roadmap/cards/gb28181-full-stack.md) | Pillar 4 / 3 | `✅ Local A (pending GA)` | Standalone full `gb28181` (MPEG-PS + UDP/TCP SIP + PTZ/playback + GB 35114; Gate B PASS) |
| 12 | [iot-media-hub-v02-and-webrtc.md](roadmap/cards/iot-media-hub-v02-and-webrtc.md) | Pillar 4 | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `media-hub v0.3` (`a99bab4`: `gb28181` + `webrtc` + zero-CDN console, `18/18 ×4`), `ffmpeg` (`C→A`), `video-hw` |
| 13 | [industrial-protocols-stack.md](roadmap/cards/industrial-protocols-stack.md) | Pillar 3 | `✅ Core + 9/9 Local A` | `coap`/`modbus`/`can`/`smart-mqtt`/`mcu-hal` + `opcua`/`s7comm`/`energy`/`nmea`/`uds`/`iso7816`/`pcsc`/`serial`/`ble` (Gates A–C PASS) |
| 14 | [xlsx-v02-enterprise.md](roadmap/cards/xlsx-v02-enterprise.md) | Pillar 6 | `✅ Local A · 🚧 Phase B → S` | `xlsx` upgraded (`20/20 ×4`, streaming `6.9 ms/1k×6`); Phase B LibreOffice/1M-row Gate 7 |
| 15 | [chart-svg-icons-report.md](roadmap/cards/chart-svg-icons-report.md) | Pillar 6 | `✅ Local A · 🚧 Phase B → S` | `chart` (`11/11`), `svg` (XSS hardened), `icons` (208), `report` (4 renderers), `pdf` (`17/17`), `pdf-gen` |
| 16 | [office-docx-pptx-crdt-diagram.md](roadmap/cards/office-docx-pptx-crdt-diagram.md) | Pillar 6 | `✅ gui-kit + 5/5 Local A` | `gui-kit` & `gui` + `docx`/`pptx`/`crdt`/`diagram`/`ime` all locally verified (Gates A–B PASS) |
| 17 | [middleware-b-to-a-batch.md](roadmap/cards/middleware-b-to-a-batch.md) | Pillar 1 / All | `✅ Local A · 🚧 Phase B → S` | `db`, `orm`, `kafka`, `mongo`, `k8s` (live TLS 1.3 mTLS), `s3`, `llm` (zero `curl`), `agent`, `git` all A |
| 18 | [c-tier-clearance-and-l1-b-upgrade.md](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md) | All Wave 0 | `✅ 0 Fixable C · 0 Remaining B` | `ffmpeg`/`sysinfo`/`ansi` + `zip` (`js-none 0w` PASS)/`csv`/`uuid`/`semver`/`ulid` + `cbor` cleared; only `msgpack`/`protobuf` await `0.22.0` GA |
| 19 | [tram-framework.md](roadmap/cards/tram-framework.md) | Pillar 1 / All | `✅ v0.3 Local A · 🚧 Stage 3A → S` | `tram v0.3` (`5bd4580`: `smart-http` + 7 LEGO adapters + `ka=0`, default `24/24 ×4` / `lego` `27/27 ×4`, 6-layer DAG) |

---

## Mandatory Compliance & Safety Redlines (Zero-Tolerance)

1. **Memory & Crypto Safety:** Overflow-safe subtraction bounds (`end - pos >= N`) in all `unsafe`/pointer/SIMD paths; strict anti-bomb and path-traversal guards in all parsers/decompressors; constant-time crypto without secret-indexed tables, `Zeroize()`, Fail-Closed `known_hosts`, and zero plaintext KMS root keys.
2. **Smart Card / NFC / RFID Compliance (`iso7816`/`pcsc`):** Authorized public standards only (ISO 7816, NDEF, EMV public directories, PBOC/JT/T 978, PIV/OpenPGP/FIDO2 CTAP2). **Unauthorized cracking, key brute-forcing, sniffing, or copy-protection cloning (e.g. Crypto-1 Darkside/Nested) is strictly banned.**
3. **Automotive & FinTech Honesty (`uds` / `orderbook` / `ledger`):** Automotive stacks are strictly research/diagnostics/simulation — **never ISO 26262 ASIL-D certified drive-by-wire**; financial stacks are technical clearing/matching cores — **never licensed payment rails**.
4. **Copyright & Honest Platform Support:** Zero commercial ROMs/BIOS in emulators; zero fake WebView wrappers; unsupported OS platforms must return explicit `.Unsupported` errors rather than silent zeros.

---

## 6 Hard Acceptance Criteria (Gate 1–7) & Claiming Workflow

1. **Toolchain 3-Piece + Cross-Target `0w`:** `lin fmt --check .`, `lin check --deny-warnings --include-tests`, `lin test --no-cache` (`--opt none/size/speed` + `--race`), and applicable cross-targets (`x86_64-linux`/`wasm32-wasi`/`js-none`/`--bare`) all `0` warnings.
2. **LV Layering & Pure-Lin Boundaries:** Passes `scripts/check_lv.py --strict`; pure-Lin packages omit `pure` in `lin.toml` and have zero FFI in non-test `src/`; `L4` FFI adapters build on `dynload >=0.1.5` with headless `Mock*` drivers.
3. **Security & Adversarial Tests:** Covers `0/1/7/8/15/16/17B`, truncation, malformed frames, anti-bomb caps, and `--race` concurrency, adhering to all compliance redlines.
4. **Real External Tool or Published Vector Interop:** Reproducible 1-minute interop with mainstream external clients/tools (`curl`, `psql`, `redis-cli`, `aws-cli`, `ffmpeg`, `LibreOffice`, `QEMU`) or official RFC/ISO test vectors.
5. **Benchmarks & Bilingual Docs:** Reproducible `@Bench` hot-path suites, honest EN/ZH READMEs documenting non-goals, and runnable examples.
6. **Hygiene & Registry Order:** UTF-8 (no BOM) + LF, zero local absolute paths, zero `path =` in library `lin.toml`, plain SemVer tags (no `v`), published on [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) **before** opening a 1-line `awesome-lin` listing PR.

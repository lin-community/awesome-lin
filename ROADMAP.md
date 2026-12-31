<div align="center">

# Lin Ecosystem Roadmap

Aligned with all **12 standard industry domains** in [README.md](README.md) plus **7 long-tail vertical incubation tracks**, tracking bottom-up layer status and **objective capability gaps** across the Lin community ecosystem.

English | [简体中文](ROADMAP.zh-CN.md) | [Catalog](README.md) | [Package Index](https://linlang-dev.github.io/packages/) | [Contributing](CONTRIBUTING.md)

</div>

> **Inclusion rule (matching [README.md](README.md)):**
> **Needed Capabilities** uses only **generic industry terminology** — never pre-claimed package names and never private OS-distribution roadmaps. Concrete package names are listed under **Available** only after an implementation is built and published to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/).

## Roadmap Overview

Covers 19 industry & vertical domains on top while keeping dependencies strictly downward (`L4 → L3 → L2 → L1 → L0`), cleanly decoupling pure-Lin foundations from FFI bindings and standalone apps.

```text
          ┌───────────────────────────────────────────────────────────────────────┐
          │           12 Core Industry Domains + 7 Long-Tail Verticals            │
          ├─────────────────┬─────────────────┬─────────────────┬─────────────────┤
          │ CLI & Dev Tools │ Editors & Tools │   Web & WASM    │ Mobile Bridges  │
          │  Web & Backend  │  Cloud Native   │  Desktop & GUI  │ Embedded & IIoT │
          │  DB & Storage   │ Security/Crypto │  Games & Media  │    Data & AI    │
          │ Lakehouse/OLAP  │  Router & PCAP  │  Offline Maps   │ Robotics & Sim  │
          │ Self-Hosted App │ Finance/Ledger  │  Browser & Emu  │ Health/CAD Open │
          └────────┬────────┴────────┬────────┴────────┬────────┴────────┬────────┘
                   │                 │                 │                 │
                   ▼                 ▼                 ▼                 ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │          L4 · FFI Bindings, Standalone Services & Toolchain           │
          │       GPU/Window/Audio/DB/VMM FFI  |  Proxy/DB/S3/Archiver/IDEs       │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │             L3 · Domain Protocols & Middleware (Pure Lin)             │
          │      SQL/Redis/S3 · MQ · K8s/OTel · Auth · Industrial/Finance/AI      │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │          L2 · Core Engines & Unified Abstractions (Pure Lin)          │
          │      HTTP/TLS/QUIC/gRPC · Storage/ORM · 2D/3D/GUI/AV · RTOS/VMM       │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │       L1 · Primitives & Pure Algorithms (Minimal Deps · @NoGC)        │
          │       Bytes/Text · Formats/JSON · Compress · Crypto/PQC · Math        │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │        L0 · Official Core & Standard Library (linlang-dev/lin)        │
          │          lin Toolchain · packages Index · core (no-OS) · std          │
          └───────────────────────────────────────────────────────────────────────┘
```

<p align="center"><strong>Quick jump:</strong> <a href="#1-twelve-standard-industry-domains-needed-capabilities">12 Domains</a> · <a href="#2-seven-long-tail-vertical-incubation-tracks-open-to-claim">7 Verticals</a> · <a href="#l4-ffi-bindings-standalone-services-and-toolchain">L4</a> · <a href="#l3-domain-protocols-and-middleware">L3</a> · <a href="#l2-core-engines-and-unified-abstractions">L2</a> · <a href="#l1-primitives-and-pure-algorithms">L1</a> · <a href="#l0-official-core-and-standard-library">L0</a></p>

---

## 1. Twelve Standard Industry Domains: Needed Capabilities

Mapped 1:1 to the 12 industry domains in [README.md](README.md), enumerating capabilities currently missing or lacking live production/hardware validation:

| # | Industry Domain | Needed Capabilities (Generic Terminology) |
| :-: | :--- | :--- |
| **1** | **CLI & Developer Tools** | Cross-platform packaging & shell completion conventions, large-file streaming benchmarks, long-running TUI stability benchmarks |
| **2** | **Editors & Toolchain** | Production online profiler (`pprof`-class CPU/heap/coroutine sampling & flamegraphs), DWARF crash symbolication, MCU SWD/JTAG/OpenOCD flash/debug helpers, binary-size & dependency audit reports |
| **3** | **Web & Backend Services** | Turnkey enterprise CRUD & migration/audit templates, live ACME cert hot-reload, WAF rule engine, 24h external-client (`h2load`/`curl`) chaos & protocol TCK benchmarks |
| **4** | **Databases & Storage** | Pure-Lin DuckDB client, open lakehouse table-catalog protocol (Iceberg/Catalog), dedicated time-series storage engine, columnar OLAP engine, real client (`psql`/`redis-cli`/`aws-cli`) compatibility TCKs & crash-recovery suites |
| **5** | **Cloud Native & Distributed Systems** | Kubernetes Gateway API / Envoy xDS control-plane adapters, Linux namespace/seccomp container isolation runtime, distributed workflow orchestration (Temporal/DAG-class), packet capture (PCAP), mDNS discovery, reverse tunneling daemon, programmable software router (WireGuard/Mesh) |
| **6** | **Web Frontend & WebAssembly** | Full-scale SPA routing/state/SSR showcase apps, interactive browser WebGPU demos, lightweight static-document HTML/CSS layout engine |
| **7** | **Mobile Development** | Native Android (Jetpack Compose) / iOS (SwiftUI) / OpenHarmony (ArkUI) UI bindings and end-to-end mobile app demos |
| **8** | **Desktop & GUI** | Pure-Lin native window backends (zero C windowing deps), cross-platform native IME (macOS `NSTextInputClient` / Windows TSF / Wayland `text-input-v3`), A11y focus tree, complex text shaping (HarfBuzz-class ligatures/BiDi/Emoji), GPU MSDF crisp fonts, end-to-end hardware GPU SwapChain integration |
| **9** | **Games, Graphics & Audio** | Pure-Lin video codecs (H.264/VP9/AV1), KTX2/BCn/ASTC texture compression, glTF skeletal rigging, physics CCD & joints, live frame profiler HUD, asset & logic hot-reloading, lock-free zero-GC real-time audio stress checks, SRT/NDI broadcast streaming, live Godot 4 scene verification |
| **10** | **Embedded, IoT & Industrial** | Pure-Lin BLE & common sensor drivers, configurable point-table / thing-model engine, offline Store-and-Forward compressed sync, full OPC-UA X.509 security channel, RS-485 DE/RE timing & hardware DMA, fieldbus packet sniffer & Web provisioning console, brick-proof dual-slot A/B OTA bootloader, real MCU/PLC HIL validation |
| **11** | **Data, AI & Scientific Computing** | Zero-DOM high-speed JSON path query & in-place patching (JSONPath / JSON Patch / SIMD Tape / streaming NDJSON / JSON5), GPU tensor acceleration, distributed batch/stream compute engine, agent evaluation harness, symbolic math & finite-element simulation |
| **12** | **Security & Cryptography** | Independent third-party cryptographic audits, HSM / PKCS#11 hardware security interface, SAML 2.0 (SP Metadata/XML-DSig), hardware security keys & compliance test suites |

---

## 2. Seven Long-Tail Vertical Incubation Tracks (Open to Claim)

Beyond the 12 core domains above, the following **7 vertical application & frontier tracks** are permanently open for community contributions (strictly downward `L4 → L0` dependencies, no pre-claimed package names):

| # | Vertical Track | Needed Capabilities (Generic Terminology) | Reusable Community Foundations |
| :-: | :--- | :--- | :--- |
| **1** | **AI Workflows, Evals & Robotics Simulation** | Stateful DAG workflow engine, agent evaluation & replay harness, robot kinematics & ROS2/DDS interop, lightweight physics simulation | `llm`, `mcp`, `agent`, `vmm`, `oci`, `lindb`, `physics3d`, `pointcloud`, `diagram` |
| **2** | **Financial Protocols & Accounting Ledgers** | Low-latency FIX / SBE protocol codecs, double-entry immutable accounting ledger, reconciliation & risk rule engines (technical core only) | `decimal`, `orderbook`, `lindb`, `expr`, `xlsx`, `report` |
| **3** | **Offline/Online Maps, Routing & LBS** | OSM/MVT vector tile parsing & rendering, offline road-graph routing engine, geofencing & spatial dispatch core | `geo`, `mmdb`, `ip-trie`, `pathfinding`, `gui`, `wgpu`, `lindb` |
| **4** | **Self-Hosted Collaboration, Mail & Drive** | Self-hosted mail server (MTA + IMAP4rev2/JMAP + SPF/DKIM/DMARC), self-hosted cloud drive & P2P file sync, CalDAV/CardDAV, collaborative docs | `lin-s3`, `lindb`, `smtp`, `imap`, `crdt`, `magic-mime`, `sanitize`, `edge` |
| **5** | **Lightweight Browser Core & Emulators** | Static-document HTML/CSS layout engine, deterministic retro/classic ISA emulators (NES/GBA/RISC-V), lightweight embedded scripting VM | `window`, `wgpu`, `miniaudio`, `gui`, `font`, `text`, `image`, `tls`, `expr` |
| **6** | **Zero-JVM Columnar Lakehouse & Analytics** | Open table-catalog protocol (Iceberg/Catalog), columnar OLAP query engine, distributed batch/stream compute, edge-to-cloud TSDB | `arrow`, `dataframe`, `tsdb-ring`, `lin-s3`, `storage`, `erasure`, `raft` |
| **7** | **Network Tooling, Soft Routers & Niche Verticals** | Packet capture (PCAP), mDNS discovery, reverse tunneling daemon, programmable software router; plus healthcare (HL7/FHIR/DICOM) & CAD/STEP/BIM protocols | `net-pkt`, `ip-trie`, `lin-link`, `smux`, `rudp`, `edge`, `asn1`, `xml` |

---

## 3. Bottom-Up Ecosystem Layer Matrix (`L0`–`L4`)

Dependencies strictly flow downward (`L4 → L3 → L2 → L1 → L0`), with cross-layer extensions injected via traits. Retired packages are excluded.

### L0: Official Core and Standard Library

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Compiler and Toolchain | `lin` (compiler, runtime, `lsp`, `fmt`, `test`, `bench`, `doc`), `packages` (index) | Online CPU/heap/coroutine profiling (`pprof`-class), DWARF crash symbolication, bare-metal full interrupt ABI |
| Core and Stdlib | `core` (no-OS primitives), `std` (IO, net, HTTP, JSON, crypto, concurrency, FFI, codegen) | Linux sharded `epoll`/`io_uring`/`sendfile`, non-GC page-aligned `mmap`/hugepages, GC memory backpressure |

### L1: Primitives and Pure Algorithms

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Text, IDs, and Time | `bytes`, `encoding`, `url`, `router`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| Data Formats & Fast JSON | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | Zero-DOM JSON path query & patching (JSONPath / JSON Patch / SIMD Tape), O(1) streaming NDJSON, JSON5/JSONC |
| Compression and Archive | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| Cryptography Primitives | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke`, `rsa` | Third-party security audits, HSM / PKCS#11 hardware security interface |
| Math, Net, and Algorithms | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | Symbolic math & finite-element numerical kernels |
| Concurrency, TUI, and Codegen | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2: Core Engines and Unified Abstractions

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Transport and Connections | `smart-socket`, `smart-http`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | Live 24h external-client chaos & protocol TCK suites (`h2load`/`curl`) |
| Storage and Data | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| Graphics, Font, and GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | Complex text shaping (HarfBuzz-class), GPU MSDF crisp fonts, A11y focus tree, hardware GPU SwapChain integration |
| 3D, Physics, and Compute | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC texture compression, glTF skeletal rigging, physics CCD & joints, GPU tensor acceleration, CAD/STEP geometry parsing |
| Audio and Video Core | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | Pure-Lin video codecs (H.264/VP9/AV1), zero-GC lock-free live audio stress verification, SRT/NDI broadcast streaming |
| Embedded and Locale Foundations | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | Crash-safe large COW filesystem, embedded TCP congestion control, non-GC `mmap` guest RAM, live MCU interrupt stress checks |
| Web and Mobile Bridges | `web`, `loom`, `loom-ui`, `android-bridge`, `ios-bridge`, `ohos-bridge` | Mobile native UI bindings (Compose/SwiftUI/ArkUI) & end-to-end app demos |

### L3: Domain Protocols and Middleware

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Databases, Cache, and Lakehouse | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | Pure-Lin DuckDB client, open table-catalog protocol (Iceberg/Catalog), time-series storage engine, real client compatibility TCKs |
| Messaging, Sync, and Realtime Media | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P file/state sync protocol, CalDAV/CardDAV collaboration protocols |
| Microservices, Cloud, and Networking | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS adapter, packet capture (PCAP), mDNS discovery, distributed workflow orchestration, WAF rule engine |
| Identity and Security | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0 (SP Metadata/XML-DSig) |
| Web Frameworks and Documents | `grove`, `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | Turnkey enterprise CRUD admin & migration/audit templates |
| Industrial, IoT, and Hardware Protocols | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | Configurable point-table / thing-model engine, offline Store-and-Forward sync, full OPC-UA X.509 channel, pure-Lin BLE & sensor drivers, industrial HIL & bus sniffer |
| AI, Finance, Robotics, and Verticals | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | Financial FIX/SBE protocols, double-entry accounting ledger, agent evaluation harness, robotics kinematics & ROS2/DDS, healthcare HL7/FHIR/DICOM |
| CLI, TUI, and Codegen | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| Game Utilities | `anim`, `input`, `tilemap`, `replay` | Live frame profiler HUD, asset & logic hot-reloader |

### L4: FFI Bindings, Standalone Services, and Toolchain

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| FFI: DB, Compression, and Dynload | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| FFI: Graphics, Window, and Audio | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | Pure-Lin native window backends, cross-platform native IME (macOS/Windows/Wayland) |
| FFI: Media, Engine, and Inference | `ffmpeg`, `video-hw`, `jpeg`, `webp`, `godot`, `llama`, `onnxruntime` | Live Godot 4 GDExtension scene verification |
| FFI: Virtualization and Peripherals | `kvm`, `hvf`, `pcsc`, `serial`, `ble`, `lin-tls`, `lin-grpc` | RS-485 DE/RE timing & hardware DMA, live hardware & KVM/HVF CI verification |
| Standalone Services and Systems | `edge`, `arbor`, `bastion`, `breeze`, `lindb`, `lin-redis`, `lin-s3`, `media-hub`, `acorn`, `oakbox`, `oci` | Reverse tunneling daemon, programmable software router, columnar OLAP engine, distributed batch/stream compute, Linux namespace/seccomp runtime, dual-slot brick-proof A/B OTA bootloader, self-hosted mail/drive servers, offline map navigation engine, static-document browser core, retro/ISA emulators |
| Dev Tools, IDEs, and Showcases | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin`, `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin`, and community showcases | Production profiling CLI (`pprof`-class), MCU SWD/JTAG/OpenOCD flash/debug helpers |

---

## 4. How to Fill a Gap

1. Pick any capability across the **12 industry domains**, **7 vertical incubation tracks**, or **L0–L4 matrix** above and open a [Wanted / Roadmap Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml). Co-maintaining existing repos and publishing independent competing packages are equally welcome.
2. Follow strict downward dependencies (`L4 → L3 → L2 → L1 → L0`): keep pure-Lin libraries free of C FFI, and isolate native bindings behind L2 traits.
3. Pass `lin fmt --check`, `lin check --deny-warnings`, and `lin test --no-cache` (plus `--race` and real external tool/hardware interop tests where applicable).
4. Publish to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) via `lin publish`, then open a PR adding your package under **Available** in `README.md`, `README.zh-CN.md`, `ROADMAP.md`, and `ROADMAP.zh-CN.md` (see [CONTRIBUTING.md](CONTRIBUTING.md)).

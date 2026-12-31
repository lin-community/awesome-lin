<div align="center">

# Lin Ecosystem Roadmap

Aligned with all **12 standard industry domains** in [README.md](README.md), tracking bottom-up layer status and **objective capability gaps** across the Lin community ecosystem.

English | [简体中文](ROADMAP.zh-CN.md) | [Catalog](README.md) | [Package Index](https://linlang-dev.github.io/packages/) | [Contributing](CONTRIBUTING.md)

</div>

> **Inclusion rule (matching [README.md](README.md)):**
> **Needed Capabilities** uses only **generic industry terminology** — never pre-claimed package names and never private OS-distribution roadmaps. Concrete package names are listed under **Available** only after an implementation is built and published to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/).

## Roadmap Overview

Dependencies flow strictly downward (`L4 → L3 → L2 → L1 → L0`), keeping pure-Lin cores decoupled from FFI and apps.

```text
          ┌───────────────────────────────────────────────────────────────────────┐
          │          L4 · FFI Bindings · Standalone Services · Toolchain          │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │      Native FFI       │    Services & CLIs    │     Tools & IDEs      │
          │ GPU / Window / Audio  │    Proxy / DB / S3    │   Scaffold / Audit    │
          │    DB / KVM & HVF     │    Cache / Archive    │   LSP / IDE Plugins   │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │             L3 · Domain Protocols & Middleware (Pure Lin)             │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │     Data & Cloud      │   Auth, Web & Docs    │     IoT & AI SDKs     │
          │   SQL / Redis / S3    │  JWT / OAuth2 / RBAC  │    Modbus / OPC-UA    │
          │    MQ / K8s / OTel    │   OpenAPI / Office    │   LLM / MCP / Agent   │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │          L2 · Core Engines & Unified Abstractions (Pure Lin)          │
          ├───────────────────────┬───────────────────────┬───────────────────────┤
          │     Net & Storage     │   Graphics & Media    │    Bare & Bridges     │
          │   HTTP / TLS / QUIC   │    2D / 3D / Font     │   RTOS / VMM / Bare   │
          │    gRPC / ORM / KV    │  GUI / Audio / Video  │  Web / Mobile Bridge  │
          └───────────┬───────────┴───────────┬───────────┴───────────┬───────────┘
                      │                       │                       │
                      ▼                       ▼                       ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │       L1 · Primitives & Pure Algorithms (Minimal Deps · @NoGC)        │
          │       Bytes & Text · Formats · Compress · Crypto · Math · Cache       │
          └───────────────────────────────────┬───────────────────────────────────┘
                                              │
                                              ▼
          ┌───────────────────────────────────────────────────────────────────────┐
          │        L0 · Official Core & Standard Library (linlang-dev/lin)        │
          │          lin Toolchain · packages Index · core (no-OS) · std          │
          └───────────────────────────────────────────────────────────────────────┘
```

<p align="center">**Quick jump:** [L4 FFI & Services](#l4-ffi-bindings-standalone-services-and-toolchain) · [L3 Protocols](#l3-domain-protocols-and-middleware) · [L2 Core Engines](#l2-core-engines-and-unified-abstractions) · [L1 Primitives](#l1-primitives-and-pure-algorithms) · [L0 Official Core](#l0-official-core-and-standard-library)</p>

## 1. Twelve Industry Domains: Key Needed Capabilities

Mapped 1:1 to the 12 industry domains in [README.md](README.md), summarizing capabilities currently missing or lacking live production/hardware validation:

| Industry Domain | Needed Capabilities (Generic Terminology) |
| :--- | :--- |
| **1. CLI & Developer Tools** | Cross-platform packaging/completion conventions, long-running large-TUI performance benchmarks |
| **2. Editors & Toolchain** | Production online profiler (`pprof`-class CPU/heap/coroutine sampling), DWARF crash symbolication, MCU SWD/JTAG/OpenOCD flash helpers |
| **3. Web & Backend Services** | Turnkey enterprise CRUD & migration/audit templates, ACME live cert hot-reload, 24h external-client (`h2load`/`curl`) chaos & protocol TCK benchmarks |
| **4. Databases & Storage** | Pure-Lin DuckDB client, open table-catalog protocol (Iceberg/Catalog), time-series storage engine, columnar OLAP engine, real client (`psql`/`redis-cli`/`aws-cli`) compatibility TCKs |
| **5. Cloud Native & Distributed Systems** | Kubernetes Gateway API / Envoy xDS control-plane adapters, Linux namespace/seccomp container isolation runtime, packet capture (PCAP), mDNS discovery, distributed workflow orchestration, reverse tunneling daemon, programmable software router |
| **6. Web Frontend & WebAssembly** | Full-scale SPA routing/state/SSR showcase apps, interactive browser WebGPU demos |
| **7. Mobile Development** | Native Android / iOS / OpenHarmony UI bindings and end-to-end mobile app demos |
| **8. Desktop & GUI** | Pure-Lin native window backends, cross-platform native IME (macOS/Windows/Wayland), A11y focus tree, complex text shaping (HarfBuzz-class), GPU MSDF crisp fonts, end-to-end hardware GPU SwapChain integration |
| **9. Games, Graphics & Audio** | Pure-Lin video codecs (H.264/VP9/AV1), KTX2/BCn/ASTC texture compression, glTF skeletal rigging, physics CCD & joints, live frame profiler HUD, asset hot-reloading, lock-free zero-GC real-time audio stress checks, live Godot 4 scene verification |
| **10. Embedded, IoT & Industrial** | Pure-Lin BLE & common sensor drivers, configurable point-table / thing-model engine, offline Store-and-Forward sync, full OPC-UA X.509 security channel, RS-485 DE/RE timing & hardware DMA, real MCU/PLC hardware-in-the-loop (HIL) validation |
| **11. Data, AI & Scientific Computing** | GPU tensor acceleration, distributed batch/stream compute engine, financial FIX protocol, double-entry accounting ledger, agent evaluation harness |
| **12. Security & Cryptography** | Third-party cryptographic audits, HSM / PKCS#11 hardware security interface, SAML 2.0 |

---

## 2. Bottom-Up Ecosystem Layer Matrix (`L0`–`L4`)

Dependencies strictly flow downward (`L4 → L3 → L2 → L1 → L0`), with cross-layer extensions injected via traits. Retired packages are excluded.

### L0: Official Core and Standard Library

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Compiler and Toolchain | `lin` (compiler, runtime, `lsp`, `fmt`, `test`, `bench`, `doc`), `packages` (index) | Online CPU/heap/coroutine profiling (`pprof`-class), DWARF crash symbolication |
| Core and Stdlib | `core` (no-OS primitives), `std` (IO, net, HTTP, JSON, crypto, concurrency, FFI, codegen) | Linux sharded `epoll`/`io_uring`/`sendfile`, GC memory backpressure |

### L1: Primitives and Pure Algorithms

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Text, IDs, and Time | `bytes`, `encoding`, `url`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| Data Formats | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | — |
| Compression and Archive | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| Cryptography Primitives | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke` | Third-party security audits, HSM / PKCS#11 interface |
| Math, Net, and Algorithms | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | — |
| Concurrency, TUI, and Codegen | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2: Core Engines and Unified Abstractions

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Transport and Connections | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | Live 24h external-client chaos & protocol TCK suites |
| Storage and Data | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| Graphics, Font, and GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | Complex text shaping (HarfBuzz-class), GPU MSDF fonts, A11y focus tree, hardware GPU SwapChain integration |
| 3D, Physics, and Compute | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC texture compression, glTF skeletal rigging, physics CCD & joints, GPU tensor acceleration |
| Audio and Video Core | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | Pure-Lin video codecs (H.264/VP9/AV1), zero-GC lock-free live audio stress verification |
| Embedded and Locale Foundations | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | Embedded TCP congestion control, live MCU hardware timer & interrupt validation |
| Web and Mobile Bridges | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | Mobile native UI bindings & end-to-end app demos |

### L3: Domain Protocols and Middleware

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Databases, Cache, and Object Storage | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | Pure-Lin DuckDB client, open table-catalog protocol (Iceberg/Catalog), time-series storage engine |
| Messaging and Realtime Media | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P file/state sync protocol |
| Microservices, Cloud, and Networking | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS adapter, packet capture (PCAP), mDNS discovery, distributed workflow orchestration |
| Identity and Security | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0 |
| Web Frameworks and Documents | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | Double-entry accounting ledger, turnkey CRUD admin & audit templates |
| Industrial, IoT, and Hardware Protocols | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | Configurable point-table / thing-model engine, offline Store-and-Forward sync, full OPC-UA X.509 channel, pure-Lin BLE & sensor drivers, industrial HIL suites |
| AI, Rules, and Finance Protocols | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | Financial FIX protocol, agent evaluation harness |
| CLI, TUI, and Codegen | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| Game Utilities | `anim`, `input`, `tilemap`, `replay` | Live frame profiler HUD, asset hot-reloader |

### L4: FFI Bindings, Standalone Services, and Toolchain

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| FFI: DB, Compression, and Dynload | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| FFI: Graphics, Window, and Audio | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | Pure-Lin native window backends, cross-platform native IME (macOS/Windows/Wayland) |
| FFI: Media, Engine, and Inference | `ffmpeg`, `video-hw`, `jpeg`, `webp`, `godot`, `llama`, `onnxruntime` | Live Godot 4 GDExtension scene verification |
| FFI: Virtualization and Peripherals | `kvm`, `hvf`, `pcsc`, `serial`, `ble`, `lin-tls`, `lin-grpc` | RS-485 DE/RE timing & hardware DMA, live hardware CI verification |
| Standalone Services and Tools | `edge`, `arbor`, `bastion`, `breeze`, `lindb`, `lin-redis`, `lin-s3`, `media-hub`, `acorn`, `oakbox`, `oci` | Reverse tunneling daemon, programmable software router, columnar OLAP engine, distributed batch/stream compute, Linux namespace/seccomp runtime, self-hosted mail/drive servers |
| Dev Tools, IDEs, and Showcases | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin`, `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin`, and community showcases | Production profiling CLI, MCU flash/debug helpers |

---

## 3. How to Fill a Gap

1. Pick any capability under **Needed Capabilities** above or open/claim a [Wanted / Roadmap Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml). Co-maintaining existing repos and publishing independent competing packages are equally welcome.
2. Follow strict downward dependencies (`L4 → L3 → L2 → L1 → L0`): keep pure-Lin libraries free of C FFI, and isolate native bindings behind L2 traits.
3. Pass `lin fmt --check`, `lin check --deny-warnings`, and `lin test --no-cache` (plus `--race` and real external tool/hardware interop tests where applicable).
4. Publish to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) via `lin publish`, then open a PR adding your package under **Available** in `README.md`, `README.zh-CN.md`, `ROADMAP.md`, and `ROADMAP.zh-CN.md` (see [CONTRIBUTING.md](CONTRIBUTING.md)).

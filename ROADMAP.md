# Lin Ecosystem Roadmap

Bottom-up layer status and **open capability gaps** across the Lin community ecosystem.

English | [简体中文](ROADMAP.zh-CN.md) | [Catalog](README.md) | [Package Index](https://linlang-dev.github.io/packages/) | [Contributing](CONTRIBUTING.md)

> **Naming rule (matching [README.md](README.md)):**
> The **Needed Capabilities** column lists only **generic industry capabilities** — never pre-claimed package names. Concrete package names are listed under **Available** only after an implementation is built and published to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/).

## Roadmap Overview

<img src="roadmap/ecosystem-pyramid.en.svg" alt="Lin Ecosystem Layer Pyramid" width="100%">

## 1. Bottom-Up Ecosystem Layer Matrix

Dependencies strictly flow downward (`L4 → L3 → L2 → L1 → L0`), with cross-layer extensions injected via traits. Retired packages are excluded.

### L0: Official Core and Standard Library

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Compiler and Toolchain | `lin` (compiler, runtime, `lsp`, `fmt`, `test`, `bench`, `doc`), `packages` (index) | Online CPU/heap/coroutine profiling (`pprof`-class), DWARF crash symbolication, bare-metal linker/interrupt ergonomics |
| Core and Stdlib | `core` (no-OS primitives), `std` (IO, net, HTTP, JSON, crypto, concurrency, FFI, codegen) | Linux sharded `epoll`/`io_uring`/`sendfile`, non-GC page-aligned `mmap`/hugepages, GC memory backpressure |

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
| Transport and Connections | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | Live 24h chaos & external client TCK suites (`h2load`/`curl`) |
| Storage and Data | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| Graphics, Font, and GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | Complex text shaping (HarfBuzz-class), GPU MSDF fonts, A11y focus tree, hardware GPU SwapChain integration |
| 3D, Physics, and Compute | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | KTX2/BCn/ASTC texture compression, glTF skeletal rigging, physics CCD & joints, GPU tensor acceleration |
| Audio and Video Core | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | Pure-Lin video codecs (H.264/VP9/AV1), zero-GC lock-free live audio stress verification |
| Bare-Metal, Kernel, and Locale | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | Crash-safe TB-scale COW filesystem, bare-metal TCP congestion control (Window Scale/SACK/BBR), non-GC `mmap` guest RAM |
| Web and Mobile Bridges | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | Mobile native UI bindings & end-to-end app demos |

### L3: Domain Protocols and Middleware

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Databases, Cache, and Object Storage | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | Pure-Lin DuckDB client, open table-catalog protocol (Iceberg/Catalog), time-series storage engine |
| Messaging and Realtime Media | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | P2P file/state sync protocol |
| Microservices, Cloud, and Networking | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | Kubernetes Gateway API / xDS adapter, packet capture (PCAP), mDNS discovery, distributed workflow orchestration |
| Identity and Security | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | SAML 2.0 |
| Web Frameworks and Documents | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | Double-entry accounting ledger, turnkey CRUD admin & audit templates |
| Industrial, IoT, and Hardware Protocols | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | Configurable point-table / thing-model engine, offline Store-and-Forward sync, full OPC-UA X.509 channel, pure-Lin BLE & sensor drivers, robotics / fieldbus HIL suites |
| AI, Rules, and Finance Protocols | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | Financial FIX protocol, agent evaluation harness |
| CLI, TUI, and Codegen | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| Game Utilities | `anim`, `input`, `tilemap`, `replay` | Live frame profiler HUD, asset hot-reloader |

### L4: FFI Bindings

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Dynamic Loading, DB, and Compression | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| Graphics, Window, and Audio | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | Pure-Lin native window backends, cross-platform native IME (macOS/Windows/Wayland) |
| Media and Image Codecs | `ffmpeg`, `video-hw`, `jpeg`, `webp` | — |
| Game Engine and AI Inference | `godot`, `llama`, `onnxruntime` | Live Godot 4 GDExtension scene verification |
| Virtualization and Hardware Peripherals | `kvm`, `hvf`, `pcsc`, `serial`, `ble` | Real `/dev/kvm` & signed Apple HVF boot CI, RS-485 DE/RE timing & hardware DMA |
| External Community Bindings | `lin-tls`, `lin-grpc` | — |

### L4: Standalone Systems and Services

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Gateway, Framework, and Security | `edge`, `arbor`, `bastion`, `breeze` | Reverse tunneling / NAT traversal daemon, programmable software router |
| Database, Cache, and Object Storage | `lindb`, `lin-redis`, `lin-s3` | Columnar OLAP engine, distributed batch/stream compute engine |
| Media, Archive, and Sandbox Tools | `media-hub`, `acorn`, `oakbox` | — |
| Kernel and Container Runtime | `lin-os`, `oci` | Linux namespace/seccomp runtime, brick-proof A/B OTA bootloader, real hardware/QEMU boot |
| Collaboration, Maps, and Client Apps | — | Self-hosted mail/drive servers, offline map/routing engine, web layout/browser engine |

### Toolchain, IDE, and Showcase

| Category | Available | Needed Capabilities |
| :--- | :--- | :--- |
| Dev Tools and Codegen | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin` | Production profiling CLI (`pprof`-class), MCU SWD/JTAG/OpenOCD flash helper |
| Editors, Templates, and Meta Repos | `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` | — |
| Community Showcases | `api-gateway-example`, `ruoyi-lin`, `local-ai-desk`, `ops-tui`, `grove-pulse`, `secure-core-multiplatform`, `edge-aiot-replay`, `voxel-craft`, `stage3d-sandbox`, `iron-bastion`, `jump-quest`, `media-pdf-studio`, `neon-survivor-2d` | — |
| External Showcases | `arena`, `synth`, `pixel`, `lin-godot`, `tower`, `scope`, `rv32`, `type` | — |

## 2. How to Fill a Gap

1. Pick any capability under **Needed Capabilities** above or open/claim a [Wanted / Roadmap Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml). Co-maintaining existing repos and publishing independent competing packages are equally welcome.
2. Follow strict downward dependencies (`L4 → L3 → L2 → L1 → L0`): keep pure-Lin libraries free of C FFI, and isolate native bindings behind L2 traits.
3. Pass `lin fmt --check`, `lin check --deny-warnings`, and `lin test --no-cache` (plus `--race` and real external tool/hardware interop tests where applicable).
4. Publish to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) via `lin publish`, then open a PR moving the fulfilled capability into **Available** in `README.md`, `README.zh-CN.md`, `ROADMAP.md`, and `ROADMAP.zh-CN.md` (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## 3. Links and Contributing

- **Catalog & Contributing**: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [Package Index](https://linlang-dev.github.io/packages/) · [Claim / Proposal Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)

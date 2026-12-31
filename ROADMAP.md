# Lin Ecosystem Roadmap

Bottom-up layer status and planned work across Lin community packages, standalone systems, and tooling.

English | [简体中文](ROADMAP.zh-CN.md) | [Catalog](README.md) | [Package Index](https://linlang-dev.github.io/packages/) | [Contributing](CONTRIBUTING.md)

## Roadmap Overview

<img src="roadmap/ecosystem-pyramid.en.svg" alt="Lin Ecosystem Layer Pyramid" width="100%">

## 1. Bottom-Up Ecosystem Layer Matrix

Dependencies strictly flow downward (`L4 → L3 → L2 → L1 → L0`), with cross-layer extensions injected via traits. Retired packages are excluded; standalone systems and pure-Lin libraries use their finalized short names.

### L0: Official Core and Standard Library

| Category | Available | Planned |
| :--- | :--- | :--- |
| Compiler and Toolchain | `lin` (compiler, runtime, `lsp`, `fmt`, `test`, `bench`, `doc`), `packages` (index) | — |
| Core and Stdlib | `core` (no-OS primitives), `std` (IO, net, HTTP, JSON, crypto, concurrency, FFI, codegen) | — |

### L1: Primitives and Pure Algorithms

| Category | Available | Planned |
| :--- | :--- | :--- |
| Text, IDs, and Time | `bytes`, `encoding`, `url`, `uuid`, `ulid`, `semver`, `glob`, `regex`, `diff`, `tzdb`, `cron`, `text-rope`, `ua`, `validator`, `sanitize`, `magic-mime` | — |
| Data Formats | `toml`, `yaml`, `csv`, `xml`, `msgpack`, `protobuf`, `cbor`, `json-schema` | — |
| Compression and Archive | `gzip`, `lz4`, `brotli`, `zstd-pure`, `tar`, `zip` | — |
| Cryptography Primitives | `asn1`, `gm`, `pqc`, `argon2`, `blake3`, `hpke` | — |
| Math, Net, and Algorithms | `decimal`, `vecmath`, `linalg`, `noise`, `pathfinding`, `ecs`, `ip-trie`, `erasure`, `net-pkt`, `raft` | — |
| Concurrency, TUI, and Codegen | `cache`, `resilience`, `supervisor`, `table`, `progress`, `vt100`, `gen-kit`, `bridge-core` | — |

### L2: Core Engines and Unified Abstractions

| Category | Available | Planned |
| :--- | :--- | :--- |
| Transport and Connections | `smart-socket`, `smart-http`, `router`, `tls`, `tlcp`, `ws`, `grpc`, `quic`, `rudp`, `smux`, `lin-link`, `webrtc` | — |
| Storage and Data | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt`, `arrow`, `orderbook` | — |
| Graphics, Font, and GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime`, `geo` | — |
| 3D, Physics, and Compute | `gltf`, `render3d`, `physics2d`, `physics3d`, `tensor`, `pointcloud` | — |
| Audio and Video Core | `audio`, `audio-mixer`, `mp3`, `media`, `video`, `player` | — |
| Bare-Metal, Kernel, and Locale | `fs-bare`, `net-bare`, `rtos`, `vmm`, `i18n`, `pinyin` | — |
| Web and Mobile Bridges | `web`, `loom`, `loom-ui`, `grove`, `android-bridge`, `ios-bridge`, `ohos-bridge` | — |

### L3: Domain Protocols and Middleware

| Category | Available | Planned |
| :--- | :--- | :--- |
| Databases, Cache, and Object Storage | `postgres`, `mysql`, `mongo`, `redis`, `memcached`, `clickhouse`, `s3`, `search`, `migrate` | `table-catalog`, `lin-tsdb` |
| Messaging and Realtime Media | `kafka`, `nats`, `amqp`, `mqtt`, `smart-mqtt`, `engine-io`, `socket-io`, `webhook`, `queue`, `rtsp`, `gb28181` | `p2p-sync`, pure-Lin video codec (H.264/VP9/AV1) |
| Microservices, Cloud, and Networking | `service`, `config`, `flags`, `etcd`, `nacos`, `k8s`, `aws`, `prometheus`, `otel`, `dns`, `smtp`, `imap`, `ssh`, `acme`, `git`, `fsnotify`, `cmdkit`, `sysinfo`, `mmdb`, `cdp`, `dotenv` | `pcap`, `mdns`, `workflow` |
| Identity and Security | `jwt`, `oauth2`, `auth-extra`, `webauthn`, `authz`, `ldap`, `keyring`, `captcha` | `saml` |
| Web Frameworks and Documents | `web-kit`, `openapi`, `graphql`, `markdown`, `highlight`, `ssg`, `pdf`, `pdf-gen`, `xlsx`, `docx`, `pptx`, `chart`, `report`, `barcode` | `ledger` |
| Industrial, IoT, and Hardware Protocols | `coap`, `modbus`, `can`, `tsdb-ring`, `mcu-hal`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816` | `robotics`, `sim-env` |
| AI, Rules, and Finance Protocols | `llm`, `mcp`, `agent`, `tiktoken`, `expr` | `agent-harness`, `fix-proto` |
| CLI, TUI, and Codegen | `ansi`, `prompt`, `tui`, `repl`, `faker`, `cli-gen`, `derive` | — |
| Game Utilities | `anim`, `input`, `tilemap`, `replay` | — |

### L4: FFI Bindings

| Category | Available | Planned |
| :--- | :--- | :--- |
| Dynamic Loading, DB, and Compression | `dynload`, `sqlite`, `duckdb`, `zstd` | — |
| Graphics, Window, and Audio | `window`, `glfw`, `dialogs`, `grove-webview`, `wgpu`, `gfx-ffi`, `raylib`, `sdl3`, `openal`, `miniaudio` | — |
| Media and Image Codecs | `ffmpeg`, `video-hw`, `jpeg`, `webp` | — |
| Game Engine and AI Inference | `godot`, `llama`, `onnxruntime` | — |
| Virtualization and Hardware Peripherals | `kvm`, `hvf`, `pcsc`, `serial`, `ble` | — |
| External Community Bindings | `lin-tls`, `lin-grpc` | — |

### L4: Standalone Systems and Services

| Category | Available | Planned |
| :--- | :--- | :--- |
| Gateway, Framework, and Security | `edge`, `arbor`, `bastion`, `breeze` | `lin-tunnel`, `lin-router` |
| Database, Cache, and Object Storage | `lindb`, `lin-redis`, `lin-s3` | `lin-olap`, `lin-compute` |
| Media, Archive, and Sandbox Tools | `media-hub`, `acorn`, `oakbox` | — |
| Kernel and Container Runtime | `lin-os`, `oci` | — |
| Collaboration, Maps, and Client Apps | — | `lin-mail`, `lin-drive`, `lin-maps-nav`, `lin-commerce-lbs`, `lin-emu`, `lin-browser-core` |

### Toolchain, IDE, and Showcase

| Category | Available | Planned |
| :--- | :--- | :--- |
| Dev Tools and Codegen | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin` | — |
| Editors, Templates, and Meta Repos | `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` | — |
| Maintained Showcases | `api-gateway-example`, `ruoyi-lin`, `local-ai-desk`, `ops-tui`, `grove-pulse`, `secure-core-multiplatform`, `edge-aiot-replay`, `voxel-craft`, `stage3d-sandbox`, `iron-bastion`, `jump-quest`, `media-pdf-studio`, `neon-survivor-2d` | — |
| External Showcases | `arena`, `synth`, `pixel`, `lin-godot`, `tower`, `scope`, `rv32`, `type` | — |

## 2. Ecosystem Capability Gaps & How to Fill Them

Over 243 active community packages are published on `linlang-dev/packages` against the `Lin 0.22.0-rc.2` baseline. To move from "compiles and passes unit tests" to real-world production maturity, the community still has concrete capability gaps across four areas:

| Area | Concrete Missing Capabilities | Suggested Ways to Contribute |
| :--- | :--- | :--- |
| **Runtime, Profiling & Bare-Metal** | Online CPU/heap/coroutine profiler (`pprof`-equivalent), DWARF crash symbolication, non-GC page-aligned `mmap`/hugepage bindings, real hardware/QEMU/KVM/HVF boot & interrupt validation, TB-scale crash-safe filesystem, full TCP congestion control in bare-metal stacks | Build standalone profiler/diagnostics packages, add QEMU/KVM/HVF hardware smoke tests, or file minimal compiler/runtime RFCs upstream in `linlang-dev/lin` |
| **Cloud-Native, Web & Enterprise CRUD Delivery** | Production real-client TCK & 24h chaos benchmarks (`h2load`/`psql`/`redis-cli`/`aws-cli`), Kubernetes Gateway API / xDS control-plane adapters, ACME live cert hot-reload, turnkey CRUD delivery patterns (migrations, RBAC/audit, job scheduling, OpenAPI/admin templates), pure-Lin DuckDB client | Contribute reproducible interop/chaos test suites, K8s/xDS adapters, CRUD starter kits, or pure-Lin protocol clients |
| **Desktop, GUI, Graphics & Games** | Hardware GPU SwapChain (Metal/Vulkan/DX12/WebGPU) wired end-to-end into GUI/3D, cross-platform native IME (macOS/Windows/Wayland) & A11y, complex text shaping + GPU MSDF fonts, lock-free zero-GC real-time audio verification, KTX2/BCn texture compression, glTF skeletal animation, physics CCD/joints, pure-Lin video codecs (H.264/VP9/AV1) | Wire real GPU/window backends, add native IME/shaping/MSDF modules, submit live Godot/wgpu examples, or implement pure-Lin codecs |
| **Embedded, IoT & Industrial** | Real MCU flashing & hardware-in-the-loop tests (STM32/ESP32/CH32V/RP2040/RK3588), hardware DMA & RS-485 DE/RE timing, configurable point-table / thing-model engine, offline Store-and-Forward sync, full OPC-UA X.509 security channel, pure-Lin BLE/sensor drivers, brick-proof A/B OTA bootloader | Contribute board startup/DMA drivers, point-table & Store-and-Forward packages, real PLC/simulator HIL suites, or pure-Lin sensor drivers |

**How to contribute:**
1. Pick a gap above or open/claim a [Wanted / Roadmap Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) (co-maintaining existing repos and publishing independent competing packages are equally welcome).
2. Build on downward-only layer dependencies (`L4 → L3 → L2 → L1 → L0`), keeping pure-Lin code free of C FFI and isolating native bindings behind L2 traits.
3. Pass `lin fmt --check`, `lin check --deny-warnings`, `lin test --no-cache` (plus `--race` and real external interop checks where applicable).
4. Publish via `lin publish` to [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) and open a PR updating `README.md` and `README.zh-CN.md` (see [CONTRIBUTING.md](CONTRIBUTING.md)).

## 3. Detailed Docs and Contributing

- **Catalog and Contributing**: [README.md](README.md) · [README.zh-CN.md](README.zh-CN.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [Claim / Proposal Issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml)
- **Domain Plans (`roadmap/`, written in Chinese with bilingual technical terms)**:
  - [01 Microservices, Cloud, and Distributed Storage](roadmap/01-microservices-cloud.md)
  - [02 Lin-OS, RTOS, and Virtualization](roadmap/02-lin-os-virtualization.md)
  - [03 Industrial, Energy, Marine, and Automotive](roadmap/03-industrial-iot-edge.md)
  - [04 AV, Live Streaming, GB28181, and RTC](roadmap/04-av-live-rtc.md)
  - [05 Games, 3D, GPU, and Windowing](roadmap/05-games-3d-creative.md)
  - [06 Office, BI, and Reporting](roadmap/06-office-bi-workspace.md)
  - [07 Long-Tail Incubator and Future Verticals](roadmap/07-longtail-incubator.md)
- **Library and System Design Cards (`roadmap/cards/`)**:
  - Microservices and Frameworks: [service-kit-and-lb](roadmap/cards/service-kit-and-lb.md) · [grpc-smart-socket-and-nacos](roadmap/cards/grpc-smart-socket-and-nacos.md) · [tram-framework](roadmap/cards/tram-framework.md) · [quic-and-http3](roadmap/cards/quic-and-http3.md) · [middleware-b-to-a-batch](roadmap/cards/middleware-b-to-a-batch.md) · [auth-otel-cbor-stack](roadmap/cards/auth-otel-cbor-stack.md) · [c-tier-clearance-and-l1-b-upgrade](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md)
  - Standalone Systems: [lin-edge-v02](roadmap/cards/lin-edge-v02.md) · [lin-s3-rustfs-minio](roadmap/cards/lin-s3-rustfs-minio.md) · [lindb-and-lin-redis-v02](roadmap/cards/lindb-and-lin-redis-v02.md) · [lin-bastion-v02](roadmap/cards/lin-bastion-v02.md) · [lin-os-rtos-and-vmm](roadmap/cards/lin-os-rtos-and-vmm.md) · [iot-media-hub-v02-and-webrtc](roadmap/cards/iot-media-hub-v02-and-webrtc.md)
  - Industrial, Media, Graphics, and Office: [industrial-protocols-stack](roadmap/cards/industrial-protocols-stack.md) · [gb28181-full-stack](roadmap/cards/gb28181-full-stack.md) · [game-gpu-window-stack](roadmap/cards/game-gpu-window-stack.md) · [xlsx-v02-enterprise](roadmap/cards/xlsx-v02-enterprise.md) · [chart-svg-icons-report](roadmap/cards/chart-svg-icons-report.md) · [office-docx-pptx-crdt-diagram](roadmap/cards/office-docx-pptx-crdt-diagram.md)

# Lin Ecosystem Roadmap

Bottom-up layer status and planned work across Lin community packages, standalone systems, and tooling.

English | [简体中文](ROADMAP.zh-CN.md) | [Catalog](README.md) | [Package Index](https://linlang-dev.github.io/packages/) | [Contributing](CONTRIBUTING.md)

## Roadmap Overview

```mermaid
flowchart TD
    subgraph L4["L4 Showcases & Flagship Systems"]
        S4["edge/tram/bastion/lindb/lin-redis/lin-s3/media-hub/lin-os/oci"]
        F4["L4 FFI: dynload/wgpu/window/raylib/sdl3/ffmpeg/kvm/hvf/sqlite"]
        P4["Planned: lin-olap/lin-tunnel/lin-mail/lin-drive/lin-emu"]
        S4 ~~~ F4 ~~~ P4
    end
    subgraph L3["L3 Domain Protocols & Middleware"]
        direction LR
        M3A["DB/MQ/Cloud/Sec/IoT/AI/Office"]
        P3["Planned: workflow/ledger/saml/pcap/robotics"]
    end
    subgraph L2["L2 Core Engines & Abstractions"]
        E2["smart-socket/smart-http/tls/tlcp/grpc/quic/ws · storage/db/orm/gui-kit/loom/grove/vmm/rtos"]
        P2["Planned: arrow/geo/tensor/orderbook"]
        E2 ~~~ P2
    end
    subgraph L1["L1 Primitives & Pure Algorithms"]
        direction LR
        B1A["bytes/formats"]; B1B["compress/crypto"]; B1C["math/erasure/raft"]; B1D["cache/resilience"]
    end
    subgraph L0["L0 Official Foundation (lin compiler / core / std / packages)"]
        direction LR
        O1["lin compiler & runtime"]; O2["core no-OS primitives"]; O3["std library (IO/net/async)"]; O4["packages official index"]
    end
    L4 --> L3 --> L2 --> L1 --> L0
    P4 -.-> L3
    P2 -.-> L1
    classDef planned stroke-dasharray: 5 5
    class P4,P3,P2 planned
```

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
| Storage and Data | `storage`, `db`, `sql-builder`, `orm`, `kv`, `vec-index`, `dataframe`, `crdt` | `arrow`, `orderbook` |
| Graphics, Font, and GUI | `draw2d`, `image`, `font`, `text`, `gui`, `gui-kit`, `svg`, `icons`, `diagram`, `ime` | `geo` |
| 3D, Physics, and Compute | `gltf`, `render3d`, `physics2d`, `physics3d` | `tensor`, `pointcloud` |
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
| Gateway, Framework, and Security | `edge`, `tram`, `bastion` | `lin-tunnel`, `lin-router` |
| Database, Cache, and Object Storage | `lindb`, `lin-redis`, `lin-s3` | `lin-olap`, `lin-compute` |
| Media and IoT Hub | `media-hub` | — |
| Kernel and Container Runtime | `lin-os`, `oci` | — |
| Collaboration, Maps, and Client Apps | — | `lin-mail`, `lin-drive`, `lin-maps-nav`, `lin-commerce-lbs`, `lin-emu`, `lin-browser-core` |

### Toolchain, IDE, and Showcase

| Category | Available | Planned |
| :--- | :--- | :--- |
| Dev Tools and Codegen | `create-lin`, `bindgen`, `dts`, `lin-audit`, `vite-plugin-lin` | — |
| Editors, Templates, and Meta Repos | `tree-sitter-lin`, `zed-lin`, `intellij-lin`, `lin.nvim`, `lin-pkg-template`, `skills`, `awesome-lin` | — |
| Maintained Showcases | `api-gateway-example`, `ruoyi-lin`, `local-ai-desk`, `ops-tui`, `grove-pulse`, `secure-core-multiplatform`, `edge-aiot-replay`, `voxel-craft`, `stage3d-sandbox`, `iron-bastion`, `jump-quest`, `media-pdf-studio`, `neon-survivor-2d` | — |
| External Showcases | `arena`, `synth`, `pixel`, `lin-godot`, `tower`, `scope`, `rv32`, `type` | — |

## 2. Near-Term Priorities

- Re-verify packages against the `Lin 0.22.0` release and publish queued and updated repositories to `linlang-dev/packages` in topological order (`dynload` and lower-layer libraries before protocols and standalone systems).
- Expand live interoperability testing against external tools and runtimes (`curl`, `psql`, `redis-cli`, `aws-cli`, `ffmpeg`, LibreOffice, QEMU/KVM/HVF, live GPU/window backends, and hardware peripherals).
- Implement planned additions strictly bottom-up (`L2 → L3 → L4`), stabilizing columnar, spatial, tensor, and matching-engine contracts before building upper-layer protocols and standalone systems.
- Keep three distinct repository tracks cleanly separated — libraries, standalone systems, and showcases — with strict acyclic downward dependencies.
- Build a unified documentation portal powered by `ssg` to host ecosystem layer indexes, API docs, and runnable examples.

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

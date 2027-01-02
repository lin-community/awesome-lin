<div align="center">

# Awesome Lin

A curated list of **Lin** packages, tools, showcase projects, and **missing ecosystem pieces** — combining a classic `awesome` directory with an industry-wide *Are We Ready Yet?* snapshot.

[![Lin](https://img.shields.io/badge/Lin-linlang--dev%2Flin-007ACC?style=flat-square)](https://github.com/linlang-dev/lin)
[![Package Index](https://img.shields.io/badge/Packages-linlang--dev%2Fpackages-2E8B57?style=flat-square)](https://linlang-dev.github.io/packages/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue?style=flat-square)](LICENSE)

[**Website**](https://linlang-dev.github.io/lin/) · [**User Guide**](https://linlang-dev.github.io/lin/guide/) · [**API Docs**](https://linlang-dev.github.io/lin/docs/) · [**Package Index**](https://linlang-dev.github.io/packages/) · [**2D Roadmap**](ROADMAP.md) · [**Wanted Issues**](https://github.com/lin-community/awesome-lin/issues)

English | [简体中文](README.zh-CN.md)

</div>

---

> **How this differs from `packages`:**
> [`packages`](https://linlang-dev.github.io/packages/) is the official, complete package registry and source of truth for versions (`lin search` / `lin add` / `lin publish`).
> **This repository** is organized by **standard industry domains** to reflect Lin's full-stack ambition — showing both what exists today and what is **still missing** (including empty fields), so contributors can clearly see where to make an impact.

## Ecosystem Goals & Acceptance Criteria

Lin is positioned as **one concise language for full-stack native development**: GC + value semantics by default, fast compilation, a single pure-Native backend, zero external toolchains, multi-target cross-compilation, with `unsafe` / `@NoGC` / `bare` / FFI as opt-in escape hatches. The domains and Wanted priorities in this list follow that positioning rather than chasing breadth for its own sake.

- **End-to-end mainline**: a real full-stack path must work and be deployable in pure Lin — server-side HTTP gateway/API (`std.http`, `router`), frontend (`web`, `loom`), realtime connections (`ws`), databases (`postgres`, `mysql`, `mongo`, `redis`, `s3`), serialization (`std.json`, `protobuf`, `yaml`, `toml`, `csv`, `msgpack`), security & compression (`std.crypto`, `std.tls`, `jwt`, `gzip`, `tar`), and observability (`prometheus`, `otel`). Acceptance is a runnable end-to-end example, not just "the package compiles".
- **Coverage aligned with strengths**: prioritize Wanted items directly tied to Lin's strengths (web/backend, databases, protocols, serialization, compression, observability, embedded, cross-platform bridges); avoid chasing every domain and avoid duplicating what `std` already provides.
- **Consistent quality gate**: a usable package passes `lin fmt --check`, `lin check --deny-warnings`, and `lin test --no-cache`, respects the pure-Lin boundary (FFI packages keep the corresponding pure-Lin target listed), and ships a clear README, examples, and tests; versions and releases live in [`packages`](https://linlang-dev.github.io/packages/).
- **Open community growth**: stabilize and publish packages that already cover a capability, prefer shared foundation packages over duplicate implementations, and welcome co-maintainers or independent competing packages on [`packages`](https://linlang-dev.github.io/packages/).

**Non-goals**: `std` stays a minimal set of general-purpose syscalls/APIs so pure Lin remains the default; Lin avoids HKT, type-level computation, macro systems, class inheritance, multi-track ownership, and RAII `Drop` (see [Lin design decisions](https://github.com/linlang-dev/lin/blob/main/docs/decisions.md)).

---

## Are We Ready Yet?

Rated conservatively by **ecosystem maturity** (not just compiler target support). Click any domain to jump to its available items and wanted list:

| Industry Domain | Status | What Works Today | Key Missing Pieces |
| :--- | :---: | :--- | :--- |
| [**CLI & Developer Tools**](#cli--developer-tools) | 🟢 Usable | Standalone binaries, `std.cli`/`fs`/`path`/`json`/`log`, `stdio`, `console`, `cli-gen`, `ansi`, `table`, `progress`, `prompt`, `tui`, `vt100`, `repl`, `git`, `acorn`, `create-lin`, `ssg`, `faker`, `dotenv`, `config`, `toml`, `yaml`, `csv`, `cbor`, `glob`, `regex`, `semver`, `uuid`, `ulid` | — |
| [**IDE, Editors & Toolchain**](#editors--tooling) | 🟢 Usable | Built-in `lin lsp`, `fmt`, `test`, `bench`, `doc`, `lint`, `audit`, `fix`, `spec`, `semver-check`, `toolchain`, `self update`, `packages` (`--pure`), `derive`, `gen-kit`, `bridge-core`, `bindgen`, `lin-audit`, `cdp`, `tree-sitter-lin`, `lin-pkg-template`, `skills`, `lin.nvim`, `zed-lin`, `intellij-lin`, DWARF debugging, VS Code extension | — |
| [**Web & Backend Services**](#web--backend-services) | 🟢 Usable | `std.http`/`net`/`tls` (native HTTPS/SSE/Hijack), M:N coroutines, IOCP/epoll/kqueue, zero-libc static Linux, `router`, `url`, `ws`, `engine-io`, `socket-io`, `rudp`, `smart-socket`, `smart-http`, `smart-mqtt`, `quic`, `webrtc`, `lin-link`, `ua`, `webhook`, `jwt`, `grove` (32 pure-Lin modules), `web-kit`, `arbor`, `edge`, `openapi`, `graphql`, `tls` (pure-Lin TLS 1.3), `grpc` (pure-Lin HTTP/2 & gRPC), `lin-tls` / `lin-grpc` (FFI) | — |
| [**Web Frontend & WebAssembly**](#web-frontend--webassembly) | 🟢 Usable | WASM32 & ES Module JS (`.mjs`) outputs, `vite-plugin-lin`, `dts` (TypeScript `.d.ts` generator), `web` (DOM/Canvas/Fetch/Audio + SSR), `loom` (zero-VDOM Vapor-style reactive UI framework + `.loom` SFC), `loom-ui` (responsive Web UI components), live demos (`Lin Arena`, `Lin Synth`, `Pixel Studio`) | — |
| [**Games, Graphics & Audio**](#games-graphics--audio) | 🟢 Usable | `--shared`/`--static`, zero-JIT `.lbc` hot updates, `std.ffi`, `std.gen`, `vecmath`, `draw2d`, `image`, `barcode`, `geo`, `gltf`, `render3d`, `physics3d`, `pointcloud`, `media`, `video` (VP8 & H.264 parser), `player`, `rtsp`, `gb28181`, `media-hub`, `ecs`, `physics2d`, `pathfinding`, `noise`, `tilemap`, `anim`, `input`, `replay`, `audio`, `mp3`, `audio-mixer`, `raylib`, `sdl3`, `wgpu`, `gfx-ffi`, `ffmpeg`, `video-hw`, `godot`, `webp`, `jpeg`, `openal`, `miniaudio` (see `Parcel Shift`, `Mosslight Defense`) | Pure-Lin video codecs (H.264/VP9/AV1) |
| [**Embedded, IoT & Bare-Metal**](#embedded-iot--bare-metal) | 🟢 Usable | `bare` mode, `core.*`, RV32/64 & Cortex-M firmware, `draw2d` (`@NoGC`), `mcu-hal`, `fs-bare`, `net-bare`, `rtos`, `vmm`, `kvm` / `hvf` (FFI), `lin-os`, `mqtt`, `coap`, `modbus`, `can`, `opcua`, `s7comm`, `energy`, `nmea`, `uds`, `iso7816`, `pcsc` / `serial` / `ble` (FFI), `tsdb-ring` (see `edge-aiot-replay`, `LinScope`) | Pure-Lin BLE / sensor drivers |
| [**Security & Cryptography**](#security--cryptography) | 🟢 Usable | Built-in `std.crypto`/`std.tls`/`std.hash`, `jwt`, `oauth2`, `auth-extra`, `authz`, `ldap`, `captcha`, `webauthn`, `argon2`, `keyring`, `asn1`, `rsa`, `gm`, `tlcp`, `pqc`, `tls`, `acme`, `bastion` (zero-trust bastion host) | Third-party crypto audits, HSM/PKCS#11 |
| [**Cloud Native & Distributed**](#cloud-native--distributed-systems) | 🟢 Usable | Zero-libc `FROM scratch` Linux binaries, M:N concurrency, `std.log`, `prometheus`, `otel`, `nats`, `kafka`, `amqp`, `queue`, `cache`, `resilience`, `cron`, `smtp`, `imap`, `dns`, `ssh`, `raft`, `service`, `flags`, `erasure`, `net-pkt`, `oci`, `breeze`, `etcd`, `nacos`, `k8s`, `aws`, `fsnotify`, `supervisor`, `cmdkit`, `sysinfo`, `protobuf`, `grpc` | — |
| [**Mobile Development**](#mobile-development) | 🟡 Early | Zero-NDK/Xcode compilation to Android (16KB `.so`), OHOS, iOS & Simulator (`.a`/`.dylib`), `bridge-core`, `android-bridge` (JNI/Kotlin), `ios-bridge` (Swift/XCFramework), `ohos-bridge` (ArkTS/NAPI) generators & starter templates (see `secure-core-multiplatform`) | Mobile UI bindings / app demos |
| [**Desktop & GUI**](#desktop--gui) | 🟡 Early | Native executables, C FFI host interop, `grove.webview`, `grove-webview` (FFI native WebView), `window` (FFI), `glfw`, `dialogs`, `gui`, `gui-kit`, `ime`, `svg`, `icons`, `diagram`, `font`, `text` (see `local-ai-desk`, `Star Typist`) | Pure-Lin native window backends, complex text shaping |
| [**Data, AI & Scientific**](#data-ai--scientific-computing) | 🟢 Usable | `core.math`, `decimal` (BigInt & Decimal), `orderbook` (deterministic L2/L3 matching engine), `linalg` (Vector/Matrix/Tensor, LU/QR/Cholesky/eigen), `tensor` (strided N-D tensor, GEMM, Safetensors/NPY), `dataframe` (DataFrame/Series, CSV/NDJSON, Parquet Pro), `arrow` (columnar IPC & compute kernels), `chart` (SVG/PNG plotting), `report` (declarative BI engine), `tiktoken` (BPE tokenizer), `vec-index` (Flat/HNSW/SQ8 RAG), `expr` (safe rule VM), `mcp` (MCP SDK), `agent` (AI agent orchestration), `csv`, `std.json`, `std.rand`, `llm` (OpenAI-compatible), `llama` (`llama.cpp`), `onnxruntime` | GPU tensor acceleration |
| [**Databases & Storage**](#databases--storage) | 🟢 Usable | `db`, `orm`, `storage`, `migrate`, `crdt`, `postgres`, `mysql`, `mongo`, `sqlite` (FFI), `duckdb` (FFI), `kv`, `lindb`, `sql-builder`, `redis`, `lin-redis`, `memcached`, `clickhouse`, `search`, `s3`, `lin-s3` | Pure-Lin DuckDB client |

**Legend**

- **Readiness:** `🟢 Usable` (ready for practical projects) · `🟡 Early` (core capabilities or real demos work; key packages missing) · `🟠 Experimental` (compiler/FFI/primitives exist; high-level libraries missing) · `⚪ Not Started` (no ecosystem packages yet)
- **Item Status:** `⚪ Wanted` (open to claim) · `🟡 WIP` (in progress) · `🔴 Blocked` (waiting on compiler/`std` capability)
- **Scope:** `std` (built-in standard library) · `pkg` (third-party `packages` package) · `gen` (Source Generator plugin) · `ffi` (C/native binding) · `tool` (editor/CLI tool)

---

## Ecosystem Layering

To keep the ecosystem cohesive without duplicate effort, community packages follow a five-layer architecture (`L0`–`L4`). Pure low-level libraries in `L1` stay `std`-aligned and can either remain standalone or be folded into `std` / `grove` later; upper layers in `L3` build strictly on compatible `L0` + `L2` interfaces:

```text
L0  Official Foundation (core / std)
    -- core.{alloc,simd,bits,audit} / std.{io,net,crypto,tls,http,json,serde,testing}
    === Compatibility Trait Wall (std.io.Reader/Writer, Codec, DbDriver, ImageCodec, Compressor) ===

L1  Quasi-Standard Pure Foundations (zero/minimal deps, pure-Lin, @NoGC-first, std-aligned APIs)
    * Identifiers / numeric / time / text: url, uuid, ulid, semver, decimal, tzdb, cron, glob, regex, diff, encoding, bytes, router, stdio, table, progress, vt100, json-schema, text-rope, ua, validator, sanitize, magic-mime
    * Data formats & compression: toml, yaml, csv, xml, msgpack, protobuf, cbor, gzip, lz4, brotli, zstd-pure, tar, zip
    * Crypto extensions & core algorithms: asn1, pqc, argon2, gm, blake3, hpke, rsa, ip-trie, erasure, net-pkt, raft, vecmath, linalg, noise, pathfinding, ecs
    * Concurrency & metaprogramming core: cache, resilience, supervisor, gen-kit, bridge-core

L2  Core Engines & Unified Abstraction Facades (stable surface for L3; swappable pure-Lin / std / FFI underneath)
    * Connection & transport engines: smart-socket, smart-http, tls, tlcp, ws, grpc (HTTP/2), quic, rudp, smux, lin-link, webrtc
    * Storage facades: storage, db (DbDriver contract), sql-builder, orm, kv, vec-index, dataframe, crdt, arrow, orderbook
    * Media / graphics / UI facades: image (ImageCodec contract), audio (AudioCodec contract), audio-mixer, media, mp3, video, player, draw2d, font, text, gui, gui-kit, svg, icons, diagram, ime, geo, gltf, render3d, physics2d, physics3d, tensor, pointcloud
    * Bare-metal, kernel & locale: fs-bare, net-bare, rtos, vmm, i18n, pinyin
    * Web & mobile bridges: web -> loom; loom-ui, ios-bridge, android-bridge, ohos-bridge (impl bridge-core)

L3  Domain Protocols & Application Libraries (built strictly on L0 + L2 compatible interfaces)
    * Databases / messaging / cloud: redis, postgres, mysql, mongo, memcached, clickhouse, migrate, kafka, nats, mqtt, amqp, queue, webhook, etcd, k8s, nacos, aws, s3, search, smtp, imap, dns, ssh, acme, git, service, config, flags, oauth2, jwt, webauthn, auth-extra, authz, ldap, captcha, keyring, otel, prometheus, cdp, coap, modbus, can, opcua, s7comm, energy, nmea, uds, iso7816, rtsp, gb28181, graphql, engine-io, socket-io, mmdb
    * Docs / terminal / AI / web apps: markdown, highlight, ssg, xlsx, docx, pptx, pdf, pdf-gen, barcode, chart, report, ansi, prompt, console, tui, repl, llm, mcp, agent, tiktoken, openapi, expr, faker, fsnotify, cmdkit, sysinfo, dotenv, cli-gen, derive, web-kit
    * Games / edge / standalone services: anim, input, tilemap, replay, tsdb-ring, mcu-hal, smart-mqtt
    * Batteries-included suite (unified facade): grove

L4  FFI Bindings & Tooling/IDE (isolated from pure-Lin; implement L2 traits for optional native acceleration)
    * FFI bindings (dynload-backed): dynload, bindgen, sqlite, duckdb, zstd, jpeg, webp, ffmpeg, video-hw, miniaudio, openal, raylib, sdl3, glfw, window, gfx-ffi, wgpu, dialogs, grove-webview, godot, llama, onnxruntime, kvm, hvf, pcsc, serial, ble, dts, lin-tls, lin-grpc
    * Standalone systems & services: edge, arbor, bastion, lindb, lin-redis, lin-s3, media-hub, acorn, breeze, lin-os, oci, oakbox
    * Tooling / IDE / ecosystem repos: tree-sitter-lin, zed-lin, intellij-lin, lin.nvim, vite-plugin-lin, lin-audit, create-lin, lin-pkg-template, awesome-lin, skills, .github
```

> **FFI scan exemptions & intra-layer dependency rules:** `web` uses `@Extern("__lin_web_*")` for JS/WASM host interop rather than native C FFI; `bindgen` and `lin-audit` only reference FFI keywords inside code-generation templates or audit rule strings and remain pure-Lin. Within the same layer, mutual imports and cycles are forbidden, shared logic must sink to a lower-layer base, and unidirectional intra-layer edges must strictly flow from higher to lower abstraction (verify with `python3 scripts/check_lv.py --root ..`).

---

## Contents

- [Ecosystem Goals & Acceptance Criteria](#ecosystem-goals--acceptance-criteria)
- [Ecosystem Layering](#ecosystem-layering)
- [Official & Core](#official--core)
- **Industry Domains**
  - [CLI & Developer Tools](#cli--developer-tools)
  - [Editors & Tooling](#editors--tooling)
  - [Web & Backend Services](#web--backend-services)
  - [Databases & Storage](#databases--storage)
  - [Cloud Native & Distributed Systems](#cloud-native--distributed-systems)
  - [Web Frontend & WebAssembly](#web-frontend--webassembly)
  - [Mobile Development](#mobile-development)
  - [Desktop & GUI](#desktop--gui)
  - [Games, Graphics & Audio](#games-graphics--audio)
  - [Embedded, IoT & Bare-Metal](#embedded-iot--bare-metal)
  - [Data, AI & Scientific Computing](#data-ai--scientific-computing)
  - [Security & Cryptography](#security--cryptography)
- **Cross-Cutting Foundations**
  - [Configuration & Serialization](#configuration--serialization)
  - [Text, Parsing & Identifiers](#text-parsing--identifiers)
  - [Compression & Archives](#compression--archives)
  - [Source Generators](#source-generators)
  - [FFI & Dynamic Loading](#ffi--dynamic-loading)
- [Showcase Projects](#showcase-projects)
- [How to Contribute](#how-to-contribute)

---

## Official & Core

- [linlang-dev/lin](https://github.com/linlang-dev/lin) — The self-hosted Lin compiler, runtime, `core` & `std` libraries, and CLI toolchain (22 targets, zero external linker).
- [linlang-dev/packages](https://github.com/linlang-dev/packages) — Official static package index powering `lin search`, `lin info`, `lin add`, and `lin publish`.
- **Standard Library (`std`)** — Built-in `alloc`, `cli`, `encoding`, `ffi`, `fs`, `gen`, `hash`, `hot`, `http`, `json`, `log`, `net`, `os`, `path`, `rand`, `runtime`, `strings`, `sync`, `testing`, `time`. ([API Docs](https://linlang-dev.github.io/lin/docs/))
- **Zero-OS Core (`core`)** — Built-in `arch`, `atomic`, `bits`, `buf`, `embed`, `fmt`, `math`, `mem`, `mmio`, `sync` for `bare` and `@NoGC` code.

---

## CLI & Developer Tools

### Available

- **`std.cli`** `(std)` — Built-in command-line argument parsing.
- **`std.log`** `(std)` — Built-in structured logging.
- [lin-community/stdio](https://github.com/lin-community/stdio) `(pkg)` — Zero-dependency pure-Lin ergonomic console I/O library with streaming `Scanner`, type-safe `Formatter`, buffered `Writer`, and mockable interactive prompts. `lin add lin-community/stdio`
- [lin-community/console](https://github.com/lin-community/console) `(pkg)` — Pure-Lin unified rich terminal facade combining `stdio`, `ansi`, `prompt`, `table`, and `progress` with automatic `NO_COLOR`/TTY adaptation and headless `Memory` testing. `lin add lin-community/console`
- [lin-community/ansi](https://github.com/lin-community/ansi) `(pkg)` — Zero-dependency ANSI terminal colors, 24-bit TrueColor, and escape-sequence stripping. `lin add lin-community/ansi`
- [lin-community/table](https://github.com/lin-community/table) `(pkg)` — Zero-dependency terminal table formatter with ANSI-aware CJK visual width alignment and multiple border styles. `lin add lin-community/table`
- [lin-community/progress](https://github.com/lin-community/progress) `(pkg)` — Zero-dependency terminal progress bars, smooth Unicode bars, throughput/ETA estimators, and CLI spinners. `lin add lin-community/progress`
- [lin-community/prompt](https://github.com/lin-community/prompt) `(pkg)` — Pure-Lin interactive CLI prompts and TUI components (Input, Password, Confirm, Select, MultiSelect, FuzzySelect) with VT100/ANSI key decoding and headless testing. `lin add lin-community/prompt`
- [lin-community/tui](https://github.com/lin-community/tui) `(pkg)` — Zero-dependency pure-Lin full-screen terminal UI framework with Elm architecture, 2D `ScreenBuffer` ANSI diff rendering, and Sans-IO VT100/SGR-mouse input decoding. `lin add lin-community/tui`
- [lin-community/vt100](https://github.com/lin-community/vt100) `(pkg)` — Pure-Lin zero-dependency VT100/xterm-256color/24-bit TrueColor terminal emulator with streaming UTF-8, CJK wide cells, alternate screen, DECSTBM, and bounded scrollback. `lin add lin-community/vt100`
- [lin-community/repl](https://github.com/lin-community/repl) `(pkg)` — Pure-Lin dual-mode embeddable REPL with persistent `expr` evaluation, multi-line balancing, meta commands, history search, and isolated `:lin` snippet execution. `lin add lin-community/repl`
- [lin-community/git](https://github.com/lin-community/git) `(pkg)` — Pure-Lin Git repository engine with SHA-1 object store, zlib codec, Packfile v2 and `.idx` v2 (`OFS_DELTA`/`REF_DELTA`), DIRC index v2/v3, refs/rev-parse, tree diff, and Smart HTTP pkt-line protocol. `lin add lin-community/git`
- [lin-community/create-lin](https://github.com/lin-community/create-lin) `(tool)` — Zero-dependency offline CLI project scaffolder for `api`, `crud`, `fullstack`, `desktop`, `tui`, and `mcp` Lin applications. `lin install lin-community/create-lin`
- [lin-community/ssg](https://github.com/lin-community/ssg) `(pkg)` — Pure-Lin static site generator combining `markdown` and `highlight` with sitemap/RSS output and symlink-safe static copying. `lin add lin-community/ssg`
- [lin-community/faker](https://github.com/lin-community/faker) `(pkg)` — Deterministic, zero-dependency fake data generator (`en` / `zh-CN`) with injected RNG. `lin add lin-community/faker`

---

## Editors & Tooling

### Available

- **`lin lsp` & VS Code Extension** `(tool)` — Built-in language server (go-to-definition, references, rename, completion, `@When` dimming) and `.vsix` extension shipped in [Lin Releases](https://github.com/linlang-dev/lin/releases/latest).
- **`lin fmt` / `lin test` / `lin bench` / `lin doc`** `(tool)` — Formatter, parallel cached test runner, benchmark suite, and offline HTML/Markdown API doc generator.
- **`lin toolchain` / `lin self update` / `lin search --pure`** `(tool)` — Built-in multi-version toolchain manager (`[package].lin` transparent delegation), SHA-256 verified self-updater, and pure-Lin package discovery.
- [lin-community/tree-sitter-lin](https://github.com/lin-community/tree-sitter-lin) `(tool)` — Tree-sitter grammars for `.lin` and `.lins` contracts (`grammars/lins`) with editor queries (`highlights`, `folds`, `indents`, `locals`, `tags`), verified against the Lin compiler and stdlib.
- [lin-community/lin-pkg-template](https://github.com/lin-community/lin-pkg-template) `(tool)` — Official GitHub template repository for creating, testing, and publishing Lin community packages.
- [lin-community/bindgen](https://github.com/lin-community/bindgen) `(tool)` — Pure-Lin C header to `std.ffi` binding generator supporting static `@Extern` and dynamic `CFunc` modes via built-in C parser or Clang AST JSON. `lin add lin-community/bindgen`
- [lin-community/skills](https://github.com/lin-community/skills) `(tool)` — Official community Agent Skills (`SKILL.md`) helping AI coding assistants follow Lin package publishing (`packages`) and ecosystem (`awesome-lin`) workflows.
- [lin-community/lin.nvim](https://github.com/lin-community/lin.nvim) `(tool)` — Official community Neovim plugin for Lin (LSP, Tree-sitter queries, filetype defaults, and CLI commands).
- [lin-community/zed-lin](https://github.com/lin-community/zed-lin) `(tool)` — Lin and Lin Spec (`.lins`) language extension for Zed (dual Tree-sitter grammars and `lin lsp`).
- [lin-community/intellij-lin](https://github.com/lin-community/intellij-lin) `(tool)` — JetBrains IDE plugin for Lin and Lin Spec (`.lins`) (native syntax/sugar highlighting, `lin lsp` via LSP4IJ, `lin.toml`/`import`/`@Embed`/`prelude` navigation, used/unused & `var` mutability hints, and gutter run/test/`lin spec verify` actions).
- [lin-community/lin-audit](https://github.com/lin-community/lin-audit) `(pkg, tool)` — Pure-Lin workspace manifest, pure-Lin boundary, secret-leak, and behavioral `diff` auditor (JSON/SARIF output). `lin install lin-community/lin-audit`
- [lin-community/cdp](https://github.com/lin-community/cdp) `(pkg)` — Pure-Lin Chrome DevTools Protocol (CDP) client with loopback HTTP target discovery and WebSocket JSON-RPC. `lin add lin-community/cdp`
- [lin-community/oakbox](https://github.com/lin-community/oakbox) `(pkg, tool)` — 100% Pure-Lin deterministic verification sandbox with BLAKE3+SHA-256 world snapshots, zero-FFI SQLite3+WAL and `bplist00` diff, HTTP/TCP fault proxy, delta-debug shrinking, bisect, 19-tool stdio MCP server, `oakbox.toml` fabric, outbound mesh, and [developer site](https://lin-community.github.io/oakbox/). `lin install lin-community/oakbox`

---

## Web & Backend Services

### Available

- **`std.net`** `(std)` — TCP/UDP sockets and pure-Lin DNS backed by async IOCP/epoll/kqueue netpoller.
- **`std.http`** `(std)` — Lightweight HTTP client and server.
- [lin-community/router](https://github.com/lin-community/router) `(pkg)` — Lightweight, zero-dependency HTTP router and middleware chain for `std.http`. `lin add lin-community/router`
- [lin-community/url](https://github.com/lin-community/url) `(pkg)` — Pure-Lin RFC 3986 URL, query string, percent-encoding, and form-urlencoded parser and builder. `lin add lin-community/url`
- [lin-community/ws](https://github.com/lin-community/ws) `(pkg)` — Pure-Lin RFC 6455 WebSocket frame codec, handshake verifier, fragmentation assembler, and `std.net` client/server. `lin add lin-community/ws`
- [lin-community/tls](https://github.com/lin-community/tls) `(pkg)` — Programmable pure-Lin RFC 8446 TLS 1.3 client/server, X.509 v3 certificate verifier, X25519MLKEM768 post-quantum hybrid key exchange, and HTTPS/1.1 client. `lin add lin-community/tls`
- [lin-community/grpc](https://github.com/lin-community/grpc) `(pkg)` — Pure-Lin RFC 9113 HTTP/2, RFC 7541 HPACK (with Huffman coding), and gRPC client/server over h2c. `lin add lin-community/grpc`
- [lin-community/grove](https://github.com/lin-community/grove) `(pkg)` — Pure-Lin batteries-included extension kit with 32 modules: HTTP/HTTPS client, web framework (native HTTPS/SSE/WS), rotating/async logger, WebView app shell (`grove.webview`), unified config/CLI toolkit, datetime, HTML DOM/selectors, templates, validation, CSV, tasks/resilience, cron, JSON Schema, IDs, safe filesystem, crypto, archives, regex, WebSocket, TLS policy, decimal, and embedded KV (`grove.kv`). `lin add lin-community/grove`
- [lin-community/web-kit](https://github.com/lin-community/web-kit) `(pkg)` — Pure-Lin zero-reflection, white-box scan-resistant enterprise application framework built on `grove.web`. `lin add lin-community/web-kit`
- [lin-community/openapi](https://github.com/lin-community/openapi) `(pkg)` — Pure-Lin, zero-dependency OpenAPI 3.1 document builder, strict validator, deterministic JSON serializer, and XSS-safe Swagger UI HTML renderer. `lin add lin-community/openapi`
- [lin-community/graphql](https://github.com/lin-community/graphql) `(pkg)` — Zero-dependency pure-Lin GraphQL parser, validator, flat-arena AST executor, and strict depth/alias/complexity limits. `lin add lin-community/graphql`
- [lin-community/engine-io](https://github.com/lin-community/engine-io) `(pkg)` — Pure-Lin Engine.IO protocol v4 server transport with HTTP long-polling, WebSocket, heartbeat, binary messages, and polling-to-WebSocket upgrade. `lin add lin-community/engine-io`
- [lin-community/socket-io](https://github.com/lin-community/socket-io) `(pkg)` — Pure-Lin Socket.IO protocol v5 server event layer with namespaces, rooms, events, acknowledgements, binary events, and a deterministic Sans-IO core. `lin add lin-community/socket-io`
- [lin-community/rudp](https://github.com/lin-community/rudp) `(pkg)` — Pure-Lin reliable UDP session layer with stateless-cookie handshake, packet ACKs, reliable/unreliable channels, RTT/RTO, keepalive, rate limiting, and a deterministic link simulator. `lin add lin-community/rudp`
- [lin-community/smart-socket](https://github.com/lin-community/smart-socket) `(pkg)` — Pure-Lin high-performance TCP/TLS/UDP session engine: immutable `SharedBytes` zero-copy broadcasting, SIMD `ReadBuffer` scanning, sharded ordered UDP virtual sessions, type-safe `SwitchableProtocol` upgrades, COW `SessionHub` snapshots, and atomic metrics. `lin add lin-community/smart-socket`
- [lin-community/smart-http](https://github.com/lin-community/smart-http) `(pkg)` — Pure-Lin high-performance HTTP/1.1 server built on `smart-socket`, TLS 1.3/mTLS, and optional TLCP dual-certificate transport with RFC 9112 request-smuggling defense, pooled `RequestCtx`, radix routing, and `SwitchableProtocol` upgrades. `lin add lin-community/smart-http`
- [lin-community/quic](https://github.com/lin-community/quic) `(pkg)` — Pure-Lin RFC 9000/9001/9002 QUIC v1, RFC 9114 HTTP/3, and RFC 9204 QPACK transport engine with Sans-IO state machine, header protection, anti-amplification Retry, connection migration, and native UDP adapter. `lin add lin-community/quic`
- [lin-community/webrtc](https://github.com/lin-community/webrtc) `(pkg)` — Pure-Lin WebRTC WHIP/WHEP and SFU core with STUN/ICE-Lite, SDP, DTLS 1.2/1.3, SRTP/SRTCP, RTCP NACK/PLI/FIR, and RS-FEC. `lin add lin-community/webrtc`
- [lin-community/lin-link](https://github.com/lin-community/lin-link) `(pkg)` — Pure-Lin weak-network transport core with zero-copy framing, X25519 + AES-256-GCM E2EE, adaptive RS/XOR FEC, STUN/ICE-lite anti-amplification cookies, and HoL-free multi-stream mux with AIMD congestion control. `lin add lin-community/lin-link`
- [lin-community/ua](https://github.com/lin-community/ua) `(pkg)` — Zero-ReDoS linear-time User-Agent parser identifying browsers, engines, OSes, device types, CLI HTTP clients, and bots with a hard input-size cap. `lin add lin-community/ua`
- [lin-community/webhook](https://github.com/lin-community/webhook) `(pkg)` — Pure-Lin Standard Webhooks / Svix compatible signing, verification, and outbound dispatcher with fail-closed SSRF protection, exponential backoff, circuit breaker, and DLQ callbacks. `lin add lin-community/webhook`
- [lin-community/edge](https://github.com/lin-community/edge) `(pkg, tool)` — Pure-Lin all-in-one edge proxy powered by `smart-http`, `quic` HTTP/3, TLS 1.3/mTLS and TLCP, WebSocket/gRPC/streaming proxy, Nacos/etcd discovery, OTel tracing, two-tier CDN with Singleflight, and Prometheus metrics. `lin add lin-community/edge`
- [lin-community/arbor](https://github.com/lin-community/arbor) `(pkg, tool)` — Official full-stack web framework rooted in Lin with a pure-Lin core (companion to `grove`): Single-Port 4-in-1 (HTTP+WS+SSE+MCP), compile-time zero-reflection `@Attribute` + `std.gen`, `std.hot` Ed25519 signed live-reload, `@Embed` SPA & rolling migrations, vertical slices, opt-in MLPS3/GM-TLCP/PQC compliance, and [developer site](https://lin-community.github.io/arbor/). `lin add lin-community/arbor`
- [lin-community/smux](https://github.com/lin-community/smux) `(pkg)` — Pure-Lin stream multiplexing library wire-compatible with `xtaci/smux` v1 and v2, with `std.io` stream traits, keepalive, and v2 receive-window flow control. `lin add lin-community/smux`
- [lin-community/ip-trie](https://github.com/lin-community/ip-trie) `(pkg)` — Pure-Lin dual-stack IPv4/IPv6 CIDR longest-prefix-match trie backed by a flat arena with zero-allocation lookups. `lin add lin-community/ip-trie`
- [lin-community/mmdb](https://github.com/lin-community/mmdb) `(pkg)` — Pure-Lin MaxMind DB (`.mmdb`) GeoIP reader supporting 24/28/32-bit records, IPv4-in-IPv6 lookup, and bounded cycle-safe pointer decoding. `lin add lin-community/mmdb`
- [lin-community/smart-mqtt](https://github.com/lin-community/smart-mqtt) `(pkg)` — Pure-Lin single-binary lightweight MQTT 3.1.1/5.0 broker (Mosquitto-lite + embeddable library) with wildcard trie, `$SYS` isolation, retain, will, TLS 1.3, and zero-copy `SharedBytes` fanout. `lin add lin-community/smart-mqtt`
- [izouxv/lin-tls](https://github.com/izouxv/lin-tls) `(ffi)` — TLS 1.2 and 1.3 client/server streams over `std.net` using OpenSSL 3 with certificate verification and ALPN. `lin add izouxv/lin-tls --as tls`
- [izouxv/lin-grpc](https://github.com/izouxv/lin-grpc) `(ffi)` — HTTP/2 and gRPC (unary & streaming) client/server library over OpenSSL 3 and `nghttp2` with `protoc-gen-lin` code generator. `lin add izouxv/lin-grpc --as grpc`

---

## Databases & Storage

### Available

- [lin-community/postgres](https://github.com/lin-community/postgres) `(pkg)` — Pure-Lin PostgreSQL v3.0 wire protocol client with SCRAM-SHA-256/MD5/cleartext auth, extended parameterized queries, prepared statements, transactions, and connection pooling. `lin add lin-community/postgres`
- [lin-community/mysql](https://github.com/lin-community/mysql) `(pkg)` — Pure-Lin MySQL wire protocol client with `mysql_native_password`, `caching_sha2_password`, prepared statements, transactions, and connection pooling. `lin add lin-community/mysql`
- [lin-community/mongo](https://github.com/lin-community/mongo) `(pkg)` — Pure-Lin MongoDB 8.0+ wire protocol driver with BSON codec, SCRAM-SHA-256 auth, connection pooling, CRUD, bulk writes, and snapshot transactions. `lin add lin-community/mongo`
- [lin-community/sqlite](https://github.com/lin-community/sqlite) `(ffi)` — SQLite3 FFI bindings via `std.ffi` dynamic loading with prepared statements, typed bindings, and transactions. `lin add lin-community/sqlite`
- [lin-community/redis](https://github.com/lin-community/redis) `(pkg)` — Pure-Lin RESP2/RESP3 Redis client library built on `std.net` with streaming codec, command wrappers, and bounded connection pooling. `lin add lin-community/redis`
- [lin-community/s3](https://github.com/lin-community/s3) `(pkg)` — Pure-Lin S3-compatible object storage client with AWS Signature Version 4 signing, presigned URLs, and XML response parsing. `lin add lin-community/s3`
- [lin-community/kv](https://github.com/lin-community/kv) `(pkg)` — Pure-Lin zero-dependency embedded single-file persistent key-value store (Bitcask append-only log, WAL, in-memory hash index, online compaction, and CRC32C). `lin add lin-community/kv`
- [lin-community/sql-builder](https://github.com/lin-community/sql-builder) `(pkg)` — Pure-Lin zero-dependency type-safe SQL query builder and deterministic versioned migration planner for PostgreSQL, MySQL, and SQLite. `lin add lin-community/sql-builder`
- [lin-community/db](https://github.com/lin-community/db) `(pkg)` — Pure-Lin unified database driver abstraction, connection pool, and transaction manager (`WithTx` rollback guard) with zero FFI dependency. `lin add lin-community/db`
- [lin-community/orm](https://github.com/lin-community/orm) `(pkg)` — Pure-Lin lightweight query mapper and codegen-friendly ORM built on `db` with named parameter binding and fail-closed mutation guards. `lin add lin-community/orm`
- [lin-community/memcached](https://github.com/lin-community/memcached) `(pkg)` — Zero-dependency pure-Lin Memcached text and binary protocol client with strict key/CRLF validation. `lin add lin-community/memcached`
- [lin-community/clickhouse](https://github.com/lin-community/clickhouse) `(pkg)` — Pure-Lin ClickHouse HTTP client with parameterized queries, `JSONEachRow`/TSV codecs, and gzip batch inserts. `lin add lin-community/clickhouse`
- [lin-community/search](https://github.com/lin-community/search) `(pkg)` — Pure-Lin unified full-text search client supporting Meilisearch v1 and Elasticsearch 8.x with strict index/ID validation. `lin add lin-community/search`
- [lin-community/storage](https://github.com/lin-community/storage) `(pkg)` — Pure-Lin zero-dependency storage engine foundation with `PageIo`/`BlockStore` DIP traits, Clock page cache, CRC32C WAL crash recovery, zero-GC `ByteArena`, and immutable sorted segments with compaction. `lin add lin-community/storage`
- [lin-community/migrate](https://github.com/lin-community/migrate) `(pkg)` — Zero-dependency pure-Lin database rolling migration engine with `@Embed` `core.embed.Fs` support, SHA-256 checksums, advisory locking, dirty-state protection, and zero-downtime DDL safety linting. `lin add lin-community/migrate`
- [lin-community/crdt](https://github.com/lin-community/crdt) `(pkg)` — Pure-Lin CRDT library featuring RGA/YATA `TextDoc` backed by `text-rope`, `LwwRegister`, `LwwMap`, `OrSet`, `VectorClock`, binary delta/snapshot codec, tombstone GC compaction, and `CrdtTransport` DIP. `lin add lin-community/crdt`
- [lin-community/lindb](https://github.com/lin-community/lindb) `(pkg, tool)` — Pure-Lin embeddable single-file relational database and PostgreSQL Wire v3.0 server powered by `smart-socket`, TLS 1.3/mTLS, slotted-page B+Tree, composite indexes, foreign keys, subqueries, CRC32C WAL recovery, MVCC, and SCRAM-SHA-256. `lin add lin-community/lindb`
- [lin-community/lin-redis](https://github.com/lin-community/lin-redis) `(pkg, tool)` — Pure-Lin embeddable in-memory cache engine and standalone RESP2/RESP3 Redis-compatible server with `smart-socket`, TLS 1.3/mTLS replication, ZSet, Streams, PSYNC failover, TTL/LRU eviction, AOF, LZ4+CRC32C RDB, and Prometheus/OTel metrics. `lin add lin-community/lin-redis`
- [lin-community/lin-s3](https://github.com/lin-community/lin-s3) `(pkg, tool)` — Pure-Lin S3-compatible object storage system with `smart-http` L7 ingress, streaming multipart uploads, Reed-Solomon erasure coding with bit-rot healing, AWS SigV4, WORM Object Lock, TLS 1.3/mTLS and TLCP, Argon2id/TOTP IAM, and embedded Web Console. `lin add lin-community/lin-s3`
- [lin-community/duckdb](https://github.com/lin-community/duckdb) `(pkg, ffi)` — DuckDB C API FFI bindings via `dynload` dynamic loading with prepared statements, appender batch inserts, transactions, and `db.DbConn` adapter. `lin add lin-community/duckdb`

### Wanted

| Item | Scope | Difficulty | Status | Claim / Discuss |
| :--- | :---: | :---: | :---: | :--- |
| DuckDB client (pure-Lin) | `pkg` | Medium | ⚪ Wanted | [Open issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+DuckDB+client) |

---

## Cloud Native & Distributed Systems

### Available

- [lin-community/prometheus](https://github.com/lin-community/prometheus) `(pkg)` — Zero-dependency Prometheus text exposition format metrics (`Counter`, `Gauge`, `Histogram`, `Summary`) and `std.http` exporter. `lin add lin-community/prometheus`
- [lin-community/otel](https://github.com/lin-community/otel) `(pkg)` — Pure-Lin OpenTelemetry SDK (W3C Trace Context, Tracing, Metrics) and OTLP/HTTP JSON v1.3 exporter. `lin add lin-community/otel`
- [lin-community/nats](https://github.com/lin-community/nats) `(pkg)` — Pure-Lin NATS text protocol client library built on `std.net` with decoupled streaming codec and header support. `lin add lin-community/nats`
- [lin-community/kafka](https://github.com/lin-community/kafka) `(pkg)` — Pure-Lin Apache Kafka binary wire protocol client with CRC32C, RecordBatch v2, Produce/Fetch/Metadata/Admin/Consumer-Group APIs, and Producer/Consumer helpers. `lin add lin-community/kafka`
- [lin-community/amqp](https://github.com/lin-community/amqp) `(pkg)` — Pure-Lin AMQP 0-9-1 (RabbitMQ) wire protocol codec and TCP client with field tables, publisher confirms, and consumers. `lin add lin-community/amqp`
- [lin-community/cache](https://github.com/lin-community/cache) `(pkg)` — Pure-Lin, zero-dependency concurrent cache with LRU and W-TinyLFU admission, deterministic TTL, hard capacity limits, and Singleflight request coalescing. `lin add lin-community/cache`
- [lin-community/resilience](https://github.com/lin-community/resilience) `(pkg)` — Pure-Lin, zero-dependency resilience primitives: deterministic retry backoff with FullJitter, three-state circuit breaker, token-bucket and sliding-window rate limiters, and channel-based bulkhead. `lin add lin-community/resilience`
- [lin-community/cron](https://github.com/lin-community/cron) `(pkg)` — Pure-Lin, zero-dependency Sans-IO cron expression parser, deterministic next-run calculator, and lightweight coroutine scheduler with an explicit handler whitelist. `lin add lin-community/cron`
- [lin-community/smtp](https://github.com/lin-community/smtp) `(pkg)` — Pure-Lin SMTP client with Sans-IO protocol state machine, plaintext/SMTPS/STARTTLS transport over `tls`, PLAIN/LOGIN auth, and RFC 5322 MIME builder. `lin add lin-community/smtp`
- [lin-community/dns](https://github.com/lin-community/dns) `(pkg)` — Pure-Lin RFC 1035 DNS codec (Sans-IO) and client with UDP (EDNS0 and TC=1 TCP fallback), DNS-over-TLS (RFC 7858), and DNS-over-HTTPS (RFC 8484). `lin add lin-community/dns`
- [lin-community/etcd](https://github.com/lin-community/etcd) `(pkg)` — Pure-Lin etcd v3 client over gRPC/HTTP2 with KV (`Range`/`Put`/`Delete`/`Txn`), Lease, incremental `WatchStream`, and atomic Lease+Txn CAS distributed `Mutex`. `lin add lin-community/etcd`
- [lin-community/nacos](https://github.com/lin-community/nacos) `(pkg)` — Pure-Lin service discovery and configuration center client supporting Nacos v2 and Consul HTTP APIs with MD5 verification and weighted routing. `lin add lin-community/nacos`
- [lin-community/k8s](https://github.com/lin-community/k8s) `(pkg)` — Pure-Lin Kubernetes API client with DNS-1123 validation, bounded NDJSON Watch streams, and redirect-disabled bearer auth. `lin add lin-community/k8s`
- [lin-community/aws](https://github.com/lin-community/aws) `(pkg)` — Pure-Lin AWS core SDK with SigV4 signing (official vector verified) and SQS, DynamoDB, and SES clients. `lin add lin-community/aws`
- [lin-community/imap](https://github.com/lin-community/imap) `(pkg)` — Pure-Lin IMAP4rev1 Sans-IO codec and client with flat-arena parsing, literal budget guards, and STARTTLS buffer reset. `lin add lin-community/imap`
- [lin-community/fsnotify](https://github.com/lin-community/fsnotify) `(pkg)` — Zero-dependency pure-Lin cross-platform file watcher with streaming FNV-1a content hashing and symlink blocking. `lin add lin-community/fsnotify`
- [lin-community/supervisor](https://github.com/lin-community/supervisor) `(pkg)` — Pure-Lin process/task supervisor with restart backoff policies, lock-free lifecycle hooks, and deterministic LIFO shutdown. `lin add lin-community/supervisor`
- [lin-community/cmdkit](https://github.com/lin-community/cmdkit) `(pkg)` — Zero-dependency pure-Lin command runner (argv-safe, allowlist, mockable), port discovery/readiness, Sans-IO listener parsers, and local service lifecycle helpers. `lin add lin-community/cmdkit`
- [lin-community/sysinfo](https://github.com/lin-community/sysinfo) `(pkg)` — Zero-dependency pure-Lin system monitoring library with bounded Sans-IO `/proc` parsers and honest macOS/Windows fallbacks. `lin add lin-community/sysinfo`
- [lin-community/raft](https://github.com/lin-community/raft) `(pkg)` — Pure-Lin zero-dependency Sans-IO Raft consensus engine with PreVote, fast conflict backtracking, snapshots, single-server membership changes, `ReadIndex`, and CRC32C binary RPC codec. `lin add lin-community/raft`
- [lin-community/ssh](https://github.com/lin-community/ssh) `(pkg)` — Pure-Lin RFC 4251-4254 SSH-2 client with `mlkem768x25519-sha256` hybrid post-quantum KEX and `curve25519-sha256`, AEAD transport, fail-closed `known_hosts`, multiplexed session channels, and SFTP v3. `lin add lin-community/ssh`
- [lin-community/service](https://github.com/lin-community/service) `(pkg)` — Pure-Lin unified microservices runtime backbone providing `ServiceChassis` lifecycle, Nacos/etcd discovery and load balancing, circuit breaker/rate-limit/retry governance, Prometheus/OTel observability, and mTLS policies. `lin add lin-community/service`
- [lin-community/flags](https://github.com/lin-community/flags) `(pkg)` — Pure-Lin deterministic feature flag engine with `expr` targeting rules, `blake3` sticky percentage/A-B rollouts, prerequisite cycle detection, `config` snapshots, and audit reasons. `lin add lin-community/flags`
- [lin-community/queue](https://github.com/lin-community/queue) `(pkg)` — Pure-Lin distributed background job queue with `JobBroker` DIP (Memory/Redis/SQL), priority queues, delayed and cron jobs, `UniqueKey` deduplication, exponential backoff retry, DLQ, bounded worker pool, and Prometheus stats. `lin add lin-community/queue`
- [lin-community/erasure](https://github.com/lin-community/erasure) `(pkg)` — Pure-Lin zero-GC SIMD GF(2^8) Reed-Solomon erasure coding and packet-level FEC library. `lin add lin-community/erasure`
- [lin-community/net-pkt](https://github.com/lin-community/net-pkt) `(pkg)` — Zero-GC pure-Lin L2-L4 network packet parser, builder, flow inspector, and RFC checksum kernel. `lin add lin-community/net-pkt`
- [lin-community/oci](https://github.com/lin-community/oci) `(pkg)` — Pure-Lin lightweight OCI / microVM container runtime and image unpacker built over `vmm`, `tar`, `gzip`, `zstd-pure`, `s3`, `fs-bare`, `net-bare`, and `bytes`. `lin add lin-community/oci`
- [lin-community/breeze](https://github.com/lin-community/breeze) `(tool)` — Ultra-lightweight pure-Lin multi-protocol proxy core supporting SS2022, Trojan-TLS, SOCKS5, HTTP CONNECT, and post-quantum `breeze-mux` Framed-Mux transport with a single unified binary and C99 FFI SDK.

---

## Web Frontend & WebAssembly

### Available

- **WASM32 & ES Module JS Backends** `(tool)` — Built-in `--target wasm32-wasi`, `wasm32-none`, and `js` / `js-web` / `js-none` (`.mjs`) with `@Export` and `@Extern` `globalThis` interop.
- [lin-community/dts](https://github.com/lin-community/dts) `(gen)` — Pure-Lin `std.gen` TypeScript `.d.ts` declaration generator for WebAssembly and ES Module JS exports. `lin add lin-community/dts`
- [lin-community/vite-plugin-lin](https://github.com/lin-community/vite-plugin-lin) `(tool)` — TypeScript Vite plugin (npm/Node) compiling Lin modules to `js-web`, `js-none`, `wasm32-wasi`, and `wasm32-none` with HMR and `.d.ts` support.
- [lin-community/web](https://github.com/lin-community/web) `(pkg)` — Zero-dependency browser Web API bindings (DOM, Events, Window, Canvas, Fetch, WebSocket, Audio, URL) and native headless DOM/SSR runtime. `lin add lin-community/web`
- [lin-community/loom](https://github.com/lin-community/loom) `(pkg)` — Zero-VDOM fine-grained reactive web UI framework inspired by Vue 3 Vapor Mode, with Signals, keyed `For`, `Router`, `.loom` SFC compiler (`loomc`), and live-reload dev server. `lin add lin-community/loom`
- [lin-community/loom-ui](https://github.com/lin-community/loom-ui) `(pkg)` — Pure-Lin zero-dependency responsive Web UI component library with Lin Cyan dual themes, zero-trust SSR escaping, and ops widgets. `lin add lin-community/loom-ui`

---

## Mobile Development

### Available

- **Zero-Toolchain Mobile Targets** `(tool)` — Built-in cross-compilation to Android (`aarch64`/`x86_64`, 16KB-aligned `.so`), OpenHarmony (`aarch64`/`riscv64`/`loongarch64`), and iOS / Simulator (`.a`/`.dylib`).
- [lin-community/android-bridge](https://github.com/lin-community/android-bridge) `(gen)` — Pure-Lin `std.gen` Android JNI C glue and Kotlin bridge generator with 16KB-aligned Gradle/NDK starter template. `lin add lin-community/android-bridge`
- [lin-community/ios-bridge](https://github.com/lin-community/ios-bridge) `(gen)` — Pure-Lin `std.gen` iOS C umbrella header, Clang modulemap, and Swift bridge generator with SwiftPM/XCFramework starter template. `lin add lin-community/ios-bridge`
- [lin-community/ohos-bridge](https://github.com/lin-community/ohos-bridge) `(gen)` — Pure-Lin `std.gen` OpenHarmony (ArkTS / Node-API) native bridge code generator with HAR starter templates. `lin add lin-community/ohos-bridge`

---

## Desktop & GUI

### Available

- [lin-community/window](https://github.com/lin-community/window) `(ffi)` — Cross-platform native window, event queue, RGBA8888 presentation, and surface handle bindings via `dynload` (zero third-party C DLLs), with a deterministic `MockWindow` backend. `lin add lin-community/window`
- [lin-community/glfw](https://github.com/lin-community/glfw) `(ffi)` — GLFW 3.4 dynamic FFI bindings and idiomatic Lin wrappers for cross-platform windowing, input, clipboard, monitors, and high-resolution timing. `lin add lin-community/glfw`
- [lin-community/dialogs](https://github.com/lin-community/dialogs) `(ffi)` — Cross-platform native file dialogs, message boxes, desktop notifications, and system tray bindings via `std.ffi` dynamic loading. `lin add lin-community/dialogs`
- [lin-community/grove-webview](https://github.com/lin-community/grove-webview) `(ffi)` — Thin cross-platform native WebView FFI plugin (WebView2 / WKWebView / WebKit2GTK) for `grove.webview` built on `dynload`. `lin add lin-community/grove-webview`
- [lin-community/gui](https://github.com/lin-community/gui) `(pkg)` — Pure-Lin renderer-agnostic immediate-mode GUI library with flex/grid layout, themes, widgets, DrawList, and software RGBA rasterizer. `lin add lin-community/gui`
- [lin-community/font](https://github.com/lin-community/font) `(pkg)` — Pure-Lin TrueType (`glyf`/`loca`) font parser, glyph outline extractor, and deterministic anti-aliased software rasterizer with `cmap` format 4/12 and strict validation. `lin add lin-community/font`
- [lin-community/text](https://github.com/lin-community/text) `(pkg)` — Pure-Lin 2D text layout and skyline glyph atlas foundation (wrapping, alignment, rich spans, quad/UV render lists) built on `font`. `lin add lin-community/text`
- [lin-community/gui-kit](https://github.com/lin-community/gui-kit) `(pkg)` — Pure-Lin zero-dependency native desktop composite UI widget library with `UiSurface` DIP trait and deterministic `SoftwareSurface`. `lin add lin-community/gui-kit`
- [lin-community/ime](https://github.com/lin-community/ime) `(pkg)` — Zero-dependency pure-Lin IME composition state machine with UTF-8 boundary validation, candidate pagination, dead-key sequences, focus-loss policies, and `ImeHostBridge` DIP. `lin add lin-community/ime`
- [lin-community/svg](https://github.com/lin-community/svg) `(pkg)` — Pure-Lin SVG 1.1/Tiny DOM parser and serializer reusing `xml`, with XSS/SSRF sanitizer, full Path `d` parser, 2D affine transforms, gradients, and `draw2d`/`image` rasterizer. `lin add lin-community/svg`
- [lin-community/icons](https://github.com/lin-community/icons) `(pkg)` — Pure-Lin geometric vector icon library (208+ icons in `.rodata` across 8 categories) with `IconProvider` trait, safe inline SVG output, raw Path `d` getter, and `draw2d` rasterization. `lin add lin-community/icons`
- [lin-community/diagram](https://github.com/lin-community/diagram) `(pkg)` — Pure-Lin diagram and DAG layout engine with Sugiyama layered layout, orthogonal edge routing, hit-testing, Flowchart/StateMachine/Architecture builders, and SVG/RGBA exporters. `lin add lin-community/diagram`

---

## Games, Graphics & Audio

### Available

- **`std.hot`** `(std)` — Zero-JIT `.lbc` hybrid hot-update runtime hooks (`LoadPatch`, `OnReload`, `RevertAll`).
- **`std.ffi`** `(std)` — C ABI interop, `@Extern`, `@Export`, `@ReprC`, and `GcHandle` for embedding Lin in external hosts.
- [lin-community/vecmath](https://github.com/lin-community/vecmath) `(pkg)` — Pure-Lin 2D/3D/4D vectors, 3x3 and 4x4 transformation matrices, quaternions, and AABB geometry math. `lin add lin-community/vecmath`
- [lin-community/geo](https://github.com/lin-community/geo) `(pkg)` — Pure-Lin GIS geometry, WGS84 geodesy, computational geometry, WKT/GeoJSON/WKB codecs, and bulk-loaded STR R-Tree spatial index. `lin add lin-community/geo`
- [lin-community/image](https://github.com/lin-community/image) `(pkg)` — Pure-Lin multi-format image codec (PNG, baseline JPEG, lossless WebP VP8L) with RGBA8 pixel buffer manipulation and transforms. `lin add lin-community/image`
- [lin-community/barcode](https://github.com/lin-community/barcode) `(pkg)` — Zero-dependency pure-Lin ZXing-grade QR Code (V1-40) and 1D barcode (EAN/UPC/Code128/GS1-128/Code39/Code93/ITF/Codabar) encoder, distorted-image decoder, SIMD hybrid binarizer, payload parsers, and safe SVG/ASCII/RGBA renderers. `lin add lin-community/barcode`
- [lin-community/gltf](https://github.com/lin-community/gltf) `(pkg)` — Pure-Lin, zero-dependency glTF 2.0 / GLB loader with accessors, node transforms, PBR materials, textures, skins, keyframe animations, cameras, and GPU-agnostic decoded output under strict limits. `lin add lin-community/gltf`
- [lin-community/render3d](https://github.com/lin-community/render3d) `(pkg)` — Pure-Lin 3D scene graph, glTF skinning, BVH picking, 2x2-quad SIMD software rasterizer, and LWG3 WebGPU wire encoder. `lin add lin-community/render3d`
- [lin-community/physics3d](https://github.com/lin-community/physics3d) `(pkg)` — Pure-Lin deterministic 3D rigid-body physics engine with dynamic SAH BVH broadphase, GJK+EPA convex narrowphase, 4-point manifold clipping, `@NoGC` SoA sequential impulse solver, island sleeping, and spatial queries. `lin add lin-community/physics3d`
- [lin-community/pointcloud](https://github.com/lin-community/pointcloud) `(pkg)` — Pure-Lin 3D point cloud processing library with KD-Tree/Octree spatial indexing, voxel downsampling, SOR, Jacobi normal estimation, RANSAC plane fitting, and PLY/PCD/LAS codecs. `lin add lin-community/pointcloud`
- [lin-community/media](https://github.com/lin-community/media) `(pkg)` — Pure-Lin Sans-IO media container demuxer/muxer (MP4, WebM, FLV, MPEG-TS, GIF, APNG), SIMD color conversion (YUV420p/NV12/RGBA), and pixel filter pipeline. `lin add lin-community/media`
- [lin-community/video](https://github.com/lin-community/video) `(pkg)` — Pure-Lin zero-dependency video codec core with IVF/Y4M/MJPEG, BT.601/709 YUV420p/RGBA conversion, RFC 6386 VP8 I/P-frame codec with ME/MC, and H.264 Annex-B NAL/SPS/PPS/Slice parser. `lin add lin-community/video`
- [lin-community/player](https://github.com/lin-community/player) `(pkg)` — Pure-Lin zero-dependency cross-platform media player engine with `VideoCodec`/`AudioCodec` DIP traits, audio master-clock A/V sync, YUV420-to-RGBA8888 conversion, 3-band EQ, and LRC lyric sync. `lin add lin-community/player`
- [lin-community/rtsp](https://github.com/lin-community/rtsp) `(pkg)` — Pure-Lin zero-dependency RTSP 1.0, RTMP 1.0, RTP/RTCP, SDP, H.264 FU-A, HTTP-FLV, GB/T 28181, and ONVIF streaming protocol core. `lin add lin-community/rtsp`
- [lin-community/gb28181](https://github.com/lin-community/gb28181) `(pkg)` — Pure-Lin GB/T 28181-2016/2022 and GB 35114 video surveillance signaling and media library with Sans-IO SIP, MD5/SHA-256/SM3 Digest auth, MANSCDP XML, PTZ codec, MPEG-PS over RTP, and `smart-socket` TCP/TLS/TLCP transport. `lin add lin-community/gb28181`
- [lin-community/media-hub](https://github.com/lin-community/media-hub) `(pkg, tool)` — Pure-Lin live streaming and IoT hub integrating `gb28181`, `webrtc`, HLS MPEG-TS, UDP RTP/RTCP, embedded `smart-mqtt`, HTTPS/RTMPS TLS 1.3/mTLS, RTMP/RTSP/HTTP-FLV/LL-HLS, FEC co-hosting, and Modbus/TSDB console. `lin add lin-community/media-hub`
- [lin-community/ecs](https://github.com/lin-community/ecs) `(pkg)` — Pure-Lin, zero-dependency Entity Component System with generational sparse-set component storage, deferred `CommandBuffer`, and deterministic queries. `lin add lin-community/ecs`
- [lin-community/physics2d](https://github.com/lin-community/physics2d) `(pkg)` — Pure-Lin deterministic 2D physics with fixed-step stepping, O(N) spatial hash broadphase, convex narrowphase, and a `@NoGC` sequential impulse solver. `lin add lin-community/physics2d`
- [lin-community/pathfinding](https://github.com/lin-community/pathfinding) `(pkg)` — Pure-Lin grid pathfinding and navigation library (Dijkstra, A*, JPS, Flow Field) with zero-allocation reusable workspaces. `lin add lin-community/pathfinding`
- [lin-community/noise](https://github.com/lin-community/noise) `(pkg)` — Pure-Lin deterministic procedural noise generation (Perlin, Simplex, Worley, FBM, ridged, domain warp). `lin add lin-community/noise`
- [lin-community/tilemap](https://github.com/lin-community/tilemap) `(pkg)` — Pure-Lin tilemap model, Tiled JSON loader, bitmask autotiling, and negative-coordinate-safe viewport culling. `lin add lin-community/tilemap`
- [lin-community/anim](https://github.com/lin-community/anim) `(pkg)` — Pure-Lin easing functions (`@NoGC`), keyframe track sampling, and deterministic animation event timelines. `lin add lin-community/anim`
- [lin-community/input](https://github.com/lin-community/input) `(pkg)` — Pure-Lin renderer-agnostic input state, action mapping, buffering, coyote time, and canonical `InputEvent` model. `lin add lin-community/input`
- [lin-community/replay](https://github.com/lin-community/replay) `(pkg)` — Pure-Lin deterministic LREP binary frame-input recorder and replayer with CRC32 integrity, optional state hashes, and strict pre-allocation limits. `lin add lin-community/replay`
- [lin-community/audio](https://github.com/lin-community/audio) `(pkg)` — Pure-Lin audio buffer, RIFF WAVE, FLAC lossless codec, Ogg container, and DSP pipeline (filters, resampling, FFT, effects). `lin add lin-community/audio`
- [lin-community/audio-mixer](https://github.com/lin-community/audio-mixer) `(pkg)` — Pure-Lin software audio mixer with multi-voice polyphony, gain/pan buses, fade envelopes, and soft clipping. `lin add lin-community/audio-mixer`
- [lin-community/mp3](https://github.com/lin-community/mp3) `(pkg)` — Pure-Lin MPEG-1 Layer III (MP3) audio decoder with `@NoGC` synthesis filterbank built on `audio`. `lin add lin-community/mp3`
- [lin-community/raylib](https://github.com/lin-community/raylib) `(ffi)` — Raylib 5 dynamic FFI bindings and idiomatic 2D/3D graphics, input, and audio wrapper for Lin. `lin add lin-community/raylib`
- [lin-community/sdl3](https://github.com/lin-community/sdl3) `(ffi)` — SDL3 core C API dynamic FFI bindings and idiomatic Lin wrappers for windowing, events, 2D rendering, audio, and timers. `lin add lin-community/sdl3`
- [lin-community/wgpu](https://github.com/lin-community/wgpu) `(ffi)` — WebGPU (`wgpu-native`) C API dynamic FFI bindings and idiomatic Lin wrappers for GPU compute and rendering. `lin add lin-community/wgpu`
- [lin-community/gfx-ffi](https://github.com/lin-community/gfx-ffi) `(ffi)` — Dynamic `core.ffi` + `std.ffi` bindings for Vulkan 1.3 and OpenGL 3.3 Core / 4.6 with pure-Lin vertex layout, 4x4 matrix helpers, and managed GPU objects. `lin add lin-community/gfx-ffi`
- [lin-community/ffmpeg](https://github.com/lin-community/ffmpeg) `(ffi)` — Cross-platform dynamic FFI bindings for FFmpeg (`libavformat`, `libavcodec`, `libavutil`, `libswscale`, `libswresample`) via `dynload`, with an offline mock backend for headless CI. `lin add lin-community/ffmpeg`
- [lin-community/video-hw](https://github.com/lin-community/video-hw) `(pkg, ffi)` — Cross-OS hardware video codec bridge implementing `player.VideoCodec` via `dynload` with dynamic probing for VideoToolbox, VA-API (`libva`), NVENC/NVDEC, and MediaCodec. `lin add lin-community/video-hw`
- [lin-community/webp](https://github.com/lin-community/webp) `(ffi)` — WebP (`libwebp`) dynamic FFI bindings and idiomatic image encoding/decoding wrapper. `lin add lin-community/webp`
- [lin-community/jpeg](https://github.com/lin-community/jpeg) `(ffi)` — JPEG (`libjpeg-turbo` / TurboJPEG) dynamic FFI bindings and idiomatic image encoding/decoding wrapper. `lin add lin-community/jpeg`
- [lin-community/openal](https://github.com/lin-community/openal) `(ffi)` — OpenAL 1.1 (`OpenAL Soft`) dynamic FFI bindings and idiomatic 3D spatial audio wrappers. `lin add lin-community/openal`
- [lin-community/miniaudio](https://github.com/lin-community/miniaudio) `(ffi)` — `miniaudio` dynamic FFI bindings and idiomatic Lin wrappers for high-level audio engine/sound playback, spatialization, and low-level audio devices. `lin add lin-community/miniaudio`
- [lin-community/godot](https://github.com/lin-community/godot) `(ffi, gen)` — Godot 4 GDExtension 4.2–4.4 C ABI SDK, math/Variant types, extension registry, and `std.gen` binding & `.gdextension` manifest generator. `lin add lin-community/godot`
- [mogud/lin-godot](https://github.com/mogud/lin-godot) — Parcel Shift showcase demonstrating Godot 4 GDExtension bindings, codegen, and hot updates.

### Wanted

| Item | Scope | Difficulty | Status | Claim / Discuss |
| :--- | :---: | :---: | :---: | :--- |
| Pure-Lin video codecs (H.264/VP9/AV1) | `pkg` | Hard | ⚪ Wanted | [Open issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml&title=Wanted%3A+Pure-Lin+video+codecs) |

---

## Embedded, IoT & Bare-Metal

### Available

- **`core.arch` / `core.mmio` / `core.sync`** `(std)` — Bare-metal register access, interrupts, atomics, and `@NoGC` primitives for RV32IMFD, RV64IMFD, and ARM Cortex-M.
- [lin-community/draw2d](https://github.com/lin-community/draw2d) `(pkg)` — Zero-dependency 2D software framebuffer, `@NoGC` raster primitives (RGB565/RGBA8888/Mono1), clipping, and built-in bitmap font renderer. `lin add lin-community/draw2d`
- [lin-community/mcu-hal](https://github.com/lin-community/mcu-hal) `(pkg)` — Pure-Lin zero-GC bare-metal MCU/board HAL with STM32F4, ESP32-C3, and RP2040 drivers and board presets. `lin add lin-community/mcu-hal`
- [lin-community/mqtt](https://github.com/lin-community/mqtt) `(pkg)` — Pure-Lin MQTT 3.1.1 and MQTT 5.0 packet codec and TCP client library built on `std.net`. `lin add lin-community/mqtt`
- [lin-community/coap](https://github.com/lin-community/coap) `(pkg)` — Pure-Lin RFC 7252 CoAP IoT protocol binary codec, RFC 7959 Block1/Block2 options, and `std.net` UDP client/server. `lin add lin-community/coap`
- [lin-community/modbus](https://github.com/lin-community/modbus) `(pkg)` — Zero-dependency pure-Lin Sans-IO Modbus RTU/TCP codec with `@NoGC` protocol core (CRC-16/MODBUS, FC01–FC06, FC15–FC16) and optional `ModbusTcpClient`. `lin add lin-community/modbus`
- [lin-community/can](https://github.com/lin-community/can) `(pkg)` — Pure-Lin `@NoGC` CAN 2.0A/2.0B/CAN-FD frame codec and DBC signal parser/encoder. `lin add lin-community/can`
- [lin-community/tsdb-ring](https://github.com/lin-community/tsdb-ring) `(pkg)` — Pure-Lin, zero-dependency, `@NoGC` fixed-capacity ring compression buffer for edge time-series using Gorilla XOR F64 and Delta-of-Delta timestamps. `lin add lin-community/tsdb-ring`
- [lin-community/fs-bare](https://github.com/lin-community/fs-bare) `(pkg)` — Zero-GC pure-Lin bare-metal COW block filesystem with dual-slot atomic superblocks, CRC32C integrity, bad-block skip list, and optional `storage` `PageIo` adapter. `lin add lin-community/fs-bare`
- [lin-community/net-bare](https://github.com/lin-community/net-bare) `(pkg)` — Zero-GC pure-Lin bare-metal TCP/IP stack over `net-pkt` with `NetDevice` DIP, ARP cache, IPv4/IPv6/ICMP/ICMPv6, UDP sockets, RFC 9293 TCP state machine, and DHCPv4 codec. `lin add lin-community/net-bare`
- [lin-community/rtos](https://github.com/lin-community/rtos) `(pkg)` — Zero-GC deterministic pure-Lin RTOS kernel core with O(1) priority bitmap scheduler, priority inheritance mutexes, tickless delta timer wheel, bounded IPC primitives, and software watchdog. `lin add lin-community/rtos`
- [lin-community/vmm](https://github.com/lin-community/vmm) `(pkg)` — Platform-agnostic pure-Lin microVM orchestrator freezing the `HypervisorBackend` DIP trait with `GuestMemory`, ELF64/raw boot loader, VirtIO MMIO v2 devices, and offline `MockHypervisorBackend`. `lin add lin-community/vmm`
- [lin-community/lin-os](https://github.com/lin-community/lin-os) `(pkg)` — Pure-Lin zero-GC microkernel OS and unikernel skeleton with UEFI/x86_64/AArch64/RISC-V boot and trap descriptors, 4-level/Sv39 MMU page tables, VFS mounting `fs-bare`, `net-bare`, `rtos` scheduling, syscalls, and interactive shell. `lin add lin-community/lin-os`
- [lin-community/opcua](https://github.com/lin-community/opcua) `(pkg)` — Pure-Lin OPC UA Binary Protocol (IEC 62541) Sans-IO codec, SecureChannel/Session/Subscription state machines, and `smart-socket` TCP transport adapter. `lin add lin-community/opcua`
- [lin-community/s7comm](https://github.com/lin-community/s7comm) `(pkg)` — Pure-Lin Siemens S7comm / ISO-on-TCP (RFC 1006 TPKT, ISO 8073 COTP, S7 PDU) Sans-IO codec, read-only safety guard, and `smart-socket` transport adapter. `lin add lin-community/s7comm`
- [lin-community/energy](https://github.com/lin-community/energy) `(pkg)` — Pure-Lin power and energy telemetry protocol suite covering IEC 60870-5-104, DL/T 645-2007, OCPP 1.6J/2.0.1 JSON-RPC, IEC 61850 MMS-lite BER/TLV, and `smart-socket` TCP adapters. `lin add lin-community/energy`
- [lin-community/nmea](https://github.com/lin-community/nmea) `(pkg)` — Zero-GC pure-Lin bare-metal NMEA 0183 streaming parser/formatter and NMEA 2000 (ISO 11783 / J1939) PGN and Fast-Packet codec over `can`. `lin add lin-community/nmea`
- [lin-community/uds](https://github.com/lin-community/uds) `(pkg)` — Zero-GC pure-Lin bare-metal ISO-TP (ISO 15765-2), UDS (ISO 14229-1) with read-only safety policy lock, and OBD-II (SAE J1979) codec over `can`. `lin add lin-community/uds`
- [lin-community/iso7816](https://github.com/lin-community/iso7816) `(pkg)` — Pure-Lin ISO 7816-3/4 smart card protocol core with APDU codec, ATR parser, BER-TLV codec, `CardTransport` DIP, `CardSession` chaining/PIN verification, and PIV (NIST SP 800-73) reader. `lin add lin-community/iso7816`
- [lin-community/kvm](https://github.com/lin-community/kvm) `(pkg, ffi)` — Linux `/dev/kvm` ioctl hypervisor backend implementing `vmm.backend.HypervisorBackend` via `dynload` with x86_64/aarch64 UAPI ioctl numbers and `kvm_run` ABI layouts. `lin add lin-community/kvm`
- [lin-community/hvf](https://github.com/lin-community/hvf) `(pkg, ffi)` — macOS Hypervisor.framework backend implementing `vmm.backend.HypervisorBackend` via `dynload` dynamic symbol resolution with zero hard-linked frameworks. `lin add lin-community/hvf`
- [lin-community/pcsc](https://github.com/lin-community/pcsc) `(pkg, ffi)` — Cross-OS PC/SC smart card reader transport implementing `iso7816.CardTransport` via `dynload` over `PCSC.framework`, `libpcsclite.so.1`, and `winscard.dll`. `lin add lin-community/pcsc`
- [lin-community/serial](https://github.com/lin-community/serial) `(pkg, ffi)` — Cross-OS serial/UART port adapter with `SerialPort` DIP, `LoopbackSerialPort`, NMEA 0183 and Modbus RTU framing helpers, and `dynload` POSIX `termios` / Win32 bridge. `lin add lin-community/serial`
- [lin-community/ble](https://github.com/lin-community/ble) `(pkg, ffi)` — Cross-OS BLE GATT central and scanner adapter with 16/32/128-bit UUIDs, AD-structure parser, `ScanFilter`, connection state machine, `BleAdapter` DIP, `MockBleAdapter`, and `dynload` native bridge. `lin add lin-community/ble`

---

## Data, AI & Scientific Computing

### Available

- [lin-community/linalg](https://github.com/lin-community/linalg) `(pkg)` — Pure-Lin dense Vector, Matrix, and N-dimensional Tensor linear algebra library (LU, QR, Cholesky, linear solvers, and eigensolvers). `lin add lin-community/linalg`
- [lin-community/tensor](https://github.com/lin-community/tensor) `(pkg)` — Pure-Lin strided N-dimensional tensor library with cache-blocked GEMM, NN kernels, and Safetensors/NPY codecs. `lin add lin-community/tensor`
- [lin-community/decimal](https://github.com/lin-community/decimal) `(pkg)` — Pure-Lin, zero-dependency arbitrary-precision `BigInt` and financial `Decimal` arithmetic library. `lin add lin-community/decimal`
- [lin-community/orderbook](https://github.com/lin-community/orderbook) `(pkg)` — Pure-Lin deterministic integer-tick L2/L3 financial matching engine core with price-time priority, GTC/IOC/FOK/PostOnly, STP, O(1) cancel/modify, market impact VWAP analytics, and binary snapshot/event replay. `lin add lin-community/orderbook`
- [lin-community/dataframe](https://github.com/lin-community/dataframe) `(pkg)` — Pure-Lin columnar `DataFrame`/`Series`, CSV/NDJSON codecs, and Apache Parquet Pro reader/writer (`RLE_DICTIONARY`, `DATA_PAGE_V2`, RowGroup statistics/pushdown, Snappy/Gzip/Zstd/LZ4_RAW). `lin add lin-community/dataframe`
- [lin-community/arrow](https://github.com/lin-community/arrow) `(pkg)` — Pure-Lin Apache Arrow columnar memory format, zero-copy buffers and validity bitmaps, typed and nested arrays, `RecordBatch`, Arrow IPC stream/file codec, and vectorized compute kernels. `lin add lin-community/arrow`
- [lin-community/chart](https://github.com/lin-community/chart) `(pkg)` — Pure-Lin SVG and anti-aliased PNG charting library supporting Line, Bar, Area, Scatter, Pie, Nice-Number auto scales, and three editorial themes. `lin add lin-community/chart`
- [lin-community/tiktoken](https://github.com/lin-community/tiktoken) `(pkg)` — Pure-Lin O(N log N) BPE tokenizer compatible with OpenAI `cl100k_base` and `o200k_base`. `lin add lin-community/tiktoken`
- [lin-community/vec-index](https://github.com/lin-community/vec-index) `(pkg)` — Pure-Lin embedded vector search index with Flat, HNSW, SQ8 quantization, metadata filtering, and CRC32 snapshots. `lin add lin-community/vec-index`
- [lin-community/expr](https://github.com/lin-community/expr) `(pkg)` — Pure-Lin safe expression and rule engine with a lexer, Pratt parser, flat-arena AST, stack bytecode compiler, and bounded VM. `lin add lin-community/expr`
- [lin-community/mcp](https://github.com/lin-community/mcp) `(pkg)` — Pure-Lin Model Context Protocol (MCP) SDK with Sans-IO JSON-RPC, `McpServer`/`McpClient`, stdio framing, Streamable HTTP/SSE, and strict schema checks. `lin add lin-community/mcp`
- [lin-community/agent](https://github.com/lin-community/agent) `(pkg)` — Pure-Lin AI agent orchestration loop with `PolicyGuard` fail-closed rules, hard token/step/tool budgets, lock-free tool dispatch, and optional KV memory. `lin add lin-community/agent`
- [lin-community/llm](https://github.com/lin-community/llm) `(pkg)` — Pure-Lin OpenAI-compatible LLM HTTP API client with chat completions, tool calling, embeddings, model listing, and SSE streaming. `lin add lin-community/llm`
- [lin-community/llama](https://github.com/lin-community/llama) `(ffi)` — `llama.cpp` C API dynamic FFI bindings and idiomatic Lin wrappers for local LLM inference. `lin add lin-community/llama`
- [lin-community/onnxruntime](https://github.com/lin-community/onnxruntime) `(ffi)` — ONNX Runtime C API dynamic FFI bindings and idiomatic Lin wrappers for ML inference. `lin add lin-community/onnxruntime`

---

## Security & Cryptography

### Available

- **`std.hash`** `(std)` — Built-in CRC32, FNV-1a, and SHA-256.
- **`std.crypto`** `(std)` — Built-in hardware-accelerated cryptography primitives (AES-GCM, ChaCha20-Poly1305, SHA-256/384/512, HMAC, HKDF, X25519, Ed25519, P-256, RSA, X.509).
- **`std.tls`** `(std)` — Built-in RFC 8446 TLS 1.3 client and single-certificate server with OS root certificate loading.
- [lin-community/jwt](https://github.com/lin-community/jwt) `(pkg)` — Pure-Lin RFC 7519/7515/7517 JSON Web Token (JWT/JWS) signing, constant-time verification (HS256/384/512, RS256/384/512, PS256/384/512, ES256, EdDSA), JWKS parsing, claims validation, and Bearer helpers. `lin add lin-community/jwt`
- [lin-community/argon2](https://github.com/lin-community/argon2) `(pkg)` — Pure-Lin RFC 9106 Argon2id/Argon2i/Argon2d password hashing and PHC string format library. `lin add lin-community/argon2`
- [lin-community/gm](https://github.com/lin-community/gm) `(pkg)` — Pure-Lin Chinese national cryptography (SM2, SM3, SM4) suite with HMAC/PBKDF2/HKDF-SM3, SM4 ECB/CBC/CTR/GCM, and SM2 signing and encryption. `lin add lin-community/gm`
- [lin-community/pqc](https://github.com/lin-community/pqc) `(pkg)` — Pure-Lin Post-Quantum Cryptography: FIPS 202 (SHA-3, SHAKE), FIPS 203 (ML-KEM-512/768/1024), and FIPS 204 (ML-DSA-44/65/87). `lin add lin-community/pqc`
- [lin-community/blake3](https://github.com/lin-community/blake3) `(pkg)` — Pure-Lin BLAKE3 cryptographic hash, keyed hash, XOF, and key derivation library with `@NoGC` compression. `lin add lin-community/blake3`
- [lin-community/hpke](https://github.com/lin-community/hpke) `(pkg)` — Pure-Lin RFC 9180 Hybrid Public Key Encryption (HPKE) supporting DHKEM(X25519, HKDF-SHA256) with AES-GCM and ChaCha20-Poly1305. `lin add lin-community/hpke`
- [lin-community/oauth2](https://github.com/lin-community/oauth2) `(pkg)` — Pure-Lin Sans-IO OAuth 2.0 (RFC 6749 / PKCE / RFC 8628) and OIDC Core client with JWKS caching, ID token validation, and TLS 1.3 HTTPS transport. `lin add lin-community/oauth2`
- [lin-community/auth-extra](https://github.com/lin-community/auth-extra) `(pkg)` — Pure-Lin RFC 4226/6238 HOTP/TOTP (Base32, `otpauth://` URI, recovery codes) and legacy OpenBSD BCrypt migration helper. `lin add lin-community/auth-extra`
- [lin-community/asn1](https://github.com/lin-community/asn1) `(pkg)` — Pure-Lin, zero-dependency strict ASN.1 DER/PEM codec with Flat Arena TLV, OID registry, and X.509 v3 / PKCS#10 CSR support. `lin add lin-community/asn1`
- [lin-community/tlcp](https://github.com/lin-community/tlcp) `(pkg)` — Pure-Lin GM/T 0024 TLCP dual-certificate SM2/SM3/SM4 secure transport with optional mTLS and GM/T 0009 `SM2Cipher` DER wire format. `lin add lin-community/tlcp`
- [lin-community/acme](https://github.com/lin-community/acme) `(pkg)` — Pure-Lin RFC 8555 ACME v2 client with Sans-IO state machine, EdDSA/ES256 JWS, pluggable HTTP-01/DNS-01 hooks, CSR finalization, and certificate renewal checks. `lin add lin-community/acme`
- [lin-community/webauthn](https://github.com/lin-community/webauthn) `(pkg)` — Pure-Lin WebAuthn / Passkeys server verification library with constant-time challenge/origin checks, COSE/CBOR duplicate-key rejection, and ES256/RS256/EdDSA attestation. `lin add lin-community/webauthn`
- [lin-community/keyring](https://github.com/lin-community/keyring) `(pkg)` — Pure-Lin encrypted secret vault and keyring abstraction using Argon2id and AES-256-GCM with atomic writes and key zeroization. `lin add lin-community/keyring`
- [lin-community/rsa](https://github.com/lin-community/rsa) `(pkg)` — Pure-Lin RSA-2048/3072/4096 (PKCS#1 v1.5, PSS, OAEP) and deterministic RFC 6979 ECDSA (P-256, P-384, secp256k1). `lin add lin-community/rsa`
- [lin-community/authz](https://github.com/lin-community/authz) `(pkg)` — Pure-Lin unified RBAC, multi-tenant domain, ABAC (safe `expr` VM), and ReBAC authorization engine with Casbin-style model/CSV loading, atomic hot-reload snapshots, policy combiners, and audit traces. `lin add lin-community/authz`
- [lin-community/ldap](https://github.com/lin-community/ldap) `(pkg)` — Pure-Lin LDAPv3 client and Sans-IO RFC 4511/4515 codec reusing `asn1` and `tls`, with StartTLS, SASL PLAIN/EXTERNAL, strict filter/DN escaping, BER anti-bomb caps, and password zeroization. `lin add lin-community/ldap`
- [lin-community/captcha](https://github.com/lin-community/captcha) `(pkg)` — Pure-Lin captcha library generating distorted text, math, and slider cutout PNGs via `draw2d`/`image` with stateless HMAC-SHA256 tokens and bounded anti-replay `ReplayCache`. `lin add lin-community/captcha`
- [lin-community/bastion](https://github.com/lin-community/bastion) `(pkg, tool)` — Pure-Lin dual-mode zero-trust bastion host powered by `smart-http`, TLS 1.3/mTLS and TLCP, RFC 4253 SSH-2 server, WebAuthn Passkey and TOTP 2FA, zero-CDN console, and tamper-evident compliance exporter. `lin add lin-community/bastion`

---

## Configuration & Serialization

### Available

- **`std.json`** `(std)` — Built-in JSON support paired with reflection-free `@Serialize` codegen.
- [lin-community/dotenv](https://github.com/lin-community/dotenv) `(pkg)` — Lightweight, zero-dependency `.env` file parser and environment loader. `lin add lin-community/dotenv`
- [lin-community/toml](https://github.com/lin-community/toml) `(pkg)` — Pure-Lin TOML v1.0 parser, document AST, path query helpers, and deterministic serializer. `lin add lin-community/toml`
- [lin-community/csv](https://github.com/lin-community/csv) `(pkg)` — Pure-Lin RFC 4180 CSV and TSV parser, serializer, and header-mapped record codec. `lin add lin-community/csv`
- [lin-community/yaml](https://github.com/lin-community/yaml) `(pkg)` — Pure-Lin YAML 1.2 Core Schema parser, multi-document loader, serializer, and `std.json` bridge. `lin add lin-community/yaml`
- [lin-community/msgpack](https://github.com/lin-community/msgpack) `(pkg)` — Pure-Lin MessagePack and RFC 8949 CBOR binary serialization codecs with `std.json` interoperability. `lin add lin-community/msgpack`
- [lin-community/protobuf](https://github.com/lin-community/protobuf) `(pkg, gen)` — Pure-Lin Protocol Buffers (proto2/proto3) binary wire codec, `.proto` schema parser, and `std.gen` source code generator. `lin add lin-community/protobuf`
- [lin-community/json-schema](https://github.com/lin-community/json-schema) `(pkg)` — Pure-Lin JSON Schema Draft 2020-12 compiler and validator with a flat arena, precompiled regex patterns, and structured validation errors. `lin add lin-community/json-schema`
- [lin-community/cbor](https://github.com/lin-community/cbor) `(pkg)` — Pure-Lin zero-dependency RFC 8949 CBOR codec with deterministic encoding, strict UTF-8 validation, and anti-bomb bounds. `lin add lin-community/cbor`
- [lin-community/config](https://github.com/lin-community/config) `(pkg)` — Pure-Lin layered configuration loader with defaults, TOML/YAML/JSON/`.env` files, env prefix mapping, dotted-path typed queries, secret redaction, and debounced atomic hot reload. `lin add lin-community/config`

---

## Text, Parsing & Identifiers

### Available

- **`std.strings`** `(std)` — Built-in string helpers and `StringBuilder`.
- **`std.encoding`** `(std)` — Built-in Hex and Base64 codecs.
- [lin-community/bytes](https://github.com/lin-community/bytes) `(pkg)` — Pure-Lin binary encoding, endianness I/O, ZigZag/hex, and ASCII supplement to built-in `std.bytes` / `core.bits`. `lin add lin-community/bytes`
- [lin-community/uuid](https://github.com/lin-community/uuid) `(pkg)` — Pure-Lin RFC 9562 UUID v4 (random) and UUID v7 (time-ordered) generator and parser. `lin add lin-community/uuid`
- [lin-community/ulid](https://github.com/lin-community/ulid) `(pkg)` — Pure-Lin lexicographically sortable ULID (with monotonic generator) and URL-safe NanoID generator. `lin add lin-community/ulid`
- [lin-community/semver](https://github.com/lin-community/semver) `(pkg)` — Pure-Lin SemVer 2.0.0 parser, comparator, and version constraint matcher. `lin add lin-community/semver`
- [lin-community/glob](https://github.com/lin-community/glob) `(pkg)` — Pure-Lin glob pattern matcher supporting `*`, `**`, `?`, character classes, brace alternation, and filesystem matching. `lin add lin-community/glob`
- [lin-community/markdown](https://github.com/lin-community/markdown) `(pkg)` — Pure-Lin CommonMark and GFM Markdown AST parser, safe HTML renderer, and heading/TOC extractor. `lin add lin-community/markdown`
- [lin-community/regex](https://github.com/lin-community/regex) `(pkg)` — Pure-Lin, zero-dependency, linear-time regular expression engine using Thompson NFA and PikeVM. `lin add lin-community/regex`
- [lin-community/xml](https://github.com/lin-community/xml) `(pkg)` — Pure-Lin, zero-dependency XML 1.0 pull parser, flat-arena DOM, and strict-escaping writer with DTD/ENTITY expansion disabled by default. `lin add lin-community/xml`
- [lin-community/encoding](https://github.com/lin-community/encoding) `(pkg)` — Pure-Lin, zero-dependency character set transcoding (ASCII, Latin-1, Windows-1252, UTF-16LE/BE, GBK, GB18030) and Unicode NFC/NFD normalization. `lin add lin-community/encoding`
- [lin-community/diff](https://github.com/lin-community/diff) `(pkg)` — Pure-Lin Myers O(ND) linear-space diff with unified patch parse/apply and line/word/char comparison. `lin add lin-community/diff`
- [lin-community/pdf-gen](https://github.com/lin-community/pdf-gen) `(pkg)` — Pure-Lin write-only PDF 1.4 generator with FlateDecode, Standard-14 and TrueType Type0/CIDFontType2 CJK font embedding, auto-paginated tables, vector primitives, and image XObjects. `lin add lin-community/pdf-gen`
- [lin-community/pdf](https://github.com/lin-community/pdf) `(pkg)` — Pure-Lin PDF parser, stream filter decoder (Flate/Predictor, ASCIIHex, ASCII85, LZW, RunLength, DCT), ToUnicode CMap CJK/Latin text and coordinate extractor, outlines, metadata, and basic AcroForm reader. `lin add lin-community/pdf`
- [lin-community/xlsx](https://github.com/lin-community/xlsx) `(pkg)` — Pure-Lin OOXML `.xlsx` reader and writer with sparse cell storage, sharedStrings deduplication, and bounded ZIP/XML parsing. `lin add lin-community/xlsx`
- [lin-community/tzdb](https://github.com/lin-community/tzdb) `(pkg)` — Zero-dependency pure-Lin IANA timezone database, POSIX TZ rule evaluator, and RFC 8536 TZif v2/v3 parser with `@NoGC` offset lookup. `lin add lin-community/tzdb`
- [lin-community/highlight](https://github.com/lin-community/highlight) `(pkg)` — Pure-Lin syntax highlighter emitting XSS-safe light/dark HTML and 24-bit ANSI (`NO_COLOR`-aware) terminal output. `lin add lin-community/highlight`
- [lin-community/text-rope](https://github.com/lin-community/text-rope) `(pkg)` — Pure-Lin zero-dependency balanced AVL piece-tree rope for large-document editing, UTF-8 safe boundaries, line indexing, cross-piece KMP search, and bounded undo/redo. `lin add lin-community/text-rope`
- [lin-community/validator](https://github.com/lin-community/validator) `(pkg)` — Composable pure-Lin field validator with structured multi-error collection and built-in rules for Email, URL, IPv4/IPv6/CIDR, UUID, ISO Date, Luhn, Decimal, Regex, China Mobile, Resident ID, and USCC. `lin add lin-community/validator`
- [lin-community/sanitize](https://github.com/lin-community/sanitize) `(pkg)` — Pure-Lin whitelist HTML sanitizer with Strict, UGC, and RichText policies, custom `PolicyBuilder`, entity/control-char URL scheme defense, CSS subset filter, and nesting/size bomb caps. `lin add lin-community/sanitize`
- [lin-community/magic-mime](https://github.com/lin-community/magic-mime) `(pkg)` — Pure-Lin zero-dependency `@NoGC` file magic-byte type sniffer and anti-spoofing/anti-polyglot upload validator. `lin add lin-community/magic-mime`
- [lin-community/i18n](https://github.com/lin-community/i18n) `(pkg)` — Pure-Lin internationalization library with BCP-47 locale parsing and fallback chains, CLDR plural rules, safe named interpolation, and TOML/JSON/KV/`@Embed` bundle loaders. `lin add lin-community/i18n`
- [lin-community/pinyin](https://github.com/lin-community/pinyin) `(pkg)` — Zero-dependency pure-Lin Hanzi-to-Pinyin engine with 3,774 GB2312/CJK readings, 220+ polyphone phrase Trie disambiguation, 5 output styles, and `PinyinMatcher` prefix/acronym search. `lin add lin-community/pinyin`
- [lin-community/docx](https://github.com/lin-community/docx) `(pkg)` — Pure-Lin OOXML `.docx` (WordprocessingML) builder and reader reusing `zip`, `xml`, `image`, `chart`, and `bytes`, with styled runs, headings, lists, tables, DrawingML images/charts, headers/footers, hyperlinks, metadata, and zip-slip/XXE guards. `lin add lin-community/docx`
- [lin-community/pptx](https://github.com/lin-community/pptx) `(pkg)` — Pure-Lin OOXML `.pptx` (PresentationML) builder and reader reusing `zip`, `xml`, `image`, `chart`, and `bytes`, with 16:9/4:3 slides, masters/layouts, styled text boxes, shapes, tables, embedded images/charts, speaker notes, metadata, and zip-slip/XXE guards. `lin add lin-community/pptx`
- [lin-community/report](https://github.com/lin-community/report) `(pkg)` — Pure-Lin declarative BI report engine uniting `dataframe`, `decimal`, `chart`, `barcode`, `icons`, `xlsx`, `pdf-gen`, and `table` with bands, watermarks, dynamic pagination, aggregations, and XLSX/PDF/HTML/Table renderers. `lin add lin-community/report`

---

## Compression & Archives

### Available

- [lin-community/tar](https://github.com/lin-community/tar) `(pkg)` — Pure-Lin POSIX ustar and GNU/PAX-compatible tar archive reader, writer, and safe filesystem extractor. `lin add lin-community/tar`
- [lin-community/gzip](https://github.com/lin-community/gzip) `(pkg)` — Pure-Lin RFC 1951 DEFLATE, RFC 1950 zlib, and RFC 1952 gzip compression and decompression library. `lin add lin-community/gzip`
- [lin-community/zip](https://github.com/lin-community/zip) `(pkg)` — Pure-Lin ZIP archive reader and writer with Store and Deflate support. `lin add lin-community/zip`
- [lin-community/lz4](https://github.com/lin-community/lz4) `(pkg)` — Pure-Lin, zero-dependency LZ4 block and frame compression library with xxHash32. `lin add lin-community/lz4`
- [lin-community/zstd](https://github.com/lin-community/zstd) `(ffi)` — Zstandard (`libzstd`) FFI bindings and idiomatic compression/decompression wrapper for Lin via dynamic loading. `lin add lin-community/zstd`
- [lin-community/zstd-pure](https://github.com/lin-community/zstd-pure) `(pkg)` — Pure-Lin RFC 8878 Zstandard (`zstd`) compression and decompression library with XXH64 checksum support. `lin add lin-community/zstd-pure --as zstd`
- [lin-community/brotli](https://github.com/lin-community/brotli) `(pkg)` — Pure-Lin, zero-dependency RFC 7932 Brotli decompressor and LZ77/Huffman compressor. `lin add lin-community/brotli`
- [lin-community/acorn](https://github.com/lin-community/acorn) `(pkg, tool)` — Self-healing pure-Lin modern archiver, library, and CLI featuring ACRN chunked/solid multi-codec compression (Zstd/LZ4/Brotli/Gzip/Store), hardware AES-256-GCM + Argon2id + BLAKE3 authenticated encryption, Reed-Solomon recovery records, Zip/Tar compatibility, cross-platform desktop integration, and [project site](https://lin-community.github.io/acorn/). `lin add lin-community/acorn`

---

## Source Generators

### Available

- **`std.gen`** `(std)` — SDK for third-party pure-Lin source generators registered via `[[generators]]` in `lin.toml`.
- **`@Serialize`** `(std)` — Built-in reflection-free JSON `ToJson` / `FromJson` codegen.
- [lin-community/derive](https://github.com/lin-community/derive) `(gen)` — Pure-Lin `std.gen` source generator for `@Clone`, `@Builder`, `@Debug`, and `@Eq`. `lin add lin-community/derive`
- [lin-community/cli-gen](https://github.com/lin-community/cli-gen) `(gen)` — Pure-Lin `std.gen` source generator for strongly typed CLI argument parsing, help text, and subcommand dispatch. `lin add lin-community/cli-gen`
- [lin-community/gen-kit](https://github.com/lin-community/gen-kit) `(pkg)` — Pure-Lin deterministic source-code writer, escaping, casing, and identifier/keyword helpers for `std.gen` generators. `lin add lin-community/gen-kit`
- [lin-community/bridge-core](https://github.com/lin-community/bridge-core) `(pkg)` — Pure-Lin shared IR, source extraction, FFI validation, CLI binding, and `std.gen` runner core for mobile and native bridge generators. `lin add lin-community/bridge-core`

---

## FFI & Dynamic Loading

### Available

- [lin-community/dynload](https://github.com/lin-community/dynload) `(ffi)` — Cross-platform safe dynamic library loading foundation with candidate path resolution, cooperative loader lock, atomic registry with handle retirement, and thin `dlopen`/`LoadLibraryA` wrappers. `lin add lin-community/dynload`

---

## Showcase Projects

- [api-gateway-example](https://github.com/lin-community/api-gateway-example) — Dual-plane pure-Lin API gateway showcase: L7 HTTP control plane (`router`, HS256 JWT, smart gzip, Prometheus, ULID, `.env`) + L4 TCP realtime push plane (`smart-socket` `SharedBytes` zero-copy room broadcast).
- [ruoyi-lin](https://github.com/lin-community/ruoyi-lin) — Full-stack enterprise RBAC admin system built with pure-Lin backend (`web-kit`, `db`, `orm`, `grove`, `xlsx`, `kv`, `sysinfo`, optional `keyring` vault, `shared-wasm`, optional MySQL) and Vue 3 + TypeScript + Vite single-binary frontend hosting.
- [local-ai-desk](https://github.com/lin-community/local-ai-desk) — Cross-platform local AI RAG + MCP desktop showcase (`grove.webview`, `grove-webview`, `dialogs`, `agent`, `vec-index`, `mcp`, `kv`) with Vue 3 + TypeScript + Vite Lin Cyan Editorial light/dark dual theme.
- [ops-tui](https://github.com/lin-community/ops-tui) — Zero-FFI full-screen terminal operations dashboard (`tui`, `sysinfo`, `grove.http`) featuring Overview/Endpoints/Logs tabs, Lin Cyan Editorial theme, and `NO_COLOR` support.
- [grove-pulse](https://github.com/lin-community/grove-pulse) — Pure-Lin site health prober showcase uniting `grove` modules: HTML SEO/XSS report, Canvas PNG status card, terminal dashboard, and Ed25519-signed archive bundler.
- [secure-core-multiplatform](https://github.com/lin-community/secure-core-multiplatform) — Cross-platform cryptographic core showcase (`gm`, `pqc`, `tls`, `kv`, `bridge-core`) targeting Android (16KB `.so`), iOS (`.a`/XCFramework), and OpenHarmony (`.so`).
- [edge-aiot-replay](https://github.com/lin-community/edge-aiot-replay) — Industrial edge AIoT showcase sharing a `--bare`/`@NoGC` `modbus`/`can` core with bounded `tsdb-ring` offline replay, `(deviceId,bootEpoch,seq)` dedup, and degradable read-only diagnostics.
- [voxel-craft](https://github.com/lin-community/voxel-craft) — Pure-Lin 3D voxel sandbox showcase (`render3d`, greedy meshing, DDA raycasting, deterministic WASM & optional desktop OpenGL).
- [stage3d-sandbox](https://github.com/lin-community/stage3d-sandbox) — Pure-Lin 3D rigged terrain & physics sandbox showcase (`render3d`, `physics3d`, `gltf` skinning, BVH picking, WASM & desktop).
- [iron-bastion](https://github.com/lin-community/iron-bastion) — Pure-Lin destructible tank arena & 2P deterministic WebSocket lockstep showcase (`ecs`, `physics2d`, `smart-socket`, replay & WASM).
- [jump-quest](https://github.com/lin-community/jump-quest) — Pure-Lin 2D precision platformer showcase with coyote time, jump buffer, ghost replays, and deterministic WASM.
- [media-pdf-studio](https://github.com/lin-community/media-pdf-studio) — Pure-Lin multimedia container, SIMD YUV/resize, and PDF inspection studio showcase (`media`, `pdf`, `pdf-gen`, WASM).
- [neon-survivor-2d](https://github.com/lin-community/neon-survivor-2d) — Pure-Lin horde-survivor 2D game showcase scaling to 1,000+ entities (`ecs`, `draw2d`, `audio-mixer`, deterministic WASM & desktop).
- [Lin Arena](https://github.com/mogud/arena) ([Live Demo](https://mogud.github.io/arena/)) — Multiplayer space racer sharing one flight simulation across the browser WASM client and native Lin WebSocket server.
- [Lin Synth](https://github.com/mogud/synth) ([Live Demo](https://mogud.github.io/synth/)) — Four-track synthesizer and step sequencer with a real-time audio engine shared across desktop and web.
- [Pixel Studio](https://github.com/mogud/pixel) ([Live Demo](https://mogud.github.io/pixel/)) — Browser pixel art studio switching between WebAssembly and JavaScript builds of the same Lin source.
- [Parcel Shift](https://github.com/mogud/lin-godot) — Godot 4 game driven by a native Lin GDExtension with generated bindings and runtime hot updates.
- [Mosslight Defense](https://github.com/mogud/tower) — Native tower defense game that loads or rolls back `.lbc` hot-update patches mid-game.
- [LinScope](https://github.com/mogud/scope) — Dual-channel oscilloscope firmware with fixed-point FFT and live waveform rendering on bare-metal RISC-V.
- [RV32 Emulator](https://github.com/mogud/rv32) — RISC-V (`RV32IM`) emulator written in Lin with an ELF loader, UART, timer, and framebuffer.
- [Star Typist](https://github.com/mogud/type) — Native Windows typing trainer with staged exercises, custom word lists, and live charts.

### Official Examples

- [HTTP Server](https://github.com/linlang-dev/lin/tree/main/examples/http_server) — Minimal HTTP/1.1 server built on `std.http`.
- [Static File Server](https://github.com/linlang-dev/lin/tree/main/examples/static_server) — Zero-dependency pure-Lin static file HTTP server CLI (`std.cli` / `std.http` / `std.fs`) with MIME and path-safety tests.
- [Shared Plugin](https://github.com/linlang-dev/lin/tree/main/examples/shared_plugin) — `bare` + `shared` zero-runtime C ABI dynamic library example (`@Export`).
- [Bare-Metal RV32](https://github.com/linlang-dev/lin/tree/main/examples/bare_riscv32) — `bare` + `unsafe` RISC-V bare-metal UART output example.
- [Mobile Library](https://github.com/linlang-dev/lin/tree/main/examples/mobile_lib) — `shared` mobile library example targeting Android, OHOS, iOS, and the iOS simulator.

---

## How to Contribute

1. **Pick or propose an item:** Browse the `Wanted` tables above or our [**2D Capability Mesh Roadmap (`T1–T8 × V1–V8`)**](ROADMAP.md) (reusable LV libraries + 8 industry seed pools), then open a [Wanted Package issue](https://github.com/lin-community/awesome-lin/issues/new?template=wanted_package.yml) or a [Roadmap Claim / Free Proposal issue](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) (brand-new ideas outside the seed pool are always welcome!).
2. **Claim it:** Comment on the issue with your repository link. Claims inactive for **14 days** without visible code/updates may be reopened so others can jump in.
3. **Build & publish:** Write tests (`lin test`), test `lin publish --dry-run`, and publish to [`packages`](https://linlang-dev.github.io/packages/).
4. **Update the list:** Open a short PR moving the entry from `Wanted` to `Available` in `README.md` (and `README.zh-CN.md` if you'd like).

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on `std` vs. third-party packages and submission quality.

## License

Licensed under the [Apache License 2.0](LICENSE).

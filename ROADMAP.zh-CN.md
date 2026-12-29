<div align="center">

# Lin 社区四层分形生态蓝图 v3.0（Roadmap）

**一花一世界 · 一叶一菩提 —— 6 大核心主轴同步推进 × 相互验证 × 10 大共用大动脉 × 19 张单库/单系统深度设计卡**

[**返回 Awesome Lin 清单**](README.zh-CN.md) · [**自由认领任意项 / 脑补新提案**](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) · [**官方包索引**](https://linlang-dev.github.io/packages/) · [**贡献指南**](CONTRIBUTING.md)

[English](ROADMAP.md) | 简体中文

</div>

---

> **治理总纲：高兼容、可扩展、功能可克制但核心绝不能少、零样子货。**
> - **全量并发开放认领（不限时间、不限并发人数）**：6 大主轴、长尾孵化池与 19 张设计卡中的**任意待建项、阶段二硬化目标，以及跳出清单的任意全新脑补创意**，即日起全面开放社区并发认领——绝不设名额锁或排期锁！
> - **三道客观质量闸门（防低质 PR 爆炸，绝不误伤高质量贡献者）**：
>   1. **先上架索引再提 1 行收录 PR**：独立库必须先发布并确认上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 索引，才允许向 `awesome-lin` 提交 1 行收录 PR（保持首页 `README.zh-CN.md` 极度克制，天然挡掉空壳与假仓）；
>   2. **先开 Issue 认领 + 强制勾选 5 项硬自检（严禁盲提占位 PR）**：开工前通过 [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 开 Issue 认领并勾选 5 项硬自检（三件套+`--race` `0w`、`@Bench`、真实外部对拍或无头 `Mock*`、LV DAG `scripts/check_lv.py`、安全合规红线）；
>   3. **14 天无可见可编译进展自动释放认领**：连续 **14 天**无可见可编译提交即自动释放，防止占坑停滞。

---

## 当前进展总览（`2026-12-29` · Lin `0.22.0` 预发布周期）

> **状态徽章说明：**
> - `✅ 本地已达 A（待 0.22.0 GA 发布）` — 已在本地冻结 `lin 0.22.0-dev`（`d511180`）通过四档优化差分 + `--race` + 跨目标 `0w` 独立验证，按 Option A 待 `0.22.0` 正式版统一复验后按 4 波次拓扑顺序上架官方索引。
> - `🚧 阶段 B 冲刺 S（v0.3 升级 / Gate 7 真工具对拍）` — 正聚焦旗舰 `v0.3` 升级、`smart-http`/`smart-socket` 性能统一、真机 GPU/上游动态库实连、容器互操作与长稳故障注入冲刺 `S`。
> - `🌱 开放认领（Open to Claim）` — 远期垂直孵化方向与扩展项，欢迎社区通过 [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 立即并发认领。

### 阶段 A（`All-to-A` + `31 / 31` 蓝图缺口清零）：已封板 PASS（`248/251` 活跃仓）

- **生态成熟度基线（共 `251` 个活跃仓，覆盖 L1–L4、Showcases、旗舰系统、Campaign 4 与阶段 A 蓝图仓）：** **`38 S` + `210 A` = `248/251`**，**可修 `C` 档 `0` 个**，**已审计层级遗留 `B` 档 `0` 个**。
- **蓝图核心缺口数 = `0 / 31`（Gates A + B + C 全部独立验证 PASS！）：** 全部 31 个新建仓均为本地已验 `A` 档，待 `0.22.0 GA` 统一官方复验与拓扑发版（Option A）：
  - **Stage A（`10/10` Gate A PASS）：** `fs-bare`、`net-bare`、`crdt`、`diagram`、`ime`、`iso7816`、`sanitize`、`ua`、`validator`、`captcha`
  - **Stage B（`13/13` Gate B PASS）：** `smart-http`、`rtos`、`vmm`、`gb28181`、`opcua`、`s7comm`、`energy`、`nmea`、`uds`、`docx`、`pptx`、`flags`、`ldap`
  - **Stage C（`8/8` Gate C PASS）：** `lin-os`、`hvf`、`kvm`、`oci`、`pcsc`、`serial`、`ble`、`video-hw`
- **发布依赖图与 CI 规范：** `199+` 个库仓组成 `4` 个拓扑发布波次、**`0` 依赖环**；`203+` 个仓通过本地 LV 分层校验；`167` 个仓（`168` 个工作流文件）完成稳定版 CI 升级。
- **仅剩 3 个非活跃修复仓等待 `0.22.0` GA：** `msgpack`（`#128`）与 `protobuf`（`#133`）（均受上游编译器缺陷阻塞，修复已合入上游 `main`，待 `beta.4`/GA 复验），外加空模板仓 `lin-pkg-template`。上游 `linlang-dev/lin` 当前 **`0` 个 open issue**（`#1–#148` 已全部关闭，`#146`/`#147`/`#148` 修复已合入 main 待 `beta.4`/GA 复验）。
- **阶段 B（`9/9` 全部独立验证 PASS · 冻结 `lin 0.22.0-dev @ d511180`）：**
  - **Wave 1（`4/4` PASS）：** `zip`（`7fc8ac8`，`js-none 0w`，`23/23 ×4`）、`dotenv`（`32bf833`，`js-none 0w`，`12/12 ×4`）、**`edge v0.3`**（`49e065d`：`smart-http ^0.1.0` + `quic ^0.1.0` H3/Alt-Svc + SM2 `tlcp ^0.1.4` 双证书 + 零 CDN 控制台，`18/18 ×4`，`10` 基准）、**`tram v0.3`**（`5bd4580`：`smart-http ^0.1.0` + `std.http` `ka=0` + 7 LEGO 适配器，默认 `24/24 ×4` / `lego` `27/27 ×4`，`10` 基准）。
  - **Wave 2（`5/5` PASS）：** **`bastion v0.3`**（`52eb446`：`smart-http ^0.1.0` + SM2 `tlcp ^0.1.4` + 零 CDN 控制台与合规报告，`15/15 ×4`，`6` 基准）、**`lindb v0.3`**（`666be34`：`smart-socket ^0.2.3` PG-Wire v3 + `SSLRequest` TLS 1.3 + WAL 混沌长稳，`13/13 ×4`，`5` 基准）、**`lin-redis v0.3`**（`8834e33`：`smart-socket ^0.2.3` RESP2/3 + TLS 1.3 `PSYNC` 故障切换，`11/11 ×4`，`5` 基准）、**`media-hub v0.3`**（`a99bab4`：`gb28181 ^0.1.0` + `webrtc ^0.1.0` WHIP/WHEP SFU + 零 CDN 控制台，`18/18 ×4`，`7` 基准）、**`lin-s3 v0.3`**（`0090f50`：`smart-http ^0.1.0` S3 入口 + SM2 `tlcp ^0.1.4` 双证书 + 零 CDN 控制台，`12/12 ×4`，`3` 基准）。
  - **Stage 1 L3 `smart-socket`/`smart-http` 统一（`14/14` 独立验证 PASS · 冻结 `d511180`）：**
    - *Web（`smart-http ^0.1.0`）：* `router`（`ca95069`，`28/28 ×4`）、`engine-io`（`8ce7689`，`46/46 ×4`）、`mcp`（`1249510`，`25/25 ×4`）、`grove`（`8652c18`，opt-in `smart_http`，`26/26` pkgs / `grove/web 34/34 ×4`）。
    - *MQ（`smart-socket ^0.2.3`）：* `kafka`（`b8f8c08`，`42+1s ×4`）、`amqp`（`19d84af`，`28+1s ×4`）、`nats`（`836c4b5`，`28/28 ×4`）、`mqtt`（`23eda3c`，`26/26 ×4`）。
    - *DB / 缓存 / 工业（`smart-socket ^0.2.3`）：* `mysql`（`0431ace`，`42/42 ×4`）、`postgres`（`6ec6517`，`30+1s ×4`）、`mongo`（`aea2a4c`，`16/16 ×4`）、`redis`（`afab408`，`23/23 ×4`）、`memcached`（`54866d9`，`15/15 ×4`）、`modbus`（`289df1a`，`9/9 ×4`，`--bare 0w`）。
  - **Stage 2 与命名同步：** 上游零 `libc` Linux `ioctl` Shim（`feat/runtime-linux-ioctl-shim` @ `bb4ace3`，四架构验证零 `PT_INTERP`/`DT_NEEDED`，本地已验待用户确认推送）；定稿 **Option B 15 仓短命名**（`webrtc`、`service`、`storage`、`ime`、`oci`、`player`、`queue`、`authz`、`flags`、`sanitize`、`ua`、`energy`、`edge`、`bastion`、`media-hub`；`lin-s3`/`lin-redis`/`lindb`/`lin-os`/`tram` 保持不变）。
  - **现已活跃启动：** **Stage 3A** Gate 7 外部互操作基准。
- **阶段一本地完备交付件（待 `Lin 0.22.0` GA 后统一发版注册）：**
  - **`tram` v0.2.0（`L4`，6 层无环 DAG）：** 5 层加固 `/_install` 安装向导（HMAC 签名 `install.lock` 永久 404 熔断）、零 CDN `/_docs` 交互文档、OpenAPI 3.1 `components.schemas`、`tram docs gen [--check]`、`TRAM001–TRAM010` 静态护栏、`starter` / `pro`（11 适配器）/ `gov-pqc` 三档预设；CLI `1.64 MiB`，演示应用 `5.17 MiB`，`10` 组跨目标 `check --deny-warnings` `0w`，`pro,gov-pqc 30/30`（3 档），`starter 21/21 ×4`。
  - **`lin-s3` v0.2.0（`L4`，对标 RustFS/MinIO）：** S3 核心 + Multipart + RS(`4+2`) 纠删码 Bit-rot 自动自愈 + WORM + TOTP 防重放 + AES-256-GCM 加密 `iam.wal` + `loom-ui` Web Console；剥离二进制 `5.57 MiB`，`7/7 ×4`，HTTP `/healthz` `85.9k req/s`，OpenSSL 3 TLS 1.3 mTLS 实测通过。
  - **`service` v0.1.0（`L2`，新建）：** 零环微服务治理骨架（4 层配置、LIFO 排空、Nacos/etcd/Memory 发现与 LB、非幂等零重试熔断调用、Prometheus Golden Signals + OTel W3C `traceparent`、强制 `X25519MLKEM768` TLS 1.3 mTLS 策略）；`5/5 ×4`。
  - **5 大旗舰 v0.2.0（全部完成无环 DAG 模块化）：**
    - `edge`（`3.8 MiB`，`13/13 ×4`，`/healthz` `50.3k req/s`，CLI TLS 1.3/mTLS 失败关闭参数，WS/gRPC 5B/流式 2 MiB 代理，Nacos/etcd，OTel — 现已升级至 `v0.3` `49e065d`）；
    - `lindb`（`4.13 MiB`，`10/10 ×4`，PG Wire v3.0 TLS 1.3/mTLS + SCRAM-SHA-256，复合索引，`ALTER TABLE` WAL 恢复，外键，子查询，真实 `SIGKILL` 崩溃恢复 — 现已升级至 `v0.3` `666be34`）；
    - `lin-redis`（`3.33 MiB`，`8/8 ×4`，Streams + WaiterHub 阻塞操作 + TLS 1.3/mTLS + `PSYNC` 主从复制，`457.9k SET / 574.7k GET ops/s`，`SIGKILL` RDB+AOF+Stream 恢复 — 现已升级至 `v0.3` `8834e33`）；
    - `bastion`（`5.5 MiB`，`12/12 ×4`，HTTPS TLS 1.3 mTLS，Passkey WebAuthn + TOTP，真 SSH/WS→SSH-2 TCP 代理，SSRF 防护，主机私钥清零 — 现已升级至 `v0.3` `52eb446`）；
    - `media-hub`（`4.0 MiB`，`15/15 ×4`，6 并发监听，`22.4k req/s` HLS `.m3u8`，合法 188B MPEG-TS，GB/T 28181 PS/SIP Digest 重放防护，TLS 1.3 mTLS HTTPS/RTMPS — 现已升级至 `v0.3` `a99bab4`）。
  - **5 进程全栈端到端联调（`edge` + `tram` + `lindb` + `lin-redis` + `lin-s3`）：** 剥离二进制总计 **`21.69 MiB`**，空闲 RSS 总计 **`38.70 MiB`**，压测后 RSS 总计 **`55.59 MiB`**，全项通过且零残留进程/端口。
  - **Campaign 4 — `10/10` 全新纯 Lin 基础与协议库：** `pinyin`、`i18n`、`svg`（XSS/SSRF 加固）、`icons`（208 个原创 24×24 `.rodata` 图标）、`report`（4 渲染器）、`quic`（QUIC v1 + H3 + QPACK）、`webrtc`（ICE-Lite/DTLS/SRTP/WHIP/WHEP）、`authz`（RBAC/ABAC/ReBAC + Casbin）、`webhook`（Standard Webhooks 1.0 + SSRF 失败关闭）、`queue`（Memory/Redis/SQL DIP + DLQ + cron）。
  - **阶段 A — `31/31` 蓝图仓全量清零（Gates A+B+C PASS）：**
    - *裸机 / OS / 虚拟化：* `fs-bare`、`net-bare`、`rtos`、`vmm`（`HypervisorBackend` DIP）、`lin-os`（无环 DAG，挂载 `fs-bare`+`net-bare`+`rtos`）、`hvf`（`774L`，`dynload ^0.1.5`）、`kvm`（`792L`，`dynload ^0.1.5`）、`oci`（无环 DAG，复用 `vmm`/`tar`/`gzip`/`zstd-pure`/`s3`）；
    - *高性能 HTTP 与网络：* `smart-http`（基于 `smart-socket` + `tls` 0.5.0 + 可选 `tlcp`，RFC 9112 走私防护、池化 `RequestCtx`、基数路由、`SwitchableProtocol`）；
    - *工业 / 能源 / 车控 / 读卡 / 硬件：* `gb28181`、`opcua`、`s7comm`、`energy`、`nmea`、`uds`、`iso7816`（`CardTransport` DIP）、`pcsc`、`serial`、`ble`、`video-hw`（`player.VideoCodec` DIP）；
    - *协同办公与 Web 刚需：* `docx`、`pptx`、`crdt`、`diagram`、`ime`、`sanitize`、`ua`、`validator`、`captcha`、`flags`、`ldap`。
  - **`14` 个应用/系统完成无环 DAG 模块化（`0` 环）：** `tram`、`lin-s3`、`edge`、`lindb`、`lin-redis`、`bastion`、`media-hub`、`lin-os`、`oci`，以及 5 个 Showcase（`ops-tui`、`grove-pulse`、`local-ai-desk`、`api-gateway-example`、`secure-core-multiplatform`）。
  - **L4 FFI `7/7` 清零：** `ffmpeg`（`C → A`，12 符号可审计 C shim）、`gfx-ffi`（76 项 Vulkan 1.3 引用）、`window`（新增 16 符号 Wayland 客户端并平滑回退 X11）、`raylib`（273 符号）、`sdl3`（169 符号）、`dialogs`（tinyfd + tray + 零 DLL 回退）、`godot`（17 个 Godot 4 类 + `extension_api.json` 代码生成）。当前通过无头 `Mock*` 与严格 `clang -O2 -Wall -Wextra -Werror` 原生 C ABI shim 验证；`raylib`、`sdl3`、`hvf`、`kvm`、`pcsc`、`serial`、`ble` 与 `video-hw` 需待 `dynload 0.1.5` 发布后跟进发版。
  - **基础底座、中间件与跨端桥接：** `db`（线程安全 `ConnectionPool`）、`migrate`（`@Embed` 滚动迁移与 `ROLL001–ROLL006`）、`cbor`（RFC 8949）、`webauthn`（由 `msgpack` 迁至 `cbor`）、`magic-mime`（29 格式 `@NoGC` 魔数嗅探）、`bridge-core` + `ios`/`android`/`ohos`-bridge、`gui-kit`/`player`/`gui`/`video`/`media`、`wasm32-wasi` 升级（`cache`、`resilience`、`prometheus`、`grove`）、Campaign 1 L1/L3 批次（`ansi`、`semver`、`ulid`、`sysinfo`、`zip`、`csv`、`search`、`tilemap`、`cmdkit`、`memcached`、`graphql`、`aws`、`coap`、`imap`、`cdp`、`uuid`、`mongo`、`kafka`、`k8s`、`git`、`repl`、`fsnotify`、`llm` [原生 TLS 零 `curl`]、`s3`、`xlsx`、`chart`、`tui`、`pdf`、`orm`、`nacos`、`clickhouse`、`tls` `A→S`、`agent`），以及 4 个退役旧仓导流横幅（`crypto`、`hmac`、`prop-test`、`web-api`）。

### 阶段 B（`A → S` 生产级硬化与 Gate 7 跨实现互操作）

| 工作流 | 当前状态 | 诚实的 `A → S` 差距与攻关点 |
| :--- | :---: | :--- |
| **`0.22.0` GA 统一复验与按序发布（Option A）** | `🚧 阶段 B 冲刺 S` | 阶段 B 期间社区仓继续锁定 `d511180`；待 `lin 0.22.0` 正式版发布后统一复验；解封 `msgpack`（`#128`）与 `protobuf`（`#133`）；先发 `dynload 0.1.5`，再按 4 波次 DAG 顺序发布。 |
| **Gate 7 真实外部二进制对拍** | `🚧 阶段 B 冲刺 S` | `quic` 对拍外部 `curl --http3-only` / `quic-go`；`webrtc` 对拍真实浏览器 WHIP/WHEP；真 `psql`/`redis-cli`/`aws-cli`/Nacos/etcd/Kafka/Mongo/QEMU/LibreOffice 联调；补齐 `S3TlcpServer` / `EdgeTlcpServer` / `bastion` SM2 双证书闭环与 `tram` 生成 TS SDK 的 `tsc --noEmit`。 |
| **真 GPU / 窗口 / 上游 FFI 实机测试** | `🚧 阶段 B 冲刺 S` | 接入真实上游 FFmpeg、Vulkan/Metal GPU（`wgpu` + `window` + `miniaudio`）、Raylib、SDL3、Godot 4、Wayland/Win32、PC/SC、BLE、串口与硬解宿主；待 `0.22.0` GA 复验 `raylib` 中超过 8 个浮点寄存器的 ABI 边界（`DrawTexturePro`/`DrawModelEx`）。 |
| **旗舰 `v0.3` 硬化与性能统一** | `✅ 阶段 B 9/9 与 Stage 1 14/14 PASS` | 阶段 B 9/9 与 Stage 1 L3 `smart-socket`/`smart-http` 14/14 全部独立验证 PASS；Stage 2 零 `libc` Linux `ioctl` @ `bb4ace3` 本地已验（待确认推送）；现活跃推进：**Stage 3A** Gate 7 外部互操作基准。 |

### 开放认领清单（`🌱 开放认领` — 远期垂直方向与扩展项）

**31 / 31** 个核心蓝图仓现已**全部在本地建成并通过 `A` 档独立验证**（`0 / 31` 缺口剩余）！以下远期垂直孵化方向与扩展项继续开放社区开发者通过 [`claim_roadmap.yml`](https://github.com/lin-community/awesome-lin/issues/new?template=claim_roadmap.yml) 并发认领：

| 领域 | 开放提案与扩展项 | 认领建议 |
| :--- | :--- | :--- |
| **企业身份扩展** | `saml`（SAML 2.0 SP Metadata/AuthnRequest/Assertion XML-DSig） | 与已建成的 `ldap`（`A` 档）及 `authz`/`oauth2`/`webauthn` 配套。 |
| **7 大远期垂直孵化方向** | `workflow`/`agent-harness`、`orderbook`/`ledger`、`geo`/`lin-maps-nav`、`lin-mail`/`lin-drive`、`lin-emu`/`lin-browser-core`、`arrow`/`lin-olap`、`pcap`/`mdns`/`lin-tunnel` | 准入条件与合规红线见 [07-longtail-incubator.md](roadmap/07-longtail-incubator.md)。 |
| **硬化与真机实测贡献** | Gate 7 外部工具互操作脚本、真 QEMU/KVM/HVF/MCU/PLC/智能卡硬件测试日志与 `A → S` 性能剖析 PR | 欢迎认领主轴 1–6 任一既有 `A` 档包共同冲刺 `S`。 |

---

## 四层分形蓝图结构（Level 0 → Level 3）

```mermaid
flowchart TD
    L0["Level 0: ROADMAP.zh-CN.md / ROADMAP.md (全生态总网 · 6 大主轴 · 10 大动脉 · 开放宪章)"]
    P1["01 主轴 1: 微服务 · 云原生 · 分布式存储"]
    P2["02 主轴 2: Lin-OS · RTOS · MicroVM 虚拟化"]
    P3["03 主轴 3: 工业 PLC · 能源 · 海洋 · 车控 · 读卡"]
    P4["04 主轴 4: 音视频 · 直播 · 完整 GB28181 · RTC"]
    P5["05 主轴 5: 游戏 · 3D/物理 · GPU 窗口反哺"]
    P6["06 主轴 6: Office · Excel · BI 图表 · 报表反哺"]
    P7["07 长尾孵化池: 14 项冷门高刚需单库（14/14 本地 A）+ 7 垂直池"]
    Cards["Level 2: roadmap/cards/*.md (19 张单库/单系统深度设计卡 · 竞品三维对比 · Gate 1-7)"]
    LV["Level 3: L4 应用/FFI -> L3 协议/中间件 -> L2 引擎/核心 -> L1 基础算法 严格无环依赖"]

    L0 --> P1 & P2 & P3 & P4 & P5 & P6 & P7
    P1 & P2 & P3 & P4 & P5 & P6 & P7 --> Cards --> LV
```

---

## 六大主轴同步推进 × 相互验证共振全景

```mermaid
flowchart LR
    P1["主轴 1: 微服务 · 云原生 · 存储"]
    P2["主轴 2: Lin-OS · RTOS · VMM"]
    P3["主轴 3: 工业 · 能源 · 海洋 · 车控"]
    P4["主轴 4: 音视频 · 直播 · GB28181 · RTC"]
    P5["主轴 5: 游戏 · 3D · GPU 与窗口"]
    P6["主轴 6: WPS/Office · BI · 报表"]

    P1 <-->|"MicroVM 沙箱承载 edge/lin-fn; vmm 复用 net-pkt/storage"| P2
    P2 <-->|"--bare 共用内核/fs-bare/net-bare/mcu-hal 真板与 QEMU 验证"| P3
    P3 <-->|"Modbus/OPC-UA 告警联动 GB28181 抓拍; smart-mqtt/tsdb-ring 互通"| P4
    P5 -->|"真实 wgpu/window/miniaudio/TrueType 反哺桌面播放器与渲染"| P4
    P5 -->|"GPU+OS 窗口+IME+字体排版反哺 gui-kit 桌面办公壳"| P6
    P6 -->|"loom-ui+chart+svg+icons+xlsx/pdf 报表反哺全部后台与导出"| P1
    P6 -->|"SCADA/能源/安防日报导出与监控大盘组件"| P3
    P4 <-->|"edge CDN 分发 + lin-s3 录像归档 + lin-redis 弹幕"| P1
```

### 六大主轴交叉验证矩阵

| 主轴 | 状态（`2026-12-29`） | 核心建设方向与互证关系 |
| :--- | :---: | :--- |
| **[01 微服务 · 云原生 · 存储](roadmap/01-microservices-cloud.md)** | `✅ v0.3 本地 A · 🚧 Stage 1/3A` | `smart-http`、`tram v0.3`、`edge v0.3`、`lin-s3 v0.3`、`lindb v0.3`、`lin-redis v0.3`、`bastion v0.3` 全部 **PASS**，协同 `service`、`quic`、`authz`、`webhook`、`queue`、`flags`、`ldap`、`validator`、`captcha`、`sanitize`、`ua`。现活跃：Stage 1 L3 14 仓统一与 Stage 3A Gate 7 基准。 |
| **[02 Lin-OS · RTOS · 虚拟化](roadmap/02-lin-os-virtualization.md)** | `✅ 8/8 本地已达 A（待 GA）` | **阶段 A 已清零！** `fs-bare`、`net-bare`、`rtos`、`lin-os`（无环 DAG）、`vmm`（`HypervisorBackend`）、`hvf`（`774L`）、`kvm`（`792L`）与 `oci`（无环 DAG）全部通过 Gates A–C 独立验证。阶段 B 推进真 QEMU/KVM/HVF 启动实测。 |
| **[03 工业 · 能源 · 海洋 · 车控](roadmap/03-industrial-iot-edge.md)** | `✅ 核心 + 9/9 新库本地 A` | **阶段 A 已清零！** `opcua`、`s7comm`、`energy`、`nmea`、`uds`、`iso7816`、`pcsc`、`serial`、`ble` 均本地达 A，与 `tsdb-ring`/`modbus`/`can`/`smart-mqtt`/`mqtt`/`mcu-hal`/`coap` 协同。阶段 B 推进真 PLC/设备/硬件联调。 |
| **[04 音视频 · 直播 · GB28181 · RTC](roadmap/04-av-live-rtc.md)** | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | **阶段 A 与 B 均已清零！** `media-hub v0.3`（`a99bab4`：`gb28181` + `webrtc` WHIP/WHEP SFU + 零 CDN 控制台）**PASS**，协同 `gb28181`、`video-hw`、`webrtc`、`ffmpeg`（`C→A`）、`media`、`video`、`player`。现活跃：Stage 3A 浏览器 WHIP/WHEP 与真实 FFmpeg/硬解实测。 |
| **[05 游戏 · 3D · GPU 窗口反哺](roadmap/05-games-3d-creative.md)** | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | L4 FFI `7/7` 清零（`gfx-ffi`、`window`+Wayland、`raylib`、`sdl3`、`dialogs`、`godot`、`ffmpeg`），`gui-kit`/`gui`/`tilemap` 达 A，7 个 Showcase 通过验证；阶段 B 聚焦真机 GPU/Metal/Vulkan/上游库与 `wgpu`+`miniaudio` 联调。 |
| **[06 WPS/Office · BI · 报表反哺](roadmap/06-office-bi-workspace.md)** | `✅ 核心 + 5/5 协同本地 A` | **阶段 A 已清零！** `docx`、`pptx`、`crdt`、`diagram` 与 `ime` 均已本地达 A，协同 `xlsx`、`chart`、`svg`、`icons`、`report`、`pdf`、`pdf-gen`、`pinyin`、`i18n`、`zip`（`js-none 0w` PASS）、`csv`。阶段 B 推进 LibreOffice/MS Office 与真机 GPU/IME 实测。 |

---

## 十大跨主轴共用大动脉

| # | 共用大动脉 | 核心库 | LV 层级 | 当前状态 |
| :-: | :--- | :--- | :---: | :---: |
| 1 | **微服务治理骨架** | `service` + `resilience` + `config` | L1/L2/L3 | `✅ 本地已达 A` |
| 2 | **高性能传输与加密** | `smart-socket` ↔ `smart-http` ↔ `tls` / `tlcp` ↔ `grpc` / `ws` / `quic` | L2 | `✅ 本地已达 A / S` |
| 3 | **持久化与纠删码** | `storage` + `erasure` + `raft` | L1/L2 | `✅ 本地已达 A / S` |
| 4 | **零信任身份与观测** | `otel` + `prometheus` + `auth-extra` + `jwt` + `oauth2` + `webauthn` + `cbor` + `authz` | L1/L3 | `✅ 本地已达 A / S` |
| 5 | **Web/桌面 UI 与图表** | `loom-ui` + `gui-kit` + `svg` + `icons` + `chart` | L2/L3 | `✅ 本地已达 A` |
| 6 | **封包与抗弱网隧道** | `net-pkt` + `lin-link` + `smux` + `rudp` | L2/L3 | `✅ 本地已达 A / S` |
| 7 | **原生 GPU/窗口/音频** | `window` + `wgpu` + `miniaudio` + `font` + `text` + `gfx-ffi` | L2/L4 | `🚧 阶段二冲刺 S` |
| 8 | **时序压缩与消息总线** | `tsdb-ring` + `smart-mqtt` + `nats` + `kafka` | L3 | `✅ 本地已达 A / S` |
| 9 | **数据与商业报表导出** | `dataframe` + `xlsx` + `pdf-gen` + `report` + `barcode` | L2/L3 | `✅ 本地已达 A / S` |
| 10 | **裸机与安全基础算法** | `bytes` + `encoding` + `zstd-pure`/`lz4`/`gzip` + `gm` + `mcu-hal` + `magic-mime` | L1/L3 | `✅ 本地已达 A / S` |

---

## 后期开放扩展宪章（0 破坏接入第 7/8/N 主轴）

1. **严格单向依赖（`scripts/check_lv.py --strict`）**：`L4 (应用/FFI/旗舰) → L3 (协议/中间件) → L2 (引擎/核心) → L1 (零依赖基础) → std/core`。跨层扩展一律通过 DIP Trait（`PageIo`、`VideoCodec`、`Registry`、`GfxSurface`、`CardTransport`、`ByteStreamPort`、`HypervisorBackend`）注入。
2. **新主轴准入三问**：任何新主轴或大提案只需说明：① 复用哪 `>=3` 条既有大动脉；② 能为哪些主轴提供反向验证或生态收益；③ 列出明确克制边界与 Gate 1–7 真外部工具验收方案。
3. **冷门高刚需库与长尾孵化**：14 项高频刚需单库现已 **14/14 全部本地达 A**（`cbor`、`magic-mime`、`i18n`、`pinyin`、`authz`、`migrate`、`queue`、`webhook`、`sanitize`、`ua`、`validator`、`captcha`、`flags`、`ldap`）；可选扩展 `saml` 与 **7 大远期垂直方向**在 [07-longtail-incubator.md](roadmap/07-longtail-incubator.md) 开放认领。

---

## 完整分形导航表（7 份领域卷 + 19 张深度设计卡，一键直达）

### Level 1 — 六大核心主轴与长尾孵化池（7 份）

| 编号 | 领域卷 | 当前状态 | 核心涵盖方向 |
| :---: | :--- | :---: | :--- |
| `01` | [roadmap/01-microservices-cloud.md](roadmap/01-microservices-cloud.md) | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | 主轴 1：`smart-http`、`tram`、`service`、`lin-s3`、`edge v0.3`、`lindb`/`lin-redis`/`bastion`、`nacos`/`etcd`/`grpc`/`otel`/`quic` |
| `02` | [roadmap/02-lin-os-virtualization.md](roadmap/02-lin-os-virtualization.md) | `✅ 8/8 本地已达 A（待 GA）` | 主轴 2：`lin-os` 微内核、`rtos`、`fs-bare`/`net-bare`、`vmm` (`kvm`/`hvf`)、`oci` |
| `03` | [roadmap/03-industrial-iot-edge.md](roadmap/03-industrial-iot-edge.md) | `✅ 核心 + 9/9 本地 A` | 主轴 3：`modbus`/`can`/`smart-mqtt`/`tsdb-ring`/`mcu-hal`/`coap` + `opcua`/`s7comm`/`energy`/`nmea`/`uds`/`iso7816`/`pcsc`/`serial`/`ble` |
| `04` | [roadmap/04-av-live-rtc.md](roadmap/04-av-live-rtc.md) | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | 主轴 4：`media-hub`、`webrtc`、`ffmpeg`（`C→A`）、`media`/`video`/`player` + `gb28181`/`video-hw` |
| `05` | [roadmap/05-games-3d-creative.md](roadmap/05-games-3d-creative.md) | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | 主轴 5：L4 FFI `7/7`、`gui-kit`/`gui`/`tilemap`、Showcase + 阶段 B 真机 GPU/音频/`wgpu`/`miniaudio` 联调 |
| `06` | [roadmap/06-office-bi-workspace.md](roadmap/06-office-bi-workspace.md) | `✅ 核心 + 5/5 本地 A` | 主轴 6：`xlsx`、`chart`、`svg`、`icons`、`report`、`pdf`/`pdf-gen`、`pinyin`/`i18n` + `docx`/`pptx`/`crdt`/`diagram`/`ime` |
| `07` | [roadmap/07-longtail-incubator.md](roadmap/07-longtail-incubator.md) | `✅ 14/14 本地 A · 🌱 7 垂直池开放` | 长尾孵化池：14/14 冷门高刚需单库已清零（`saml` 扩展与 7 大远期垂直方向开放） |

### Level 2 — 19 张单库 / 单系统深度设计卡

| # | 深度设计卡 | 归属主轴 | 当前状态 | 核心升级 / 新建目标 |
| :-: | :--- | :---: | :---: | :--- |
| 01 | [service-kit-and-lb.md](roadmap/cards/service-kit-and-lb.md) | 主轴 1 | `✅ 本地已达 A` | `service` v0.1.0 微服务治理骨架（5 大 Trait + P2C/EWMA + PQ TLS 策略） |
| 02 | [grpc-smart-socket-and-nacos.md](roadmap/cards/grpc-smart-socket-and-nacos.md) | 主轴 1 | `✅ 本地已达 A · 🚧 阶段二冲刺 S` | `smart-socket`/`grpc`/`nacos` 2.x 已升级；阶段二对拍真 Nacos/`grpcurl` |
| 03 | [lin-s3-rustfs-minio.md](roadmap/cards/lin-s3-rustfs-minio.md) | 主轴 1 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `lin-s3 v0.3`（`0090f50`：`smart-http`、SM2 `tlcp` 双证书、零 CDN 控制台、`12/12 ×4`） |
| 04 | [lin-edge-v02.md](roadmap/cards/lin-edge-v02.md) | 主轴 1 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `edge v0.3`（`49e065d`：`smart-http`、`quic` H3、SM2 `tlcp`、零 CDN 控制台、`18/18 ×4`） |
| 05 | [lindb-and-lin-redis-v02.md](roadmap/cards/lindb-and-lin-redis-v02.md) | 主轴 1 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `lindb v0.3`（`666be34`，`13/13 ×4`）与 `lin-redis v0.3`（`8834e33`，`11/11 ×4`）：`smart-socket`、TLS 1.3 `PSYNC`、WAL 混沌长稳 |
| 06 | [lin-bastion-v02.md](roadmap/cards/lin-bastion-v02.md) | 主轴 1 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `bastion v0.3`（`52eb446`：`smart-http`、SM2 `tlcp`、零 CDN 控制台与合规报告、`15/15 ×4`） |
| 07 | [auth-otel-cbor-stack.md](roadmap/cards/auth-otel-cbor-stack.md) | 主轴 1 / 全轴 | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | 独立 `cbor` 解绑 `webauthn`；`otel`/`jwt`/`oauth2`/`auth-extra`/`ldap` 待真服务对拍 |
| 08 | [lin-os-rtos-and-vmm.md](roadmap/cards/lin-os-rtos-and-vmm.md) | 主轴 2 | `✅ 8/8 本地已达 A（待 GA）` | `lin-os` + `rtos` + `fs-bare`/`net-bare` + `vmm` (`kvm`/`hvf`) + `oci`（Gates A–C PASS） |
| 09 | [quic-and-http3.md](roadmap/cards/quic-and-http3.md) | 主轴 1 / 4 | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | 纯 Lin `quic` + H3 + QPACK（`8/8 ×4`，已接入 `edge v0.3`）；阶段 B `curl --http3-only`/`quic-go` 对拍 |
| 10 | [game-gpu-window-stack.md](roadmap/cards/game-gpu-window-stack.md) | 主轴 5 → 4/6 | `✅ FFI 7/7 A · 🚧 阶段 B 冲刺 S` | `window`+Wayland、`gfx-ffi`、`raylib`、`sdl3`、`dialogs`、`godot`、`gui-kit`/`gui`/`tilemap`；阶段 B 真机 GPU/音频对拍 |
| 11 | [gb28181-full-stack.md](roadmap/cards/gb28181-full-stack.md) | 主轴 4 / 3 | `✅ 本地已达 A（待 GA）` | 独立完整国标 `gb28181`（MPEG-PS + UDP/TCP SIP + PTZ/历史回放 + GB 35114；Gate B PASS） |
| 12 | [iot-media-hub-v02-and-webrtc.md](roadmap/cards/iot-media-hub-v02-and-webrtc.md) | 主轴 4 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `media-hub v0.3`（`a99bab4`：`gb28181` + `webrtc` + 零 CDN 控制台，`18/18 ×4`）、`ffmpeg`（`C→A`）、`video-hw` |
| 13 | [industrial-protocols-stack.md](roadmap/cards/industrial-protocols-stack.md) | 主轴 3 | `✅ 核心 + 9/9 本地 A` | `coap`/`modbus`/`can`/`smart-mqtt`/`mcu-hal` + `opcua`/`s7comm`/`energy`/`nmea`/`uds`/`iso7816`/`pcsc`/`serial`/`ble`（Gates A–C PASS） |
| 14 | [xlsx-v02-enterprise.md](roadmap/cards/xlsx-v02-enterprise.md) | 主轴 6 | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | `xlsx` 已升级（`20/20 ×4`，流式 `6.9 ms/1k×6`）；阶段 B LibreOffice/百万行 Gate 7 |
| 15 | [chart-svg-icons-report.md](roadmap/cards/chart-svg-icons-report.md) | 主轴 6 | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | `chart`（`11/11`）、`svg`（XSS 加固）、`icons`（208）、`report`（4 渲染器）、`pdf`（`17/17`）、`pdf-gen` |
| 16 | [office-docx-pptx-crdt-diagram.md](roadmap/cards/office-docx-pptx-crdt-diagram.md) | 主轴 6 | `✅ gui-kit + 5/5 本地 A` | `gui-kit` 与 `gui` + `docx`/`pptx`/`crdt`/`diagram`/`ime` 均已本地验证（Gates A–B PASS） |
| 17 | [middleware-b-to-a-batch.md](roadmap/cards/middleware-b-to-a-batch.md) | 主轴 1 / 全轴 | `✅ 本地已达 A · 🚧 阶段 B 冲刺 S` | `db`、`orm`、`kafka`、`mongo`、`k8s`（真 TLS 1.3 mTLS）、`s3`、`llm`（零 `curl`）、`agent`、`git` 均达 A |
| 18 | [c-tier-clearance-and-l1-b-upgrade.md](roadmap/cards/c-tier-clearance-and-l1-b-upgrade.md) | 全轴 Wave 0 | `✅ 可修 C=0 · 遗留 B=0` | `ffmpeg`/`sysinfo`/`ansi` + `zip`（`js-none 0w` PASS）/`csv`/`uuid`/`semver`/`ulid` + `cbor` 清零；仅 `msgpack`/`protobuf` 待 `0.22.0` GA |
| 19 | [tram-framework.md](roadmap/cards/tram-framework.md) | 主轴 1 / 全轴 | `✅ v0.3 本地 A · 🚧 Stage 3A 冲刺 S` | `tram v0.3`（`5bd4580`：`smart-http` + 7 LEGO 适配器 + `ka=0`，默认 `24/24 ×4` / `lego` `27/27 ×4`，6 层无环 DAG） |

---

## 不可逾越的安全与合规红线（零容忍）

1. **内存与密码安全**：`unsafe`/指针/SIMD 热路径必须无溢出减法边界（`end - pos >= N`）；所有解析器/解压器强制防炸弹与路径穿越阻断；密码学严禁秘密索引查表，必须常数时间实现 + `Zeroize()` + `known_hosts` Fail-Closed；KMS 根密钥永不明文落盘。
2. **智能卡 / NFC / RFID 合规红线（`iso7816`/`pcsc`）**：仅支持公开标准协议（ISO 7816、NDEF、EMV 公开目录、PBOC/JT/T 978、PIV/OpenPGP/FIDO2 CTAP2）；**绝对禁止任何非授权破解、密钥爆破、嗅探或防拷贝克隆功能**（禁 Crypto-1 Darkside/Nested）。
3. **车控与金融诚实红线（`uds` / `orderbook` / `ledger`）**：车控协议明确限定科研原型、诊断与仿真座舱，**绝不宣称替代 ISO 26262 ASIL-D 量产线控**；金融撮合与账本核明确限定技术清结算核，不涉及持牌支付通道。
4. **版权与诚实定界**：游戏模拟器严禁包含商业版权 ROM/BIOS；浏览器核严禁套壳 WebView；未实现的操作系统平台必须返回显式 `.Unsupported` 错误，严禁静默返回 `0`。

---

## 6 条硬验收标准（Gate 1–7）与自由认领流程

1. **三件套与跨目标 `0` 告警**：`lin fmt --check .`、`lin check --deny-warnings --include-tests`、`lin test --no-cache`（`--opt none/size/speed` + `--race`）及适用跨目标（`x86_64-linux`/`wasm32-wasi`/`js-none`/`--bare`）全 `0w`。
2. **LV 分层与纯 Lin 边界**：通过 `scripts/check_lv.py --strict`（零环、零向上依赖）；纯 Lin 包不手写 `pure` 且非测试 `src/` 零 FFI；`L4` 硬件 FFI 统一基于 `dynload >=0.1.5` 并自带无头 `Mock*` 驱动。
3. **安全与对抗测试**：覆盖 `0/1/7/8/15/16/17B`、截断、畸形、防炸弹与并发竞态测试，遵守全部安全合规红线。
4. **真实外部工具或标准向量对拍（零假壳）**：提供 1 分钟可复现的主流外部客户端/工具互操作（如 `curl`/`psql`/`redis-cli`/`aws-cli`/`ffmpeg`/`LibreOffice`/`QEMU`）或公开 RFC/ISO 测试向量验证。
5. **基准与双语文档**：包含核心热路径 `@Bench` 基准、中英文 `README`（诚实写清边界）与可运行示例。
6. **规范卫生与收录先后顺序**：UTF-8 无 BOM + LF、零本机路径、库仓 `lin.toml` 零 `path =`、无 `v` 前缀 SemVer Tag，**先上架 [`linlang-dev/packages`](https://linlang-dev.github.io/packages/) 后再向 `awesome-lin` 提交 1 行收录 PR**。

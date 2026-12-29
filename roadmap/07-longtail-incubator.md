[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[鉴权/OTel/CBOR 底座](cards/auth-otel-cbor-stack.md) · [lin-s3 对象存储](cards/lin-s3-rustfs-minio.md) · [中间件批量升维](cards/middleware-b-to-a-batch.md) · [短板清零与 L1 升级](cards/c-tier-clearance-and-l1-b-upgrade.md)

# 长尾孵化池与冷门高刚需库规划

> **蓝图定位**：慢节奏按需孵化池——**绝不拖累六大核心主轴并发交付**，但统一遵循 Lin 社区 LV 分层规范、DIP Trait 解耦与「核心必保、零样子货」毕业标准，预留清晰插槽欢迎社区开发者随时认领并零破坏接入大矩阵。

> **当前状态（`2026-12-29` · Lin `0.22.0` 预发布周期）：`✅ 14/14 刚需单库全部本地已达 A（Gates A–B PASS）` · `🌱 saml 扩展与 7 大远期垂直方向开放认领`**
> - **已毕业（本地达 A，待 `0.22.0` GA 统一复验发版）：** `cbor`、`magic-mime`、`i18n`、`pinyin`、`policy-auth`、`migrate`、`job-queue`、`webhook` + 阶段 A 新增 `html-sanitize`、`ua-parser`、`validator`、`captcha`（Gate A）、`feature-flag`、`ldap`（Gate B）；
> - **可选扩展与远期垂直方向：** `saml`（SAML 2.0 配套）与 7 大远期垂直方向（含 `workflow`、`orderbook`/`ledger`、`arrow`/`lin-olap`、`lin-mail`/`lin-drive`、`lin-emu`/`lin-browser-core`、`pcap`/`mdns`、`geo` 等）继续开放认领。

---

## 1. 「看似冷门实则高频」生产刚需单库（`14` 个：14/14 全部本地达 A）

> 这些库单看不起眼，但在真实后台、云原生、Web 安全、SaaS、电商与企业集成中**几乎每个项目都会用到**。按 LV 层级由低到高追踪：

| # | 建议包名 | LV | 当前状态（`2026-12-29`） | 竞品对标 | 复用已有底座 | 核心必保能力 / 已验证摘要 | 联动设计卡 / 主轴 |
| :---: | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **1** | **`cbor`** | **L1** | `✅ 本地已达 A` | `ciborium` / `fxamacker/cbor` | `bytes` | **已交付：** `4/4 ×4`（跨 4 目标 `0w`），零依赖 RFC 8949 + 确定性编码 + 防炸弹上限，已解绑 `webauthn` | [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) · [主轴 1](01-microservices-cloud.md) |
| **2** | **`magic-mime`** | **L1** | `✅ 本地已达 A` | `infer` / `mimetype` | `bytes` | **已交付：** `3/3 ×4`（跨 5 目标含 `--bare` `0w`），`@file:NoGC` 29 格式魔数嗅探与防多态伪装（PNG `44.3 ns`，0 allocs） | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **3** | **`html-sanitize`** | **L1** | `✅ 本地已达 A（Gate A PASS）` | `bluemonday` / `ammonia` | 纯 Lin 状态机 | **已交付：** 白名单 HTML/SVG 清洗，防 JS URI/事件处理器/CSS 表达式与 mXSS 嵌套（待 `0.22.0` GA 发布） | [主轴 6](06-office-bi-workspace.md) / [主轴 1](01-microservices-cloud.md) |
| **4** | **`i18n`** | **L2** | `✅ 本地已达 A` | `go-i18n` / `fluent` | `toml` / `yaml` | **已交付：** `3/3 ×4`（跨 4 目标 `0w`），BCP-47 回退链、CLDR 基/序数复数、HTML 转义插值、`BundleSource` DIP（`3.4 us`） | [主轴 6](06-office-bi-workspace.md) / [主轴 5](05-games-3d-creative.md) |
| **5** | **`pinyin`** | **L2** | `✅ 本地已达 A` | `go-pinyin` / `pinyin-pro` | `encoding` / `bytes` | **已交付：** `3/3 ×4`（跨 5 目标含 `--bare` `0w`），零依赖 GB2312 一级 3,774 汉字 + 224 多音词 Trie（`16.5 us`） | [主轴 6](06-office-bi-workspace.md) / [主轴 1](01-microservices-cloud.md) |
| **6** | **`ua-parser`** | **L1** | `✅ 本地已达 A（Gate A PASS）` | `uap-go` / `ua-parser-js` | 零分配解析 | **已交付：** 零分配线性 User-Agent/Client-Hints 分类（Browser/OS/Device/Bot），输入长度硬上限防 ReDoS | [主轴 1](01-microservices-cloud.md) |
| **7** | **`validator`** | **L1** | `✅ 本地已达 A（Gate A PASS）` | `go-playground/validator` | 纯 Lin 校验核 | **已交付：** Schema 校验 + GB 11643 身份证校验码 + GB 32100 统一社会信用代码 + Email/URI/IBAN/Luhn（已接入 `tram v0.3`） | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **8** | **`captcha`** | **L1** | `✅ 本地已达 A（Gate A PASS）` | `base64Captcha` / `gocaptcha` | CSPRNG + HMAC | **已交付：** 自包含 SVG/PNG 验证码与无状态 HMAC-SHA256 签名防重放挑战（零外部 SaaS，已接入 `tram v0.3`） | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |
| **9** | **`policy-auth`**（`casbin` 级） | **L3** | `✅ 本地已达 A` | `casbin` / `OPA-lite` | `expr` / `kv` / `db` | **已交付：** `6/6 ×4`（跨 3 目标 `0w`），统一 RBAC/ABAC(`expr`)/ReBAC（深度上限 16 防环）+ Casbin `.conf/.csv` + 原子热重载（RBAC `5.3 us`） | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |
| **10** | **`migrate`** | **L3** | `✅ 本地已达 A` | `Flyway` / `golang-migrate` | `db` / `blake3` / `storage-kit` | **已交付：** `7/7 ×4`（跨 4 目标 `0w`），零依赖 `@Embed` 滚动迁移引擎（`ROLL001–ROLL006`、锁、SHA-256 校验、Dirty 自锁） | [主轴 1](01-microservices-cloud.md) · [`cards/middleware-b-to-a-batch.md`](cards/middleware-b-to-a-batch.md) |
| **11** | **`job-queue`** | **L3** | `✅ 本地已达 A` | `Sidekiq` / `Asynq` / `River` | `redis` / `db` / `cron` / `resilience` | **已交付：** `4/4 ×4`（跨 3 目标 `0w`），`JobBroker` DIP（Memory/Redis/SQL）、DLQ、cron（WASI 无锁回退）、4-worker `--race`；阶段二补真实 Redis/SQL 对拍 | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **12** | **`feature-flag`** | **L2** | `✅ 本地已达 A（Gate B PASS）` | `Unleash-lite` / `OpenFeature` | `expr` / `blake3` / `config` | **已交付：** 确定性本地/远程开关评估、百分比分桶与人群规则（待 `0.22.0` GA 发布） | [主轴 1](01-microservices-cloud.md) |
| **13** | **`webhook`** | **L3** | `✅ 本地已达 A` | `Svix-lite` | `grove.http` / `tls` / `ip-trie` / `resilience` | **已交付：** `4/4 ×4`（跨 3 目标 `0w`），Standard Webhooks 1.0 恒定时间验签、失败关闭 SSRF 防护、重试/熔断/DLQ 与回环 HTTP 实测（签发 `2.4 us`） | [主轴 1](01-microservices-cloud.md) · [`cards/lin-s3-rustfs-minio.md`](cards/lin-s3-rustfs-minio.md) |
| **14** | **`ldap`**（`saml` 扩展开放） | **L3** | `✅ ldap 本地已达 A（Gate B PASS）` | `go-ldap` / `crewjam/saml` | `asn1` / `tls` / `xml` | **已交付 `ldap`：** LDAPv3 BER/Bind/Search/Modify 与 StartTLS/LDAPS（复用 `asn1`/`tls`）；`saml` 2.0 扩展继续开放认领 | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |

> **安全红线**：`captcha`、`magic-mime`、`html-sanitize`、`webhook`、`ldap`/`saml` 统一遵循无溢出减法边界、防 SSRF/XSS/XXE/XML 签名包裹与恒定时间比对。

---

## 2. 远期垂直领域孵化池（`7` 大方向，按底座成熟度分批开放）

| 孵化方向 | 拟建核心包 / 系统（LV） | 竞品对标 | 复用六大主轴底座 | 准入触发条件 |
| :--- | :--- | :--- | :--- | :--- |
| **AI Agent Harness 与流程编排** | `tensor`(L2)、`pointcloud`(L2)、`agent-harness`(L3)、`robotics`(L3)、`sim-env`(L3)、`workflow`(L3) | LangGraph / Dify / E2B / MuJoCo-lite | [主轴 1](01-microservices-cloud.md)（`vmm` 沙箱、`lindb`）+ [主轴 6](06-office-bi-workspace.md)（`diagram`、`loom-ui`）+ `llm`/`agent` 原生 TLS 升级 | `llm`/`agent` 达 `A` 档 + `vmm` 或 `oci-runtime` 就绪（已本地达 A） |
| **金融撮合与账务清结算核** | `orderbook`(L2 `@NoGC`)、`fix-proto`(L3 `@NoGC`)、`ledger`(L3) | FIX/SBE 撮合引擎 / TigerBeetle-lite | L1 `decimal` + [主轴 1](01-microservices-cloud.md)（`lindb`、`lin-kms`）+ [主轴 6](06-office-bi-workspace.md)（`xlsx`/`report` 对账单） | **合规边界**：严格限定为技术账务与撮合核，不接入持牌支付通道 |
| **离线/在线地图导航与 LBS 电商** | `geo`(L2)、`lin-maps-nav`、`lin-commerce-lbs` | OSM/MVT + 本地生活调度核 | `mmdb`/`ip-trie` + [主轴 1](01-microservices-cloud.md)（`lindb`/`lin-redis`/`lin-edge`）+ [主轴 5](05-games-3d-creative.md)（`gui-kit` GPU 画布）+ `validator` | `lin-edge v0.2` + `gui-kit` GPU 后端就绪 |
| **自托管云盘与邮箱服务端** | `p2p-sync`(L3)、`lin-mail`(L3 MTA+IMAP4rev2/JMAP+SPF/DKIM/DMARC)、`lin-drive` | Nextcloud / Syncthing / Stalwart | [主轴 1](01-microservices-cloud.md)（`lin-s3`/`lindb`/`lin-edge`/`magic-mime`）+ [主轴 4](04-av-live-rtc.md)（`media-player`）+ [主轴 6](06-office-bi-workspace.md)（`docx`/`html-sanitize`/`loom-ui`） | `lin-s3`（含 Web Console）定型 + `imap` 补齐 `IDLE`/MIME |
| **轻量浏览器核与掌机模拟器** | `lin-emu`(NES/GBA `@NoGC`)、`lin-browser-core`（静态文档级） | NetSurf / mGBA / SameBoy | [主轴 5](05-games-3d-creative.md)（`wgpu`+`window`+`miniaudio`+`gui-kit`）+ `font`/`text`/`image`/`tls`/`expr` | **诚实定界**：不做完整 Chrome/V8 或商业 ROM；排在主轴 5 GPU/窗口管线稳固后 |
| **零 JVM 列式湖仓与实时批流** | `arrow`(L2)、`lin-olap`(L3)、`lin-compute`(L3)、`table-catalog`(L3)、`lin-tsdb`(L3) | ClickHouse / Iceberg-lite / DuckDB | `dataframe` + `tsdb-ring` + [主轴 1](01-microservices-cloud.md)（`lin-s3` + `storage-kit` + `erasure`）+ [主轴 6](06-office-bi-workspace.md)（`chart`/`report`） | `lin-s3` 达 `A/S` 且 `arrow` 列式 IPC 格式冻结 |
| **软路由 / 内网穿透 / 抓包防御** | `pcap`(L3)、`mdns`(L3)、`lin-tunnel`(L3)、`lin-router`(L3) | frp / WireGuard-mesh / tcpdump / OpenWrt-lite | `net-pkt`(S) + `ip-trie` + `lin-link` + `smux`(S) + `rudp` + [主轴 1](01-microservices-cloud.md)（`lin-edge`/`loom-ui`） | 主轴 1 网络底座与 `lin-link` 真实 UDP 闭环完成 |

---

## 3. 社区认领与毕业标准（零膨胀闸门）

1. **按需单点认领**：严禁一次预建空壳占位仓；每个认领项通过 [GitHub Issue 认领模板](../.github/ISSUE_TEMPLATE/claim_roadmap.yml) 明确真实下游消费场景与验收范围。
2. **零重复与 LV 分层守卫**：复用既有 `S/A` 底座，遵循 `L4 → L3 → L2 → L1` 单向依赖与 DIP Trait 解耦，禁止跨层倒挂。
3. **毕业即达 `A · 能用`**：首版交付必须完整通过格式化检查、`--deny-warnings` 跨目标 `0w`、`--opt none/size/speed` + `--race` 全绿、`@Bench` 基准、截断/畸形对抗测试与真实外部向量对拍。

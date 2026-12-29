[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[鉴权/OTel/CBOR 底座](cards/auth-otel-cbor-stack.md) · [lin-s3 对象存储](cards/lin-s3-rustfs-minio.md) · [中间件批量升维](cards/middleware-b-to-a-batch.md) · [短板清零与 L1 升级](cards/c-tier-clearance-and-l1-b-upgrade.md)

# 长尾孵化池与冷门高刚需库规划

> **蓝图定位**：慢节奏按需孵化池——**绝不拖累六大核心主轴并发交付**，但统一遵循 Lin 社区 LV 分层规范、DIP Trait 解耦与「核心必保、零样子货」毕业标准，预留清晰插槽欢迎社区开发者随时认领并零破坏接入大矩阵。

---

## 1. 「看似冷门实则高频」生产刚需单库（`14` 个）

> 这些库单看不起眼，但在真实后台、云原生、Web 安全、SaaS、电商与企业集成中**几乎每个项目都会用到**。按 LV 层级由低到高开放认领：

| # | 建议包名 | LV | 竞品对标 | 复用已有底座 | 核心必保能力（拒绝薄壳） | 准入触发条件 | 联动设计卡 / 主轴 |
| :---: | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | **`cbor`** | **L1** | `ciborium` / `fxamacker/cbor` | `bytes` | 完整 **RFC 8949**（确定性编码 Canonical/Core Deterministic、Tag、Byte/Text/Array/Map、Indefinite、硬深度/体积上限防炸弹）+ 零 `std.json` 依赖 | **立即可做**：直接解绑 `webauthn` 对外部 CBOR 实现的传递依赖 | [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) · [主轴 1](01-microservices-cloud.md) |
| **2** | **`magic-mime`** | **L1** | `infer` / `mimetype` | `bytes` | 纯文件头魔数嗅探（图片/音视频/PDF/OOXML/ZIP/TAR/GZ/ZSTD/ELF/Mach-O/PE/SQLite/WASM），绝不信任扩展名，防上传伪装 | `lin-s3` / `web-kit` / 业务后台启用文件上传安全校验时 | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **3** | **`html-sanitize`** | **L2** | `bluemonday` / `ammonia` | `grove.html` / `url` | 白名单标签/属性/URL 协议清洗（严防 `javascript:`/`on*`/`svg` XSS/表单劫持/样式注入），预设 `Strict` / `UGCPolicy` / `RichText` | 后台、CMS、论坛、Webmail 或 `loom-ui` 需要渲染用户富文本时 | [主轴 6](06-office-bi-workspace.md) / [主轴 1](01-microservices-cloud.md) |
| **4** | **`i18n`** | **L2** | `go-i18n` / `fluent` | `toml` / `yaml` | BCP-47 语言匹配回退、CLDR 复数规则（zero/one/two/few/many/other）、命名插值、嵌入式翻译包、缺失键显式告警 | `loom-ui` / `gui-kit` / 办公与多语言出海应用启动时 | [主轴 6](06-office-bi-workspace.md) / [主轴 5](05-games-3d-creative.md) |
| **5** | **`pinyin`** | **L2** | `go-pinyin` / `pinyin-pro` | `encoding` / `bytes` | 常用汉字与 GBK/GB18030 基本区、声调/无声调/首字母简拼输出、常用多音字词典、Trie 前缀检索加速 | 通讯录、城市选择、中文联想搜索或 `ime-core` 启动时 | [主轴 6](06-office-bi-workspace.md) / [主轴 1](01-microservices-cloud.md) |
| **6** | **`ua-parser`** | **L2** | `uap-go` / `ua-parser-js` | `regex` / `bytes` | 零 ReDoS 线性解析 Browser/OS/Device/Bot，含长度硬上限防恶构 UA 攻击 | 审计日志、`lin-edge` 访问分析、设备会话管理上线时 | [主轴 1](01-microservices-cloud.md) |
| **7** | **`validator`** | **L2** | `go-playground/validator` | `regex` / `url` / `decimal` | 规则组合校验 + 本土高频校验（手机号、18 位身份证 GB 11643 校验码、统一社会信用代码 GB 32100、银行卡 Luhn、邮箱、IP/CIDR、金额区间） | `web-kit` / 业务表单 / 电商后台接入时 | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **8** | **`captcha`** | **L2** | `base64Captcha` / `gocaptcha` | `draw2d` / `font` / `image` / `argon2` | 图形干扰扭曲码 + 算术码 + **滑块缺口拼图码**（服务端一次性 Token + 容差窗口 + 防重放 + 限频） | `lin-edge` / `lin-bastion` / 登录抗爆破启用时 | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |
| **9** | **`policy-auth`**（`casbin` 级） | **L3** | `casbin` / `OPA-lite` | `expr` / `kv` / `db` | 统一策略模型：**RBAC + 域/租户 + ABAC（复用 `expr` 安全 VM）+ ReBAC 关系图**、规则热加载、决策审计追踪 | 多租户 SaaS、`lin-bastion`、`lin-s3` IAM 策略细化时 | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |
| **10** | **`migrate`** | **L3** | `Flyway` / `golang-migrate` | `db` / `blake3` / `storage-kit` | 版本化 SQL 上/下迁移、BLAKE3/SHA-256 防篡改校验、咨询锁防并发双跑、dry-run 预览，适配 `postgres`/`mysql`/`sqlite`/`lindb` | 业务服务进入多版本 Schema 演进阶段时 | [主轴 1](01-microservices-cloud.md) · [`cards/middleware-b-to-a-batch.md`](cards/middleware-b-to-a-batch.md) |
| **11** | **`job-queue`** | **L3** | `Sidekiq` / `Asynq` / `River` | `redis` / `db` / `cron` / `resilience` | 持久化异步任务队列（指数退避重试、延迟调度、死信队列 DLQ、唯一键防重、Worker 并发控制、优雅停机、Prometheus 指标） | 百万行 `xlsx` 异步导出、邮件/Webhook 投递、媒体转码等任务 | [主轴 1](01-microservices-cloud.md) / [主轴 6](06-office-bi-workspace.md) |
| **12** | **`feature-flag`** | **L3** | `Unleash-lite` / `OpenFeature` | `config` / `blake3` / `ip-trie` | 百分比灰度（一致性哈希分桶）、白名单/人群规则、多环境快照、远程拉取+本地离线兜底、变更审计 | 多环境灰度发布或 A/B 实验需求出现时 | [主轴 1](01-microservices-cloud.md) |
| **13** | **`webhook`** | **L3** | `Svix-lite` | `grove.http` / `tls` / `ip-trie` / `resilience` | 出站投递（HMAC-SHA256 签名+时间戳防重放、指数退避重试、熔断、**严格 SSRF 内网/IPv6 封禁**）+ 入站验签辅助器 | `lin-s3` 桶事件通知、`job-queue` / 回调系统接入时 | [主轴 1](01-microservices-cloud.md) · [`cards/lin-s3-rustfs-minio.md`](cards/lin-s3-rustfs-minio.md) |
| **14** | **`ldap`** / **`saml`** | **L3** | `go-ldap` / `crewjam/saml` | `asn1` / `tls` / `xml` | **LDAP v3**（BER/Bind/Search/AD 同步，`ldaps://` TLS）；**SAML 2.0**（SP Metadata/AuthnRequest/Assertion XML-DSig 严防 XML 签名包裹攻击与 XXE） | 企业接入 Active Directory / Okta / Keycloak SSO 时 | [主轴 1](01-microservices-cloud.md) · [`cards/auth-otel-cbor-stack.md`](cards/auth-otel-cbor-stack.md) |

> **安全红线**：`captcha`、`magic-mime`、`html-sanitize`、`webhook`、`ldap`/`saml` 统一遵循无溢出减法边界、防 SSRF/XSS/XXE/XML 签名包裹与恒定时间比对。

---

## 2. 远期垂直领域孵化池（`7` 大方向，按底座成熟度分批开放）

| 孵化方向 | 拟建核心包 / 系统（LV） | 竞品对标 | 复用六大主轴底座 | 准入触发条件 |
| :--- | :--- | :--- | :--- | :--- |
| **AI Agent Harness 与流程编排** | `tensor`(L2)、`pointcloud`(L2)、`agent-harness`(L3)、`robotics`(L3)、`sim-env`(L3)、`workflow`(L3) | LangGraph / Dify / E2B / MuJoCo-lite | [主轴 1](01-microservices-cloud.md)（`lin-vmm` 沙箱、`lindb`）+ [主轴 6](06-office-bi-workspace.md)（`diagram-kit`、`loom-ui`）+ `llm`/`agent` 原生 TLS 升级 | `llm`/`agent` 达 `A` 档 + `lin-vmm` 或 `lin-ctr` 就绪 |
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

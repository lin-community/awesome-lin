[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) · [← 主轴 1](../01-microservices-cloud.md)

# 设计卡 19：`tram`（AI-Native 全栈 Web 框架 + 等保三级/国密/反量子 + `@Embed` 滚动迁移）

> **状态（`2026-12-29`）：`✅ 本地已达 A（v0.2.0，待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：** 已完成 6 层无环 DAG 模块化（`src/{core,security,data,web,install,features}/` + `src/tram.lin` 门面）；交付 5 层加固 `/_install` 安装向导（HMAC 签名 `install.lock` 永久 404 熔断 + `TRAM_INSTALL_LOCK_KEY` 生产失败关闭）、零 CDN `/_docs` 交互文档、OpenAPI 3.1 `components.schemas`/`ProblemDetail`、第 10 个子命令 `tram docs gen [--check]`、`TRAM001–TRAM010` 静态护栏及 `starter` / `pro`（11 适配器）/ `gov-pqc`（含国密与后量子混合）三档预设。
> - **实测指标：** CLI `1.64 MiB`、Demo `5.17 MiB`（`aarch64-macos --opt speed --strip`），空闲 RSS `4.2 MiB` / 峰值 `20.5 MiB`；`10` 组跨目标 `check --deny-warnings` `0w`；`minimal 20/20`、`starter 21/21 ×4`、`cmd/tram 1/1`、`gov-pqc 24/24`、`pro,gov-pqc 30/30`（3 档）；`ab -n 5000 -c 32 -k` `/healthz` `94.3k req/s`、`/api/v1/orders` `109.3k req/s`；9 个生成 TS SDK 文件通过 Node v24 `stripTypeScriptTypes`。
> - **阶段二诚实差距：** 离线 `/_install/migrate` 冒烟使用 `DirInstallDbAdapter` + `migrate.MockExecutor`（真实 DB 路径已由单测覆盖）；待补充生成 TS SDK 的 `tsc --noEmit`、外部 Nacos/etcd/Passkey/TLCP 真服务联调与标准库原生 `SIGTERM` 信号挂钩。

## 1. 定位、LV 层级与目标定级

| 维度 | 内容 |
| :--- | :--- |
| **包名 / 定位** | **`tram`**（CLI 同名 `tram`）——对标 Ruby on Rails / Laravel / Django / Loco.rs / Phoenix 的 Lin 生态旗舰全栈应用框架 |
| **LV 层级** | **L4（全栈应用框架 / 脚手架系统）**（底层复用的 `migrate` 为 L3，`db` 连接池与 `loom-ui`/`service-kit` 为 L2，`cbor` 为 L1） |
| **当前定级 → 目标定级** | **待新建** → **`S · 很强`**（开箱 10 分钟交付可上线的单二进制全栈系统，且原生支持 AI 协作与国内等保/密评/后量子演进） |
| **核心差异化** | ① **纵向切片（Vertical Slice）架构**，AI 与人类零上下文爆炸；② **原生 `@Embed` 零 GC 滚动迁移**；③ **双模视图（`.html` 模板 + `loom-ui` 类型安全后台）**；④ **三档渐进 `[features]` 预设**（`starter` / `pro` / `gov-pqc`）；⑤ **9 大生产级工程护栏内置** |

## 2. 硬核竞品三维对比表

| 维度 | `tram`（目标态） | Ruby on Rails 8 / Django 5 | Laravel 11 | Loco.rs (Rust) / Phoenix (Elixir) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 纵向切片 CRUD + RBAC/审计 + `@Embed` 滚动迁移 + 双模视图 + Outbox/幂等 + 可选 `gov-pqc`（国密/反量子/三员分立）+ AI `tram introspect --json` | 全家桶极成熟（ORM/迁移/模板/后台/队列），但缺原生等保/国密/PQC 与静态单文件嵌入 | 生态插件极丰富（Eloquent/Blade/Livewire/Horizon），偏重 PHP 运行时与外部服务 | Loco.rs 强单二进制但前端/迁移/等保较简；Phoenix LiveView 并发强但依赖 BEAM VM |
| **性能吞吐与延迟** | 单核静态 ELF64，`~5 ms` 冷启、高并发 HTTP/1.1+H2、零 JIT 抖动、编译期 `.rodata` 静态资源与 SQL | 解释型运行时冷启数百 ms–秒级，内存高；高并发需多进程 Worker | PHP-FPM/Octane 依赖常驻 Swoole/RoadRunner，调优成本较高 | Loco.rs 吞吐强但编译慢；Phoenix 软实时强但单包体与 VM 占用高于零 libc ELF |
| **体积与内存 RSS** | **`2–6 MB` 零 libc 静态单二进制**，空闲 RSS **`~5–12 MiB`**（`starter` 档零外部中间件直跑） | 容器镜像 `200–800 MB`，单进程常驻 `100–400 MB` | 容器镜像 `150–500 MB`，常驻 `80–250 MB` | Loco.rs `15–40 MB`；Phoenix Release `40–100 MB`（含 ERTS） |

## 3. 核心必保 vs 诚实克制边界

### 3.1 核心必保（零样子货）

1. **AI-Native 纵向切片架构**：统一目录 `app/modules/<name>/{schema,policy,service,handlers,jobs,*_test}.lin`，避免水平 MVC 跨 6 个目录来回跳转；内置 **`tram introspect --json`**（导出路由/Schema/策略/任务清单供 AI 零猜读写）、自动生成/更新 **`AGENTS.md`**、**`tram check --strict`**（一键校验权限漏挂、N+1、危险 DDL、配置缺失）。
2. **`@Embed("migrations/**/*.sql")` 零 GC 滚动迁移**（基于 L3 `migrate`）：编译期将 SQL 打入 `.rodata` `core.embed.Fs`；运行时强制 **Advisory Lock 分布式锁 + SHA-256 Checksum 防篡改 + Dirty 状态自锁**；**`tram db check-rolling`** 静态阻断 `DROP/RENAME/ALTER TYPE/无 DEFAULT 的 NOT NULL/PG 非 CONCURRENTLY 建索引` 等破坏双版本滚动发布的危险 DDL。
3. **双模视图体系**：
   - **模式 A（内容/SSR 门户）**：独立 `.html` 模板经 **`@Embed("views/**/*.html")`** 嵌入，复用 `grove.tmpl` 支持母版继承、局部块与自动 HTML 转义；默认采用 **Mobile-First 响应式布局与 PWA viewport**（H5/企微/钉钉零 Node.js 直用）；
   - **模式 B（类型安全后台/工作台）**：复用 **`loom-ui`**（Lin Cyan 暗/亮双主题、响应式移动端友好、防 XSS/安全 URL）+ `chart`/`xlsx`/`report` 一键 BI 导出；
   - **移动端 / UniApp / Taro / 小程序一等支持**：双轨鉴权（浏览器 `HttpOnly + SameSite=Lax/Strict` Cookie + CSRF；App/小程序 `Authorization: Bearer` + `/api/v1/auth/refresh` 旋转）、小程序 WS/SSE 一次性短时 Ticket 鉴权、`multipart/form-data`（`uni.uploadFile`/`Taro.uploadFile` + `magic-mime`）、游标分页（`cursor` + `limit`）、`X-Platform`/`X-Client-Version` 审计元数据与 `/api/v1/meta/client`；内置 **`tram sdk gen --lang ts [--adapter fetch|uni|taro]`** 输出 2 份零依赖 TS 文件（`types.ts` + `client.ts`）与可选 ~20 行薄适配器（完整 UniApp/Taro/Vue/React Starter 独立存放于官网模板仓，不打入默认 `tram new`）。
4. **三档渐进 `[features]` 预设**：
   - **`starter`**（默认）：单二进制 + 单库 CRUD + 审计日志，**四库无痛切换**（`lindb` / `postgres` / `mysql` / `sqlite`，复用 `db.ConnectionPool`）；
   - **`pro`**（按需勾选）：`redis`（缓存/分布式锁）、`s3`（对象存储）、`otel`（链路追踪）、`ck`（ClickHouse 分析）、`jobs`（异步任务）、`nacos`（服务发现/配置中心）；
   - **`gov-pqc`**（政务/金融/关键基础设施合规档）：**三级等保三员分立（系统管理员/安全保密管理员/安全审计员，权责互斥）** + 2FA (`auth-extra` TOTP) / Passkey (`webauthn` 走独立 `cbor`) + **国密 TLCP / SM2 / SM3 / SM4** (`tlcp`/`gm`) + **反量子混合密钥交换 `X25519MLKEM768` 与 `ML-KEM-768` / `ML-DSA`** (`pqc`/`tls`)。
5. **单体平滑演进微服务**：业务切片通过 `service-kit` 抽象 Trait 调用，前期同进程直调，流量增长后零改业务代码拆分为独立 `grpc`/`smart-socket` 微服务（挂 `nacos`/`etcd`）。
6. **9 大生产级工程护栏内置**：① 统一 `RequestContext`（UUIDv7 TraceId/TenantId/Actor/Deadline）；② 优雅停机（排水在飞请求与后台任务）；③ Transactional **Outbox** + API **幂等键**（防重复下单/扣款）；④ SQL **N+1 拦截**（请求级查询计数与阈值告警/阻断）；⑤ 行级**多租户**隔离；⑥ 启动 **Fail-Fast 配置校验**（`config`）；⑦ **RFC 9457 Problem Details** 标准错误响应；⑧ **`ObjectStorage` 多后端 + `magic-mime` 企业级文件治理**（`local` 默认 / `s3` 兼容 **RustFS**·MinIO·`lin-s3`·AWS·R2·OSS / `custom` 驱动；全栈主键与标识统一 **`uuid.NewV7()`** [`uuid >=0.1.4`]，强制 `<bucket>/<tenant>/<biz>/<yyyy>/<mm>/<dd>/<uuidv7>.<ext>` 分桶路由、桶级策略与 `Public`/`Tenant`/`Private` 三级可见性、短时签名下载 URL [SigV4 或常数时间 HMAC/EdDSA + `nosniff` + RFC 5987 `attachment`]、SHA-256 校验与 `AuditChain` 留痕）；⑨ 开发态 **Dev Toolbar**（SQL 耗时/N+1/Trace/路由调试条，生产强制关闭）。
7. **五端全栖部署与 5 条硬边界铁律（Sans-IO `Dispatch` / `DispatchJson` 同核驱动）**：① **Server**（主目标，静态单二进制 / `3–6 MB` `FROM scratch` Docker）；② **Desktop `.exe`/`.app`**（回环 + 一次性令牌 + `grove-webview`）；③ **Mobile Android/iOS/OHOS**（95% 走云端 `tram` + `tram sdk gen --adapter uni|taro`，5% 离线场景编为 `.so`/`.xcframework`）；④ **浏览器纯 WASM + SW + IndexedDB/OPFS**；⑤ **浏览器扩展**（MV3 SW 调 `DispatchJson`）。**硬边界**：`tram` 核心仓零壳代码（M1 专注 Server 主核）；A 完整 OS 域支持 4 库/`redis`/`s3`/`gov-pqc`；B WASM/扩展域仅限 `--ui html` 或静态 `--ui spa` + `BrowserStore` 单用户 Local-First，`tram check` 硬拒 PG/MySQL/SQLite(FFI)/Redis/直连 S3/`gov-pqc` 主密钥/后台 Outbox 与大文件分块上传（无假 TCP 池/假分布式锁/假服务端鉴权）。
8. **统一表结构与通用基础字段（`BaseColumns` / `RecordMeta`）**：可变业务表内置 8 列（UUIDv7 `id`、`tenant_id` 默认 `...0001`、UTC ms `created_at`/`updated_at`、非 NULL `created_by`/`updated_by` [系统任务 `...0000`]、`deleted_at` 默认 `0` 防 `UNIQUE` NULL 重复、乐观锁 `version` 冲突返 `409`）；可选 `@WithRemark`/`@WithStatus`/`@WithSort`/`@WithExt`；`@AppendOnly` 表（审计/Outbox/账本）仅保留 4 列；强制复数 `snake_case`、`<singular>_id`、`is_*`、`*_cents`/`DECIMAL(18,4)+currency`（禁浮点金额）、自动建 `idx_<table>_tenant_active` 与 `uk_<table>_tenant_<col>`。
9. **分层治理 `TRAM007` 与四通道自动脱敏日志**：禁杂物筐 `utils/`/`common/`，切片固定 `model/schema/policy/repo/service/handler/jobs/*_test.lin` 且严守 `handler → policy + service → repo → db`（跨模块只调 `.service`），`TRAM007` 拦分层越界、裸返回 Model 实体与裸 `print`/`println`；基于 `grove.log` 物理隔离 `access`/`app`/`sql`（零参数模板）/`audit`（`AuditChain`），内置 16 类敏感键 `[REDACTED]`、`MaskPhone`/`MaskEmail`/`MaskIdCard`、防 CRLF 日志注入与 `16 KiB` 上限（支持 `tram.toml` 模块级热重载）。

### 3.2 诚实克制与合规红线

- **诚实测评红线（`gov-pqc` 档）**：提供符合等保 2.0 三级 / 密评 / 抗量子演进的技术组件与安全默认配置，**绝不宣称替代第三方权威测评机构颁发的等保/商密产品认证证书**；
- **不做前端 JS 打包器替代品**：不自造 Webpack/Vite；需要重型富交互前端时通过 `vite-plugin-lin` 或 `loom-ui` 共存；
- **默认克制**：`starter` 档严禁强制拉起 Redis/Kafka/Nacos，确保单二进制 10 秒起步；`gov-pqc` 仅在显式开启时引入国密/PQC 组件与强制三员分立策略。

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

- **L4（本框架与 CLI）**：`tram`（`tram`）
- **L3（按档位组合复用，严禁 L1/L2 反向依赖）**：
  - 核心：`migrate`（`@Embed` 滚动迁移）、`config`（Fail-Fast 多源热重载）、`auth-extra`（TOTP 2FA）、`jwt`、`prometheus`
  - `pro` 可选：`redis`、`s3`、`otel`、`nacos`/`etcd`、`clickhouse`、`job-queue`、`webhook`、`magic-mime`（L1）
  - `gov-pqc` 可选：`oauth2`、`webauthn`（依赖 L1 `cbor`，解耦阻塞依赖）、`keyring`
- **L2（核心引擎与治理契约）**：`grove`（`web`/`tmpl`/`http`/`log`）、`service-kit`（5 大治理 Trait + 客户端 LB）、`db`（生产 `ConnectionPool`）、`orm` / `sql-builder`、`loom-ui`、`tls` / `tlcp`、`grpc` / `smart-socket`
- **L1（零依赖基础算法）**：`bytes`、`cbor`、`uuid`、`decimal`、`erasure`、`gm`、`pqc`、`argon2`、`blake3`、`regex`、`url`、`router`、`resilience`、`cache`、`toml`、`yaml`、`zip`、`csv`
- **核心 DIP Trait 契约**：`MigrationExecutor`（定义在 `migrate` L3，适配 `db`/`lindb`/`postgres`/`mysql`/`sqlite`）、`ObjectStorage`（`PutObject`/`GetObject`/`DeleteObject`/`HeadObject`/`PresignGet`/`PresignPut`，适配 `local` / `s3` [RustFS·MinIO·`lin-s3`·AWS·R2·OSS] / `custom`）、`JobQueue`（内存/DB/Redis）、`AuditSink`（防篡改哈希链落盘）。

## 5. 跨主轴互相验证闭环

- **反哺主轴 1（微服务云原生）**：直接验证 `db.ConnectionPool`、`migrate`、`service-kit`、`nacos`、`otel`、`lin-s3` 与 `cbor`/`webauthn` 在真实业务切片中的端到端组合体验；
- **联动主轴 6（办公与报表）**：后台切片直接消费 `chart` + `svg` + `icons` + `report` + `xlsx` v0.2 实现企业报表与百万行导出，反推 `loom-ui` 表单/表格/权限组件迭代；
- **联动主轴 2（虚拟化与部署）**：输出 `<6 MB` 零 libc 单二进制在 `lin-ctr`/`lin-vmm` MicroVM 中实测冷启与多租户隔离；
- **联动长尾孵化池**：真实驱动 `cbor`、`magic-mime`、`validator`、`job-queue`、`webhook`、`policy-auth`（三员分立/ABAC）由「按需孵化」毕业为 `A` 档。

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–2（卫生与安全）**：`fmt --check .`、UTF-8 无 BOM + LF、零本机绝对路径、零硬编码密钥、RFC 9457 错误不泄堆栈、`magic-mime` 阻断伪造扩展名、Dev Toolbar 生产默认关闭、三员分立互斥测试；
- **Gate 3–4（差分与跨目标）**：`test --no-cache` ×4（`none`/`size`/`speed`/`--race`）全绿；`native` + `x86_64-linux` `--no-libc` 零告警；`migrate` 纯核过 `wasm32-wasi`/`js-none`；
- **Gate 5（`@Bench`）**：`BenchStarterCrudJson`、`BenchHtmlTemplateRender`、`BenchLoomUiAdminPage`、`BenchOutboxAndIdempotency`、`BenchGovPqcTlsHandshake`；
- **Gate 6（零停机迁移演练）**：`tram db check-rolling` 阻断 5 类危险 DDL；模拟旧版/新版双进程在线滚动迁移 + `ChecksumMismatch` 拦截 + `DirtyDatabase` 自锁与 `ForceClean`；
- **Gate 7（真实外部互操作）**：`curl`/`wrk` 压测 + 真 `lindb`/`postgres`/`mysql`/`sqlite` 四库切换跑通同一业务切片；`gov-pqc` 档用 `openssl` 验证 TLCP / `X25519MLKEM768` + 浏览器 Passkey（`webauthn`+`cbor`）注册/登录闭环。

**开发者 10 分钟接入大纲**：
1. `tram new my-app --preset starter --db lindb` → 生成 `app/modules/users/` 与 `AGENTS.md`；
2. `tram g slice orders --fields id:u64,amount:decimal,status:str` → 自动生成 `schema`/`policy`/`service`/`handlers`/`jobs`/`orders_test.lin` 与 `migrations/0002_orders.up.sql`；
3. `tram db check-rolling && tram introspect --json` → 校验滚动安全并输出机器可读契约；
4. `tram run`（内置 Dev Toolbar）→ 切换 `--features gov-pqc` 一键启用三员分立 + 2FA/Passkey + 国密 TLCP + 抗量子混合协商。

[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 1：微服务与云原生](../01-microservices-cloud.md) | 关联卡：[短板清零与 L1 升级](c-tier-clearance-and-l1-b-upgrade.md)

# 设计卡：核心中间件 `B → A/S` 批量升维包（`kafka` / `mongo` / `k8s` / `s3` / `llm` / `agent` / `git` / `db`+`orm`）

> **状态（`2026-12-29`）：`✅ 9/9 全部本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S（真实容器 Gate 7）`**
> - **已验证交付（全部 `none/size/speed/race` 四档全绿）：**
>   - `db`（`20/20 ×4`，线程安全 `ConnectionPool`，获取释放 `242.9 ns` / `0 allocs`）、`orm`（`17/17 ×4`）；
>   - `kafka`（`38 passed, 1 skipped ×4`）、`mongo`（`12/12 ×4`）、`k8s`（`17/17 ×4`，已接入真实 RFC 8446 TLS 1.3 mTLS）；
>   - `s3`（`25/25 ×4`）、`llm`（`15/15 ×4`，彻底移除 `curl`/`std.process`，纯 Lin TLS 1.3 + Anthropic/Gemini）、`agent`（`22/22 ×4`，流式预算中断 + 条件/并行/HITL DAG）、`git`（`11/11 ×4`）。
> - **同步就绪：** `migrate`（`7/7 ×4`）、`clickhouse`（`10/10 ×4`）、`nacos`（`15/15 ×4`）、`job-queue`（`4/4 ×4`）、`webhook`（`4/4 ×4`）、`policy-auth`（`6/6 ×4`）。
> - **阶段二冲刺 S：** 在真实 Kafka/Mongo/K8s/Git/MinIO/`lin-s3` 容器集群完成 Gate 7 实网压测与故障注入。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：集中补齐社区高频后端、AI 与研发基础设施库中「核心架构已扎实、但缺关键生产特性」的 **9 个高杠杆组件**（TLS、SASL、Multipart、去 `curl` 换原生 TLS、连接池、流式 Watch、网络传输），快速把它们从局部可用全面推进到生产可用/很强。
- **LV 层级**：L2（`db`、`orm`）+ L3（`kafka`、`mongo`、`k8s`、`s3`、`llm`、`agent`、`git`）。
- **定级跃迁**：
  - `kafka` (`6,879L`): **`B → S`**
  - `s3` (`3,177L`): **`A → S`**（补齐 Multipart + HTTPS Keep-Alive）
  - `mongo` (`2,564L`), `k8s` (`1,164L`), `llm` (`3,244L`), `agent` (`2,201L`), `git` (`3,047L`), `db` (`1,291L`), `orm` (`2,188L`): **`B → A`**

---

## 2. 硬核竞品三维对比表

| 仓库 | 现状关键缺口 | 升维后核心目标 | 业界对标基准 |
|---|---|---|---|
| **`kafka`** | 无 SASL、仅单 Broker、缺 Consumer Group 重平衡、无压缩 | **SASL(PLAIN/SCRAM-SHA-256/512) + 多 Broker 元数据路由 + Consumer Group(`JoinGroup`/`SyncGroup`/`Heartbeat`) + Gzip/LZ4/Zstd 压缩** | `franz-go` (Go) / `rdkafka` (C) |
| **`mongo`** | **无 TLS（无法直连 Atlas/生产 TLS 集群）**、无副本集自动发现 | 接入 `lin-community/tls` TLS 1.3 + `mongodb://` 多 Seed 副本集主节点发现与写重试 | `mongo-go-driver` / `mongodb-rust` |
| **`k8s`** | 无 mTLS、缓冲式非流式 Watch、无 Informer 缓存 | 接入 `tls` mTLS 客户端证书 + 长连流式 NDJSON Watch 回调 + 轻量 `Informer` 本地缓存 + 核心常用资源结构（Pod/Deployment/Service/ConfigMap/Secret） | `client-go` (Go) / `kube-rs` (Rust) |
| **`s3`** | 缺大文件 Multipart Upload、HTTPS 每次建新连接 | **完整 Multipart Upload（Initiate/UploadPart/Complete/Abort）** + `https://` TLS Keep-Alive 连接池复用（直连 `lin-s3`/AWS/R2/OSS） | `aws-sdk-go-v2` / `minio-go` |
| **`llm`** | **HTTPS 靠调系统 `curl` 子进程**、仅 OpenAI 格式 | **彻底移除 `curl` 依赖，替换为纯 Lin `tls`+HTTP/1.1 Keep-Alive + 原生 SSE 流式客户端**，并新增原生 **Anthropic Messages API & Gemini API** 适配 | `async-openai` / `litellm` |
| **`agent`** | 无 Token 级流式回调、工作流仅走首条出边、依赖 `curl` 版 `llm` | 吃进纯 Lin `llm v0.2` + **实时 Token/ToolCall 流式回调** + `WorkflowGraph` 条件路由/并行分支/人工审批持久化暂停恢复 | `LangGraph` / `Rig (Rust)` |
| **`git`** | 无网络传输、无工作区 Checkout/Merge | 补齐 **Git Smart HTTP(S) (`git-upload-pack`/`git-receive-pack`) 与 SSH 传输适配**（实现真 `Clone`/`Fetch`/`Push`）+ 工作区 Checkout 与基础三方合并（复用 `diff`） | `go-git` (Go) / `gitoxide` (Rust) |
| **`db` + `orm`** | `db` 无连接池/探活；`orm` 无关联预加载与迁移执行器 | `db` 内置通用线程安全 `DbPool`（最大连接/空闲回收/健康探活/超时取消）；`orm` 补齐 `HasMany`/`BelongsTo` 批量预加载（防 N+1）与版本化迁移执行器 | `database/sql` + `gorm`/`sqlx` |

---

## 3. 核心必保 vs 诚实克制边界

| 分类 | 具体清单 |
|---|---|
| **核心必保（打通真实生产卡点）** | ① **安全传输零明文**：`mongo`/`kafka`/`k8s`/`llm`/`git` 全部支持纯 Lin `tls`（其中 `k8s` 补齐 mTLS 能力）；② **去掉外部命令行拐杖**：`llm` 彻底淘汰 `std.process.Command("curl")`，实现真零外部依赖单二进制与极简容器部署；③ **生产级可靠语义**：`kafka` 真 Consumer Group 与压缩、`s3` 真大文件分片上传、`db` 统一连接池、`orm` 防 N+1 预加载、`k8s` 真流式 Watch 与断线 `resourceVersion` 续传。 |
| **诚实克制** | ① `kafka` 首期不做 EOS（Exactly-Once 事务协调器）与 Kerberos GSSAPI；② `k8s` 不生成全部 100+ CRD 结构体（聚焦高频核心资源 + 通用 `DynamicClient`）；③ `git` 不实现 submodule、LFS、rebase `-i` 与 GPG 验签；④ `orm` 坚持显式查询优先，不做魔法级隐式懒加载（防止生产意外 N+1）。 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L3 升级批次: kafka · mongo · k8s · s3 · llm · agent · git
 ├── L2 升级基座: tls (补齐客户端 mTLS 选项) · db (内置 DbPool) · orm (预加载+迁移) · ssh (供 git)
 ├── L2 共享引擎: smart-socket · grove.http · vec-index · kv
 └── L1 纯核底座: gzip · lz4 · zstd-pure · bytes · diff · xml · yaml · expr · json-schema · resilience
```

### 核心 DIP Trait 契约
- `db.DbPool` 成为 `postgres`、`mysql`、`lindb`、`sqlite` 共享的统一连接池实现，消除各驱动重复造池；
- `llm.HttpTransport` 抽象原生纯 Lin HTTPS 池与离线 Mock，供 `agent`、`mcp` 与上层业务零改动切换 OpenAI / Anthropic / Gemini / 本地 `llama` 服务。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：`s3 v0.2`（Multipart + Keep-Alive）直接作为 **`lin-s3`** 的官方客户端压测工具；`db.DbPool` + `orm v0.2` 驱动 `lindb v0.2` 与企业后台；`kafka`/`mongo`/`k8s` 打通微服务全栈。
- **↔ 主轴 4（[音视频与 RTC](../04-av-live-rtc.md)）**：`iot-media-hub v0.2` 通过 `s3 v0.2` Multipart Upload 流式上传长时段监控录像。
- **↔ [长尾孵化池](../07-longtail-incubator.md)**：纯 Lin 去 `curl` 的 `llm v0.2` + 流式分支 `agent v0.2` + `mcp` 直接支撑 AI Agent 编排方向。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：全部 9 仓保持 0 `unsafe`/0 FFI（`llm` 额外门禁：`! grep -rn "curl" src/`）；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；跨目标 `0w`。
- **Gate 5**：`BenchS3Multipart100MB`（Keep-Alive 复用连接数 = 1）、`BenchKafkaLz4ProduceConsume`、`BenchLlmSseStreamParse`、`BenchDbPoolConcurrent16`。
- **Gate 7（真容器/真服务实网互操作，零 Mock）**：
  - `kafka` ↔ 真实 Redpanda/Kafka 容器（SASL_SCRAM + LZ4 + 2 个消费者同 Group 触发真 Rebalance）；
  - `mongo` ↔ 真实启用 TLS 的 MongoDB 容器完成 SCRAM + CRUD + 事务；
  - `s3` ↔ `lin-s3` / MinIO 容器完成 50 MiB 分片上传 + 校验 ETag 与 SHA-256；
  - `llm` ↔ 真实本地 HTTPS TLS 服务器验证原生 SSE 流式输出（无 `curl` 进程派生）；
  - `git` ↔ 真实本地 Git Smart HTTP 服务器完成 `Clone` → 修改提交 → `Push` 全闭环。

```lin
// 开发者接入示例大纲：零 curl 原生 HTTPS 流式 LLM + 条件分支 Agent
var client = try llm.Client.New(llm.Config.Anthropic(apiKey).WithNativeTlsPool(8))
var ag = agent.AgentLoop.New(client, toolRegistry, policyGuard)
	.OnToken((tok: String) => io.Print(tok))
let res = try ag.RunGraph(approvalWorkflow, "核查今日订单异常并生成巡检工单")
```

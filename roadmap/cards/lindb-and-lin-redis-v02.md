[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`lindb` & `lin-redis` v0.2（两大单机数据旗舰从 `A` 冲击 `S`）

> **状态（`2026-12-29`）：`✅ 本地已达 A（双旗舰 v0.2.0，待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **`lindb` v0.2.0（已完成无环 DAG 模块化）：** 剥离二进制 `4.13 MiB`，空闲 RSS `5.39–5.44 MiB` / 恢复后 `6.83–7.16 MiB`；`10/10 ×4`，跨 `native`/`cmd/lindb`/`x86_64-linux` `0w`；支持 PG Wire v3.0 原生 TLS 1.3 + 可选 mTLS（`--tls-require` 拒明文 `28000`）+ SCRAM-SHA-256、多列复合索引、`ALTER TABLE` WAL 恢复、外键 `RESTRICT/CASCADE/SET NULL`、`IN/NOT IN` 与标量子查询、Prometheus/OTel API，并通过 Node v24 真实 `SIGKILL` 崩溃恢复。**诚实差距：** 相关子查询与 CTE/窗口函数不在 v0.2 范围；尚未暴露独立 HTTP `/metrics` 端口。
> - **`lin-redis` v0.2.0（已完成无环 DAG 模块化）：** 剥离二进制 `3.33 MiB`，空闲 RSS `3.44–3.75 MiB` / 压测后 `14.19–15.70 MiB`；`8/8 ×4`，跨 `native`/`cmd/lin-redis`/`x86_64-linux` `0w`；支持 Streams（`XADD *` 已修复为 Unix epoch ms 单调不回退）、`WaiterHub` 阻塞唤醒、原生 TLS 1.3 + mTLS、`PSYNC` 主从复制（1 MiB backlog + LZ4 RDB）；Node v24 `-c 50 -P 16` 实测 **SET `457,934 ops/s`（P99 `3.83 ms`）/ GET `574,739 ops/s`（P99 `3.04 ms`）**，通过 `SIGKILL` RDB+AOF+Stream 恢复。**诚实差距：** `PSYNC` 复制通道当前为明文 TCP + `masterAuth`（节点间 TLS 规划 v0.3）；Redis Cluster 与嵌入式 Lua 不在 v0.2 范围。

## 1. 定位、LV 层级与演进定级

- **覆盖仓库**：
  - `lindb`（`L4`，`8,239L`）：`A → S`
  - `lin-redis`（`L4`，`4,919L`）：`A → S`
- **一句话定位**：两仓目前已是整个生态最扎实的实测王牌（`lindb` 39k 读/10.3k 持久写 TPS、`1.9 MB` 静态 ELF64；`lin-redis` 585k GET/s、`1.4 MB` 静态 ELF64）。v0.2 精准补齐生产上云的最后 15% 高阶能力——**传输加密（TLS）、高阶 SQL / 并发写锁、主从复制与 Streams/阻塞队列**，直冲 `S · 很强`。

---

## 2. 硬核竞品三维对比表

| 系统 | 对比维度 | 业界标杆 (SQLite/PostgreSQL | Redis 7/Valkey) | v0.1 实测现状 (`A`) | v0.2 目标 (`S`) |
| :--- | :--- | :--- | :--- | :--- |
| **`lindb`** | 功能覆盖 | PG 完整 SQL + TLS + 在线 DDL + 并发写 | B+Tree + WAL + MVCC + SCRAM + JOIN/子查询/索引 | 补齐 **PG `SSLRequest` 真 TLS 1.3**、**`ALTER TABLE`（ADD/DROP/RENAME COLUMN）**、**外键约束**、**CTE (`WITH`) / 窗口函数 (`ROW_NUMBER`/`SUM OVER`)**、**`COPY` 批量导入导出**、**复合索引**、**表级/行级细粒度写锁** |
| **`lindb`** | 性能与体积 | PG 内存 `>60 MiB`；SQLite 无网络服务 | 读 `39k TPS` / 写 `10.3k TPS`；`1.9 MB` 静态 | 读 **`>=55k TPS`**、并发写 **`>=20k TPS`**（组提交 Group Commit）；静态 ELF64 **`<2.6 MB`** / Idle **`<8 MiB`** |
| **`lin-redis`** | 功能覆盖 | Redis 7：5 类型 + Streams + Lua + 主从 + TLS + ACL | 5 类型 + RESP3 + TTL/LRU + WATCH/MULTI + PUB/SUB + AOF/RDB | 补齐 **真 TLS 1.3 监听**、**主从异步复制（`REPLICAOF` + `PSYNC` 全量 RDB + 增量 backlog）**、**Streams（`XADD`/`XREAD`/`XGROUP`/`XACK`）**、**阻塞队列（`BLPOP`/`BRPOP`/`BZPOPMIN`）**、**Bitmap/HyperLogLog**、**细粒度多用户 ACL** |
| **`lin-redis`** | 性能与体积 | Redis 7 `~18 MB` / Idle `~12 MiB` / 单核 `~120–180k ops/s` (P=16 ~600k) | GET `585.8k/s`、SET `530.8k/s`；`1.4 MB` / Idle `2.8 MiB` | 保持 GET **`>=580k/s`**、SET **`>=530k/s`**；主从复制延迟 `<2 ms`；静态 ELF64 **`<2.0 MB`** / Idle **`<5 MiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保
- **`lindb` v0.2**：
  1. **PG Wire `SSLRequest` (`80877103`) 真 TLS 1.3 握手**：无缝兼容 `psql "sslmode=require"` 与 `postgres` 驱动 TLS 模式；
  2. **在线 Schema 演进与约束**：`ALTER TABLE ADD/DROP/RENAME COLUMN`、`FOREIGN KEY ... REFERENCES ... ON DELETE CASCADE/RESTRICT`、多列复合索引与索引覆盖扫描；
  3. **分析与批处理 SQL**：非递归/递归 `WITH` CTE、核心窗口函数（`ROW_NUMBER`/`RANK`/`DENSE_RANK`/`SUM`/`AVG` `OVER (PARTITION BY ... ORDER BY ...)`）、`COPY FROM/TO STDIN/STDOUT`；
  4. **WAL Group Commit + 表级锁**：将单全局锁拆为目录锁 + 表级读写锁，多连接写事务共享一次 `fsync` 组提交。
- **`lin-redis` v0.2**：
  1. **原生 TLS 1.3 端口 + 多用户 ACL**（`ACL SETUSER` 按命令类别与键前缀授权，常量时间校验）；
  2. **主从复制闭环（`REPLICAOF` / `PSYNC`）**：全量 RDB 同步 + 环形复制积压缓冲区（`repl_backlog`）断线部分重同步 + 只读从库校验；
  3. **消息与阻塞原语**：完整 Streams（`XADD`/`XRANGE`/`XREAD`/`XGROUP CREATE`/`XREADGROUP`/`XACK`）+ 协程挂起式 `BLPOP`/`BRPOP`（带超时唤醒，零轮询空转）+ `SETBIT`/`GETBIT`/`BITCOUNT`/`PFADD`/`PFCOUNT`。

### 诚实克制边界
- `lindb` **不做** 分布式 Sharding、存储过程 PL/pgSQL、全文分词引擎与 PostGIS（专注最强单机嵌入式/轻量 PG 服务）。
- `lin-redis` **不做** Redis Cluster 16384 槽分片迁移与完整 Lua 5.1 虚拟机嵌入（复杂服务端脚本可用 `lin-edge`/应用层或受限表达式替代）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lindb v0.2 / lin-redis v0.2
 ├─ L2: storage-kit (FilePageIo / WalFile / PageCache / CRC32C) / tls / smart-socket
 ├─ L3: prometheus (指标导出)
 └─ L1: lz4 (RDB 压缩) / bytes / encoding
```

---

## 5. 跨主轴互相验证闭环

- **主轴 1**：`lindb` 承载 `lin-bastion` 资产/工单/审计持久化与微服务业务库；`lin-redis` 承载 `lin-edge` 分布式限流与 `job-queue` 任务队列（利用 `BLPOP`/Streams）。
- **主轴 2**：在 `lin-vmm` MicroVM 中作为 `virtio-blk` + `virtio-net` 最高压实测负载。
- **主轴 4/6**：`lin-redis` 承接 `iot-media-hub` 弹幕削峰与在线人数统计；`lindb` 为 `report`/`chart`/`xlsx` 提供标准 PG SQL 报表数据源。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **`lindb` Gate 7**：真实 `psql "sslmode=require"` 与 `lin-community/postgres` 跑通 TLS + SCRAM-SHA-256 + `ALTER TABLE` + 外键拒收 + 窗口函数 + `COPY` 10 万行导入 + 并发 16 写者 `kill -9` 崩溃恢复零丢失。
2. **`lin-redis` Gate 7**：真实 `redis-cli --tls` 与 `node` 客户端跑通主从 `REPLICAOF`（主库写 10 万键、断连重连部分重同步后主从校验和 100% 一致）、Streams 消费者组、`BLPOP` 阻塞唤醒、以及 `--opt speed --strip` 吞吐零回退。

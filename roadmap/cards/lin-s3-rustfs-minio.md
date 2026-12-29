[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`lin-s3` — 对标 RustFS / MinIO 的纯 Lin 分布式对象存储（含 Web 管理后台 Console）

> **状态（`2026-12-29`）：`✅ v0.3.0 PASS（0090f50 独立审计通过，待 0.22.0 GA 发布）` · `🚧 Stage 3A 冲刺 S`**
> - **v0.3.0 已验证交付（`0090f50`，无环 DAG）：** 接入 `smart-http ^0.1.0` S3 入口（`maxKeepAliveRequests = 0`、RFC 9112 走私防护、`StreamBodyHandlerFn` 有界流式上传 + `413` 封顶、`RequestCtxPool` SigV4 头部清零）、已验证 SM2 `tlcp ^0.1.4` 双证书监听（`VerifyDualCertChainAt` KeyUsage 校验）与零 CDN CSP-nonce `svg`/`icons`/`chart` 控制台。
> - **v0.3.0 实测指标：** `4/4` 跨目标 `check --deny-warnings` `0w`（`native+tests`/`x86_64-linux`/`cmd/lin-s3`/`cmd/lin-s3` `x86_64-linux`）；`12/12 ×4`；`3` 基准 `2.43s`（`BenchSigV4SignAndVerify` `12.5 us`、`BenchConsoleInlineSvgChartsAndIcons` `77.7 us`、`BenchSmartHttpS3IngressConnEngineZeroize` `7.6 us`）。
> - **Stage 3A 诚实差距：** 待补 `aws-cli`/MinIO `mc` 100 MB 流式实测与真物理坏盘自愈 Gate 7 对拍。

## 1. 定位、LV 层级与演进定级

- **包名**：`lin-community/lin-s3`（新建独立单二进制旗舰仓，100% 纯安全 Lin，零 FFI）
- **LV 层级**：`L4`（云原生分布式对象存储标杆旗舰）
- **当前定级 → 目标定级**：`空白 → S · 很强`
- **一句话定位**：对标 **RustFS / MinIO** 的纯 Lin S3 兼容分布式对象存储服务器，内置 **`erasure` 纠删码 + Highway/BLAKE3 Bit-rot 在线静默腐坏自愈 + 完整 IAM/Policy/AccessKey + Webhook 事件通知 + `loom-ui` Lin Cyan 双主题 Web 管理后台 Console**，单二进制 `<3 MB`，开箱与官方 `aws-cli` / MinIO `mc` / `boto3` / `lin-community/s3` 100% 真流式互通。

---

## 2. 硬核竞品三维对比表

| 对比维度 | MinIO (Go) | RustFS (Rust) | Garage / SeaweedFS | `lin-s3` (纯 Lin 目标) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 全量 S3 + Console + 纠删码 + IAM + 联邦 + 生命周期 | 高性能 S3 + 纠删码 + Console + IAM + Bit-rot | 轻量分布式 S3（Console 较薄） | **核心 90% 对标 RustFS/MinIO**：S3 核心 CRUD + **Multipart 分片流式上传** + Range + Presigned URL + **RS 纠删码 (`K+M`) + Bit-rot 自愈** + IAM/AccessKey/BucketPolicy + Webhook + **`loom-ui` Web Console** |
| **性能吞吐 / 延迟** | 单机 NVMe GET `2–4 GB/s`；小对象 `p99 ~3 ms` | 单机 NVMe GET `3–5 GB/s`（零 GC 抖动） | 单机 `0.8–1.5 GB/s` | 单机流式零缓冲吞吐 **`>=1.5 GB/s`**（`erasure` SIMD 编码 `>=2 GB/s`）；`4 KB` 小对象 `>=35k GET/s`、`p99 <2 ms` |
| **体积与内存 RSS** | 二进制 `~95–110 MB`；Idle RSS `~120–200 MiB` | 二进制 `~35–50 MB`；Idle RSS `~40–80 MiB` | `~45 MB` / `~60 MiB` | 静态 ELF64 **`2.2–3.5 MB`**；Idle RSS **`<16 MiB`**；流式上传 `1 GB` 对象峰值内存 **`<32 MiB`**（恒定有界） |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少，否则视为样子货）
1. **完整 S3 Wire 协议与 SigV4 严格验签**：
   - `AWS4-HMAC-SHA256` 头部签名 + **Query Presigned URL 预签名** + **`STREAMING-AWS4-HMAC-SHA256-PAYLOAD` 流式分块签名**（`aws-cli` 大文件默认走此路径，必须原生通过！）；
   - Bucket API：`CreateBucket` / `DeleteBucket` / `HeadBucket` / `ListBuckets` / `ListObjectsV2`（支持 `prefix`/`delimiter`/`continuation-token`/`max-keys`）；
   - Object API：`PutObject` / `GetObject`（支持 `Range` 断点续传与 `If-Match`/`If-None-Match` `ETag` 条件请求）/ `HeadObject` / `DeleteObject` / `DeleteObjects` 批量删除 / `CopyObject`；
   - **大文件 Multipart Upload**：`CreateMultipartUpload` / `UploadPart` / `ListParts` / `CompleteMultipartUpload`（组合 ETag `-N` 规范）/ `AbortMultipartUpload` + 未完成分片自动 GC；
   - 原生 `tls` (HTTPS) 与国密 `tlcp` 终结，拒绝路径穿越与非规范 Bucket 名。
2. **纠删码引擎与 Bit-rot 静默腐坏自愈**：
   - 深度复用 `erasure`（`S` 档 SIMD RS 编解码）按 `dataShards + parityShards`（默认 `4+2` 或 `8+4`，单盘退化为校验块模式）条带化切片落盘至多目录/多磁盘集合；
   - 每分片写入 **BLAKE3 / CRC32C 块校验和**（复用 `blake3` + `storage-kit`）；读取时实时校验，若发现任意 `<=M` 块缺失或 1 字节静默位翻转（Bit-rot），**自动无感纠删码重建并后台写回自愈**；
   - 元数据原子落盘（临时文件 `fsync` + 原子 `rename`，防 `kill -9` 半写损坏）；多节点集群模式通过 `raft` 同步 Bucket/IAM 元数据。
3. **IAM / Policy / AccessKey 零信任体系**：
   - Root 账号（Argon2id + `auth-extra` TOTP 可选）+ 多组 `AccessKey / SecretKey`（`keyring` 加密落盘，比对全程 `ConstantTimeEq`）；
   - Bucket Policy JSON 评估（`Allow`/`Deny`、Action 通配 `s3:GetObject`/`s3:PutObject`/`s3:*`、Resource 前缀匹配、显式 Deny 优先，Fail-Closed）；
   - **Webhook 事件通知**：`s3:ObjectCreated:*` / `s3:ObjectRemoved:*` 异步 HMAC 签名投递（带防 SSRF 校验与指数退避重试）。
4. **`loom-ui` Web 管理后台 Console（独立端口，如 `:9001`，对标 MinIO Console）**：
   - **Lin Cyan 亮/暗双主题**：登录页（`HttpOnly; SameSite=Strict` Cookie + CSRF 防护 + CSP/XFO/nosniff）；
   - **集群总览大盘**：磁盘健康状态、纠删码条带状态（在线/降级/自愈次数）、容量与 QPS 曲线（接入主轴 6 `chart` + `icons`）；
   - **可视化桶与对象浏览器**：建桶/删桶、分层目录浏览、Web 直传/下载/生成带过期时间的预签名分享链接、对象元数据与 `ETag`/校验和查看；
   - **IAM 与密钥管理 + Webhook 配置 + 审计与 Prometheus 指标面板**。

### 诚实克制边界（显式克制，绝不拖垮主线）
- **不做** Glacier 冷存储归档、S3 Select SQL 引擎、KMS 外部 HSM 联邦与跨洲主动-主动多活复制（留待 v0.3+ 扩展）。
- **对象版本控制与生命周期 TTL**：v0.1 实现基础过期自动清理（Lifecycle Expiration）与可选版本保留，不做复杂 Legal Hold/Compliance WORM 锁。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-s3 (单二进制: S3 API :9000 + Web Console :9001)
 ├─ L3: chart (监控图表) / prometheus + otel / auth-extra / keyring / config / s3 (自测客户端)
 ├─ L2: loom-ui (Web Console) / icons / storage-kit (原子落盘/CRC32C/PageIo) / raft (多节点元数据共识) / smart-socket + tls + tlcp
 └─ L1: erasure (SIMD RS 纠删码) / blake3 / argon2 / xml (S3 XML 编解码) / url / bytes / encoding
```

### 核心存储引擎 DIP Trait 契约

```lin
pub trait ShardDisk {
    pub fun DiskId(self) -> String
    pub fun WriteShardAtomic(self, key: String, shardIdx: I64, data: Slice[U8], blake3Hash: Array[U8, 32]) -> Unit ! S3Err
    pub fun ReadShardVerified(self, key: String, shardIdx: I64) -> List[U8] ! S3Err // 校验失败返回 .BitRot
    pub fun DeleteShard(self, key: String, shardIdx: I64) -> Unit ! S3Err
    pub fun StatFreeBytes(self) -> U64 ! S3Err
}

pub trait MetadataStore {
    pub fun PutObjectMeta(self, bucket: String, key: String, meta: ObjectMeta) -> Unit ! S3Err
    pub fun GetObjectMeta(self, bucket: String, key: String) -> ?ObjectMeta ! S3Err
    pub fun ListObjectsV2(self, bucket: String, prefix: String, delim: String, cursor: String, maxKeys: I64) -> ListPage ! S3Err
    pub fun DeleteObjectMeta(self, bucket: String, key: String) -> Bool ! S3Err
}
```

---

## 5. 跨主轴互相验证闭环

- **主轴 1 内部**：`lin-edge v0.2` 把 `lin-s3` 作为静态资源源站 + CDN 回源目标；`lindb`/`lin-redis` 定时快照备份直传 `lin-s3`。
- **主轴 4（音视频/直播）**：`iot-media-hub` 与 `gb28181` 的 HLS `.ts`/fMP4 切片、安防告警抓拍与录像回放直接归档至 `lin-s3`。
- **主轴 5（游戏）**：游戏大资产包与 `--hot-update` 补丁包托管在 `lin-s3` 并经 `lin-edge` 加速下发。
- **主轴 6（Office/报表）**：`xlsx`/`pdf-gen`/`report` 导出的企业报表直存 `lin-s3` 并向前端签发短时效 Presigned URL；`lin-s3` Web Console 直接使用主轴 6 的 `chart`/`icons` 展示磁盘与吞吐大盘。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

### Gate 1–7 验收红线
1. **Gate 1–4**：100% 纯安全 Lin，零 `unsafe`/FFI；`native`/`x86_64-linux` 0w；`none`/`size`/`speed`/`--race` 全绿（覆盖并发 Multipart 写 + 删 + List + 1 字节位翻转 Bit-rot 自愈）。
2. **Gate 5 (`@Bench`)**：`BenchSigV4Verify` `<3 us/op`、`BenchErasure4Plus2Write1MB` `>=1.2 GB/s`、`BenchBitRotHeal1MB` `>=1.0 GB/s`、`BenchListObjectsV2_1k` `<200 us/op`。
3. **Gate 7（真外部工具大考 — 一票否决）**：
   - 运行 `--opt speed --strip` 真二进制（`<3.5 MB`），用官方 **`aws s3` (`aws-cli`)** 与 **MinIO `mc`**（或 `node` `@aws-sdk/client-s3`）执行：
     - `mb` 建桶 → 流式上传 `100 MB` 大文件（触发 Multipart Upload，验证服务端 Peak RSS `<40 MiB`！）→ `cp` 下载并比对 SHA-256 100% 一致；
     - **物理破坏测试**：手动往任意 2 个数据分片文件注入 1 字节翻转（模拟 Bit-rot）并删除 1 个盘分片（在 `4+2` 容错内）→ `aws s3 cp` 读取仍 100% 字节一致且磁盘分片自动自愈！
     - `curl` 验 `:9001` Web Console 未登录 `401`、登录后对象浏览/生成预签名链接/CSRF `403`/安全头全部通过。

### 开发者接入示例大纲
```bash
./lin-s3 --api-listen 0.0.0.0:9000 --console-listen 127.0.0.1:9001 \
  --disks ./d1,./d2,./d3,./d4,./d5,./d6 --parity 2 \
  --tls-cert server.pem --tls-key server.key \
  --root-user admin --root-pass 'StrongS3#2026!'
```
客户端用 `aws --endpoint-url https://127.0.0.1:9000 s3 cp video.mp4 s3://media/` 或 `lin-community/s3` SDK 无缝直连。

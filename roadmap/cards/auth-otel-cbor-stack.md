[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`otel` + `auth-extra` + `oauth2` + `webauthn` + 独立 `cbor`（安全身份与可观测总线）

> **状态（`2026-12-29`）：`✅ 本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：**
>   - `cbor`（L1 新建）：`4/4 ×4`，跨 4 目标 `0w`，零依赖 RFC 8949 + 确定性编码 + 防炸弹上限（`DecodeAttestation4KB` `8.4 us` / `473.6 MB/s`）；
>   - `webauthn`（L3）：已成功从阻塞态 `msgpack` 迁移至纯 Lin `cbor >=0.1.0`，`13/13 ×4`，跨 4 目标 `0w`（`ParseAuthData` `849.8 ns`、`VerifyClientData` `2.2 us`）；
>   - `policy-auth`（L3 新建）：`6/6 ×4`，跨 3 目标 `0w`，统一 RBAC/ABAC(`expr`)/ReBAC + Casbin `.conf/.csv` + 热重载（`RbacEnforce` `5.3 us`）。
> - **阶段二冲刺 S：** 对接真实 OpenTelemetry Collector（`:4317` gRPC & `:4318` HTTP）与真实浏览器 Passkey 联调。

## 1. 定位、LV 层级与演进定级

- **覆盖仓库**：
  - `cbor`（新建 `L1` 纯安全 Lin 仓，RFC 8949）：`空白 → S`
  - `webauthn`（`L3`，当前 `B`，因依赖 `msgpack` 上游 `msgpack` 编译阻塞 受阻）：`B → S`
  - `otel`（`L3`，`5,792L`，当前 `A`）：`A → S`
  - `oauth2`（`L3`，`1,936L`，当前 `A`）& `jwt`（`L3`，`2,453L`，当前 `A`）：`A → S`
  - `auth-extra`（`L3`，`1,779L`，当前 `S`）：保持 `S` 并统一为全生态 2FA 底座
- **一句话定位**：新建零依赖 RFC 8949 `cbor` 一举解封 `webauthn`（Passkey/FIDO2），为 `otel` 补齐 **OTLP/gRPC 与 Logs 信号**，为 `jwt` 补齐 **RS256/ES256 签发**，形成横跨全部 6 大主轴的零信任身份与三支柱可观测总线。

---

## 2. 硬核竞品三维对比表

| 组件 | 业界标杆 (Go / Rust) | 当前现状 | 升级后目标 (`S`) |
| :--- | :--- | :--- | :--- |
| **`cbor` (L1 新建)** | `fxamacker/cbor` (Go) / `ciborium` (Rust) | 缺失（`webauthn` 误绑 `msgpack` 且被 上游 `msgpack` 编译阻塞 阻塞） | 完整 RFC 8949（Major 0–7、确定性规范编码 CDE、Tag、防嵌套炸弹 `MAX_DEPTH=64`、零 `unsafe`、解码 **`>=400 MB/s`**） |
| **`webauthn`** | `go-webauthn` / `webauthn-rs` | 依赖 `msgpack` 阻塞 | 切换至独立 `cbor`：完整 FIDO2/Passkey 注册与断言验证（COSE ES256/EdDSA/RS256、Attestation `packed`/`none`、Origin/RP ID/Challenge/SignCount 克隆检测），**跨 native/WASM/JS 0w 通吃** |
| **`otel`** | `opentelemetry-go` / `opentelemetry-rust` | Traces + Metrics + OTLP/HTTP JSON (`A`) | 补齐 **OTLP/gRPC 导出（零依赖线协议编码 + `grpc` 传输）**、**Logs 信号（结构化日志自动关联 TraceID/SpanID）**、尾部采样与批处理背压丢弃保护 |
| **`jwt` + `oauth2`** | `golang-jwt` + `coreos/go-oidc` | `jwt` 仅 EdDSA 签发；`oauth2` 缺后台刷新 (`A`) | `jwt` 补齐 **RS256/ES256 签名签发** + JWKS 轮换；`oauth2` 补齐 Token 自动后台预刷新、PKCE/OIDC Discovery 缓存、PAR/DPoP 防重放 |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
- **`cbor`（L1 独立基础库）**：严格 RFC 8949（含整数最短编码、Canonical Deterministic Encoding、Indefinite-length 流式边界、严格防 OOM 长度与递归深度上限），不仅服务 `webauthn`，同时作为 CoAP / IoT 边缘协议（主轴 3）与 `service-kit` 二进制序列化备选。
- **全链路安全铁律**：
  - 严禁 `alg: none` 与 RS/HS 算法混淆；所有口令/HMAC/TOTP/CSRF 比对必须 `crypto.ConstantTimeEq`；所有私钥与恢复码析构必须 `crypto.Zeroize()`；
  - `oauth2` Discovery / JWKS 拉取强制复用 SSRF 防护（禁内网私有段与重定向绕过）；
  - `otel` Exporter 严格有界队列（满队丢弃并递增自监控计数器，绝不拖死业务协程或导致 OOM）。
- **零 `protobuf` 阻塞路径**：`otel` 的 OTLP/gRPC 使用手写轻量精简 Protobuf wire 编码（约 400 行零外部依赖），直接经 `lin-community/grpc` 发送至官方 OpenTelemetry Collector / Jaeger / Tempo / Prometheus，彻底绕开 上游 `protobuf` 编译阻塞 风险！

### 诚实克制边界
- `webauthn` **不做**老旧 U2F/FIDO1 与冷门 TPM/Android SafetyNet 硬件证书链全量校验（聚焦主流 Passkey：`none` 与 `packed` Attestation）。
- `jwt` **不做**复杂嵌套 JWE 多接收者加密（按需以 `hpke` 替代）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-edge / lin-s3 / lin-bastion / grove / iot-media-hub
 └─ L3: otel / auth-extra / webauthn / oauth2 / jwt / prometheus
     ├─ L2: grpc / tls (原生加密导出与 OIDC 拉取)
     └─ L1: cbor (新建) / asn1 / rsa / argon2 / bytes / encoding / url
```

- **统一身份与可观测 DIP 契约**：
  - `trait IdentityVerifier { fun VerifyToken(self, raw: String) -> Principal ! AuthError }`（`jwt`/`oauth2`/`webauthn` 统一输出 `Principal`）；
  - `trait SpanExporter { fun ExportSpans(self, batch: Slice[SpanData]) -> Unit ! OtelError }`（OTLP/HTTP JSON、OTLP/gRPC、Stdout 三种实现自由切换）。

---

## 5. 跨主轴互相验证闭环

- **主轴 1**：`lin-edge` 入口生成 `traceparent` → `service-kit` 透传给 `grpc` 微服务 → `otel` 通过 OTLP/gRPC 上报至 Jaeger/OTel Collector；`lin-bastion` 与 `lin-s3` Web 后台接入 `auth-extra` 2FA + `webauthn` Passkey。
- **主轴 3**：`coap` 与边缘设备固件复用 L1 `cbor` 做紧凑二进制遥测编码。
- **主轴 4/6**：`iot-media-hub` 与 `lin-workspace` 统一使用 `oauth2`/`jwt` 鉴权与 `otel` 耗时追踪。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **`cbor` Gate 1–5**：通过 RFC 8949 官方 80+ 标准测试向量 + 畸形/超深嵌套/半截帧对抗单测 + `wasm32-wasi`/`js-none` 字节一致。
2. **`webauthn` Gate 1–4**：完全移除 `msgpack` 依赖改用 `cbor`，4 档测试 + 真实浏览器 Chrome/Safari Passkey 注册与登录 JSON/CBOR 向量 100% 验签通过。
3. **`otel` Gate 7**：真实对接官方 **OpenTelemetry Collector (`:4317` gRPC & `:4318` HTTP)** 实测 Traces + Metrics + Logs 三信号成功入库并还原完整跨服务调用树。

[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`lin-bastion` v0.2 — 打通 HTTPS + 真 WebSocket→SSH TCP 代理与端侧捕获

> **状态（`2026-12-29`）：`✅ v0.3.0 PASS（52eb446 独立审计通过，待 0.22.0 GA 发布）` · `🚧 Stage 3A 冲刺 S`**
> - **v0.3.0 已验证交付（`52eb446`，无环 DAG）：** 接入 `smart-http ^0.1.0` + SM2 `tlcp ^0.1.4`（`Plain`/`Tls13`/`TlcpSm2` 监听、`maxKeepAliveRequests = 0`、`RequestCtxPool` 清零、`SwitchableProtocol` WS→SSH 升级）、零 CDN CSP-nonce 控制台（`svg`/`icons`/`chart`）及防篡改合规报告导出（`report` `.TamperDetected` 失败关闭）。
> - **v0.3.0 实测指标：** `4/4` 跨目标 `check --deny-warnings` `0w`（`native+tests`/`cmd/lin-bastion`/`x86_64-linux`/`wasm32-wasi`）；`15/15 ×4`；`6` 基准 `5.83s`（`BenchDirtyTileDetect720p` `5.7 ms` `0B/0a`、`BenchWebSshVt100Pipeline` `18.4 us`、`BenchComplianceReportHtmlExport` `291.8 us`）。
> - **Stage 3A 诚实差距：** 待在真 OpenSSH `ssh` 客户端完成交互 PTY/端口转发 Gate 7 实测；OS 原生捕获/输入注入保留在纯 Lin DIP 边界外。

## 1. 定位、LV 层级与演进定级

- **包名**：`lin-community/lin-bastion`（现有 `3,107L` 非测试代码）
- **LV 层级**：`L4`（双模零信任堡垒机 + WebSSH/WASM + UU 远程级零知识跨端远控）
- **当前定级 → 目标定级**：`B · 半成品 → S · 很强`
- **一句话定位**：v0.1 已跑通零信任身份认证（Argon2id+TOTP 防重放）、Fail-Closed RBAC、SHA-256 审计链、`known_hosts` Fail-Closed、RS-FEC 15% 丢包远控纯核与 7 端构建；v0.2 彻底消除「仅明文 HTTP + 内存态 SSH/画面」的半成品短板，落地**真 HTTPS/TLCP + 浏览器 WebSocket↔目标主机真 SSH TCP 代理 + SFTP 传输通道 + 被控端真实桌面捕获/输入注入薄适配器**。

---

## 2. 硬核竞品三维对比表

| 对比维度 | JumpServer (Python/Go) | Teleport (Go) | RustDesk (Rust) | `lin-bastion` v0.2 (纯 Lin 目标) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 全量堡垒机 WebSSH/SFTP/录像/审批（部署重） | 零信任 SSH/K8s/DB 代理 + 短期证书 | 开源跨端远控 + 自建中继（无堡垒机） | **双模合体**：HTTPS/TLCP + 2FA/Passkey + **真 WebSocket→目标 SSH TCP 代理** + SFTP + Asciicast v2 在线回放 + **零知识加密中继（多会话双向路由）** + 桌面远控端真捕获/输入 |
| **性能吞吐 / 延迟** | 多组件栈，WebSSH 延迟 `~15–30 ms` | 单代理延迟 `~3–8 ms` | 远控端到端 `<30 ms` | WebSSH 代理转发延迟 **`<2 ms`**；零知识中继单核 **`>=120k pkt/s`**；720p 脏矩形扫描 **`<=4.7 ms` (`0 allocs`)** |
| **体积与内存 RSS** | Docker 全家桶 `>2 GB` / RSS `>1.5 GiB` | 二进制 `~180 MB` / RSS `~120 MiB` | 中继 `~15 MB` / 客户端 `~35 MB` | 服务端静态 ELF64 **`<2.5 MB`** / Idle **`<8 MiB`**；移动纯核 SDK `.so/.a` **`<1 MB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（打穿 `B → S` 的 5 项硬能力）
1. **原生 HTTPS (TLS 1.3) & 国密 TLCP 门户与中继加密**：接入 `tls`/`tlcp`，强制 `Secure; HttpOnly; SameSite=Strict` Cookie，支持 `webauthn` Passkey 登录与 `auth-extra` TOTP 共存。
2. **真 WebSocket (`ws`) → 真实目标 SSH 服务器 (`ssh` over TCP) 双向代理闭环**：
   - 浏览器/WASM 通过 `wss://<bastion>/ws/ssh?ticket=...` 建立 WebSocket 连接；
   - 服务端实时校验工单 + RBAC → `TcpStream.Connect(asset.host:asset.port)` 拨号真实 `sshd` → 经 `KnownHostStore` **Fail-Closed** 校验主机指纹 → 协商 PTY 与 Shell → 双协程全双工桥接浏览器输入与 `sshd` 输出；
   - 所有上行命令实时经 `CommandPolicy` 拦截、所有输出经 `vt100` 同步写 Asciicast v2 录像并归档至 `lin-s3` / 本地 `--data`、SHA-256 哈希链持久化进 `lindb`。
3. **真 SFTP 文件上传/下载通道**：复用 `ssh` SFTP 协议与防穿越检查，通过门户提供审计留痕的受控文件传取。
4. **双端配对零知识中继（多会话双向路由 + NAT 打洞协调）**：
   - 升级 `HandleRelayTcp` 为完整双工长连接配对中继（`host` 与 `client` 凭一次性令牌注册到同一 Room，双向实时流式转发 `lin-link` E2EE 密文，超时回收、每连接速率限制），配合 `lin-link` STUN 优先尝试 P2P 直连，不通自动回退中继。
5. **桌面远控端真实渲染与系统捕获桥接（可选 L4 FFI 插件）**：
   - 远控端（Control Console）接入主轴 5 的 `window` + `wgpu` 硬件渲染；
   - 被控端（Host Agent）提供极薄 L4 平台捕获/输入注入适配层（macOS ScreenCaptureKit/CGEvent、Linux X11/Wayland Portal、Windows DXGI/SendInput），同时**保持核心包 100% 纯安全 Lin 零 FFI**，确保 WASM/JS/移动三端继续 `0w` 同核编译！

### 诚实克制边界
- **不做** RDP / VNC 协议代理（专注 SSH/SFTP 与自研高抗丢包 `lin-link` 零知识远控）。
- **不做** 复杂 BPM 多级串行审批流引擎（提供干净的工单签发/吊销与 Webhook 外部审批回调）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: lin-bastion v0.2 (核心服务端纯 Lin + 可选桌面 Agent FFI 壳；运行时经 PG Wire/S3 API 联动 lindb/lin-s3)
 ├─ L3: ssh / lin-link / auth-extra / webauthn / otel / s3 (录像归档) / postgres (对接 lindb)
 ├─ L2: loom-ui / vt100 / gui-kit / video / tls / tlcp / ws / smart-socket
 └─ L1: argon2 / erasure / blake3 / cbor
```

- **DIP 隔离契约**：
  - `trait DesktopCaptureSource { fun CaptureRgba(...) -> Frame ! BastionError }`（默认内置无头合成帧源用于测试，桌面 Host Agent 注入 OS 真捕获实现）；
  - `trait DesktopInputInjector { fun Inject(ev: DesktopInputEvent) -> Unit ! BastionError }`；
  - `trait RecordingStore { fun SaveCast(id: String, cast: Slice[U8]) -> String ! BastionError }`（支持本地 `--data` 与 `lin-s3` 两种实现）。

---

## 5. 跨主轴互相验证闭环

- **主轴 1**：由 `lin-edge v0.2` 提供边缘 WSS/HTTPS 反向代理；审计元数据落 `lindb`，Asciicast 录像落 `lin-s3`，Passkey 走 `webauthn`+`cbor`。
- **主轴 5**：远控桌面端通过主轴 5 的 `window`+`wgpu` 实现 60 FPS 硬件加速画布显示，彻底超越纯软件 `SoftwareSurface`。
- **主轴 6**：审计日志与工单报表直接调用 `xlsx v0.2` 一键导出带样式 Excel 审计报告。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **Gate 7 真外部工具联调（必须全过）**：
   - 本地起一台真实 OpenSSH `sshd`（或 `ssh` 测试服务端），通过 `lin-bastion` 的 `wss://` 接口（由 `node v24` WebSocket 客户端扮演浏览器）完成：**未知主机 Key 拒收 → 录入 `known_hosts` → 登录拿工单 → 实时执行 `uname -a` 收回真实输出 → 发送 `rm -rf /` 被策略拦截 → 断开自动落盘 Asciicast v2 并验证 SHA-256 审计链完整**；
   - 两个真实 `node` TCP 端点经 `lin-bastion` 零知识中继互发 `lin-link` E2EE 帧验证端到端双向穿透且中继抓包零明文；
   - 纯核 `native == wasm32-wasi == js-none` 字节一致 + 移动三端（Android `.so` / iOS `.a` / OHOS `.so`）真编译继续 `0` 错。
2. **开发者接入大纲**：`./lin-bastion --https-listen 0.0.0.0:8443 --relay-listen 0.0.0.0:9443 --tls-cert ... --data ./data --s3-endpoint http://127.0.0.1:9000`。

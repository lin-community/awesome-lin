[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 1](../01-microservices-cloud.md)

# 设计卡：`service-kit` 微服务治理骨架与统一负载均衡（Client LB ↔ Edge LB）

> **状态（`2026-12-29`）：`✅ 本地已达 A（v0.1.0，待 0.22.0 GA 发布）`**
> - **已验证交付：** 零 `tram` 依赖环的 `L2` 微服务治理骨架（4 层配置 + LIFO 优雅排空、Nacos/etcd/Memory 发现与 LB、非幂等零重试熔断调用、Prometheus Golden Signals + OTel W3C `traceparent`、强制 `X25519MLKEM768` 后量子 TLS 1.3 mTLS 策略），附双语《微服务与云原生指南》。
> - **实测指标：** `5/5 ×4`（`none`/`size`/`speed`/`race`），跨 `native --include-tests` 与 `x86_64-linux` 全 `0w`。
> - **阶段二冲刺 S：** 在真实多节点 Nacos/etcd 与 `grpc` 集群上补充故障注入与长稳压测。

## 1. 定位、LV 层级与演进定级

- **包名**：`lin-community/service-kit`（新建纯安全 Lin 仓，零 `unsafe`、零 FFI）
- **LV 层级**：`L2`（纯治理 Trait 与无状态客户端 LB 核心，零业务协议耦合，供所有 L3 中间件与 L4 应用向上实现）
- **当前定级 → 目标定级**：`空白 → S · 很强`
- **一句话定位**：用 **5 大正交 DIP Trait** 统一服务注册发现（`nacos`/`etcd`/DNS）、客户端 LB（P2C/EWMA/WRR/一致性哈希）、拦截器中间件链（熔断/限流/超时/重试预算/Trace 透传）、编解码与健康探针，同时向 `lin-edge` 导出无状态 `EndpointPicker`，实现东西向与南北向负载算法零重复。

---

## 2. 硬核竞品三维对比表

| 对比维度 | Go-Zero / Kratos (Go) | Tonic + Tower (Rust) | Spring Cloud (Java) | `service-kit` (纯 Lin 目标) |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 完整注册发现、P2C LB、熔断限流、OTel、优雅停机 | Tower `Service` 组合、平衡器、超时重试 | 全家桶极全但配置繁重 | **核心 90% 对标 Kratos/Go-Zero**：5 大 Trait、P2C+EWMA、熔断/限流/重试预算、W3C Trace、优雅停机、健康探针 |
| **性能吞吐 / 延迟** | 路由+拦截器额外开销 `~1.5–4 us/call` | 零成本抽象 `<300 ns/call` | `~15–40 us/call` + GC 停顿 | **`EndpointPicker` 选点 `<80 ns/op` (`0 allocs`)**；完整 5 层中间件链开销 **`<600 ns/call`** |
| **体积与内存 RSS** | 单服务 `18–35 MB` / Idle `25–50 MiB` | 单服务 `8–18 MB` / Idle `12–25 MiB` | JAR + JVM `250–600 MiB` | 单服务静态 ELF64 **`2–4 MB`** / Idle **`<10 MiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
- **5 大正交 Trait**：`Registry`（注册/注销/心跳/Watch 变更流）、`LoadBalancer`（WRR / P2C+EWMA 延迟感知 / 一致性哈希 / Zone 亲和）、`Middleware`（洋葱模型拦截器链）、`Codec`（JSON/Protobuf/Raw）、`HealthProbe`（`/livez`、`/readyz` + 摘流等待）。
- **过载保护与级联雪崩防护**：基于 `resilience` 集成滑动窗口熔断器、令牌桶/并发度限流、**重试预算（Retry Budget，限制重试占比 `<=10%` 防重试风暴）**、Deadline 逐跳传递（`remainingMs` 扣减）。
- **优雅启停（Graceful Lifecycle）**：`SIGTERM` 触发先从 `Registry` 反注册 → 等待排空窗口 → 拒绝新请求 → 等待在途请求完成或超时强退。
- **零分配热点选点**：`EndpointPicker` 读写分离不可变快照（原子切换），热路径选点零锁竞争、零堆分配。

### 诚实克制边界（显式不做，绝不画饼）
- **不做**全自动代码侵入式 AOP/运行时字节码织入（坚持显式 Trait + 组合链，保持静态可读与低延迟）。
- **不做**完整 Istio Sidecar 控制面 xDS（优先直连 `nacos`/`etcd`/DNS 轻控制面）。
- **不做**复杂多云分布式事务 Saga/TCC 编排引擎（留待 L3 独立长尾库按需孵化）。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: 业务微服务 / lin-edge (复用 EndpointPicker) / grove 应用
 ├─ L3 (向上实现/组合 service-kit Trait 的适配方): nacos / etcd / otel / config
 └─ L2: service-kit (本仓：定义 5 大 DIP Trait + EndpointPicker + 中间件链；不反向依赖任何 L3)
     ├─ L1: resilience (熔断/限流/退避)
     └─ std / core (core.atomic, std.time)
```

### 核心 DIP Trait 契约

```lin
pub struct ServiceInstance {
    pub id: String
    pub serviceName: String
    pub endpoint: String        // "10.0.1.12:9090"
    pub weight: I64
    pub zone: String
    pub metadata: Map[String, String]
    pub healthy: Bool
}

pub trait Registry {
    pub fun Register(self, inst: ServiceInstance, ttlSec: I64) -> Unit ! ServiceError
    pub fun Deregister(self, serviceName: String, id: String) -> Unit ! ServiceError
    pub fun Discover(self, serviceName: String) -> List[ServiceInstance] ! ServiceError
    pub fun Watch(self, serviceName: String, onChange: (List[ServiceInstance]) -> Unit) -> WatchHandle ! ServiceError
}

pub trait LoadBalancer {
    pub fun Update(self, instances: Slice[ServiceInstance])
    pub fun Pick(self, key: String, preferZone: String) -> ?ServiceInstance
    pub fun ReportOutcome(self, id: String, latencyUs: I64, ok: Bool)
}

pub trait Middleware {
    pub fun Invoke(self, ctx: CallContext, req: Slice[U8], next: NextHandler) -> List[U8] ! ServiceError
}

pub trait HealthProbe {
    pub fun CheckLive(self) -> Bool
    pub fun CheckReady(self) -> Bool
}
```

---

## 5. 跨主轴互相验证闭环

- **主轴 1 内部闭环**：`lin-edge v0.2` 复用 `EndpointPicker` 做网关侧南北向 LB；`grpc` + `nacos` + `etcd` 实现 `Registry` 做东西向客户端 LB；`otel` 实现 `Middleware` 自动传递 `traceparent`。
- **主轴 3/4 复用验证**：`iot-media-hub` 与 `smart-mqtt` 边缘集群复用 `HealthProbe` 与优雅停机；多节点推流路由复用一致性哈希 `LoadBalancer`。
- **主轴 2 沙箱验证**：在 `lin-vmm` MicroVM 中验证收到 `SIGTERM` 后 `<500 ms` 完成反注册 + 在途请求排空。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

### Gate 1–7 验收红线
1. **Gate 1–4**：100% 纯安全 Lin，零 `unsafe`/FFI；`native`/`x86_64-linux`/`wasm32-wasi`/`js-none` 全 `0w`；`none`/`size`/`speed`/`--race` 四档全绿（覆盖 16 协程并发 `Pick` + `Update` + `ReportOutcome` 零竞态）。
2. **Gate 5 (`@Bench`)**：`BenchP2cPick100Nodes` `<100 ns/op` (`0 allocs`)；`BenchConsistentHashPick` `<120 ns/op`；`BenchMiddlewareChain5` `<600 ns/op`。
3. **Gate 6–7（真联调）**：真实拉起 1 个 `nacos`（或 `etcd`）+ 3 个 `grpc` 后端实例，强杀 1 个后端验证 `<2 s` 自动摘除零报错、注入 50 ms 延迟验证 P2C+EWMA 将 >85% 流量切往健康低延迟节点。

### 开发者接入示例大纲（30 行起服务）
1. `let cfg = config.Load("service.toml")` 加载端口与注册中心配置；
2. `let reg = nacos.NewRegistry(cfg.nacos)` 注册自身并订阅下游；
3. `let lb = service_kit.NewP2cEwmaBalancer()` 绑定下游 `grpc` 客户端；
4. `let chain = service_kit.Chain([otel.TraceMw(), resilience.CircuitMw(), service_kit.TimeoutMw(2000)])` 组装中间件；
5. `service_kit.ServeWithGracefulShutdown(srv, reg, probe)` 托管生命周期。

[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md)

# 主轴 2：Lin-OS · RTOS · MicroVM 虚拟化

> **定位**：充分发挥 Lin 语言 `--bare`（裸机无 OS）、`@NoGC`（硬实时零停顿）与极小静态体积优势，打造从 **MCU 硬实时内核 (`rtos`) → 裸机微内核 (`lin-os`) → Firecracker 级轻量 MicroVM (`vmm`) → 极简容器运行时 (`oci-runtime`)** 的垂直系统栈。

> **当前状态（`2026-12-29`）：`✅ 8/8 本地已达 A（Gates A + B + C 全部独立验证 PASS，待 0.22.0 GA 统一复验发版）`**
> - **阶段 A 全量清零（`0` 缺口）：** 全部 8 个新建系统/组件（`fs-bare`、`net-bare` [Gate A]、`rtos`、`vmm` [Gate B]、`lin-os`、`hvf`、`kvm`、`oci-runtime` [Gate C]）均已在冻结 `lin 0.22.0-dev @ d511180` 上通过 `fmt`/`check 0w`/`test ×4`/`bench` 与独立只读审计；`hvf`（`774L`）与 `kvm`（`792L`）严格 `<800` 非测行并经 `dynload ^0.1.5` 实跑 `clang -O2 -Wall -Wextra -Werror` mock `.dylib` E2E。
> - **分层与契约：** `lin-os`（无环 DAG，`@file:NoGC`，挂载 `fs-bare`+`net-bare`+`rtos`）；`oci-runtime`（无环 DAG，复用 `vmm`/`tar`/`gzip`/`zstd-pure`/`s3`/`fs-bare`/`net-bare`/`bytes`）；`hvf`/`kvm` 实现统一 `vmm.backend.HypervisorBackend` DIP。
> - **阶段 B 诚实差距（`A → S`）：** 推进真机 QEMU 启动、真实 macOS HVF / Linux KVM 微虚机冒烟与 `dynload 0.1.5` 先行发布。

---

## 1. 架构愿景与诚实边界

我们**绝不做大而全的 Linux 克隆**（不追百万行驱动、不追桌面 POSIX 全兼容），而是精准切入 Lin 优势最炸裂的两个真实战场：

1. **云原生安全沙箱（对标 Firecracker / Cloud Hypervisor）**：`<5 ms` 冷启动 MicroVM、`<5 MiB` VMM 内存开销，直接承载主轴 1 的 `lin-edge` 边缘函数（`lin-fn`）与多租户无服务器负载。
2. **工业与边缘裸机系统（对标 FreeRTOS / Zephyr + 精简 seL4 理念）**：与主轴 3 共用 `--bare` + `@NoGC` 内核、无堆确定性调度、零拷贝 `net-bare` 协议栈与掉电安全 `fs-bare` 文件系统。

---

## 2. 六大核心组件蓝图

```mermaid
flowchart TD
    subgraph CloudSandbox["云原生沙箱层 (主轴 1 协同)"]
        Ctr["oci-runtime (OCI 镜像解包 · cgroups/namespace 或 MicroVM 路由)"]
        Vmm["vmm (Firecracker 级 MicroVM 控制器 · virtio-blk/net/vsock/console)"]
        Kvm["kvm (Linux /dev/kvm ioctl 薄绑定)"]
        Hvf["hvf (macOS Hypervisor.framework 薄绑定)"]
    end

    subgraph BareKernel["裸机与实时内核层 (主轴 3 协同)"]
        Os["lin-os (x86_64/aarch64/riscv64 微内核: 页表/中断/IPC/Capability)"]
        Rtos["rtos (确定性抢占/优先级继承/无锁队列 · MCU --bare @NoGC)"]
        FsBare["fs-bare (掉电安全日志块文件系统 · 复用 storage-kit PageIo/CRC32C)"]
        NetBare["net-bare (零拷贝无堆 L2-L4 协议栈 · 复用 net-pkt)"]
    end

    Ctr --> Vmm
    Vmm --> Kvm
    Vmm --> Hvf
    Vmm -.->|"加载 Guest 镜像"| Os
    Os --> FsBare
    Os --> NetBare
    Rtos --> FsBare
    Rtos --> NetBare
```

| 仓名 | LV 层级 | 目标形态 | 核心职责与克制边界 |
| :--- | :---: | :--- | :--- |
| **`rtos`** | L3 | 纯 Lin `--bare` `@NoGC` | 固定优先级抢占式调度、优先级继承互斥量（防反转）、静态任务池、软定时器、中断安全 RingBuf；**克制**：不支持动态进程/MMU，面向 STM32/ESP32-C3/RP2040/RISC-V MCU |
| **`lin-os`** | L4 | `--bare` 微内核（DAG） | `x86_64` / `aarch64` / `riscv64` 引导、4 级页表与物理帧分配、中断/时钟/UART、Capability 权限模型与零拷贝 IPC；挂载 `fs-bare` + `net-bare` 并复用 `rtos`；**克制**：仅 virtio + UART/GIC/APIC 驱动，不追通用 PC 外设 |
| **`fs-bare`** | L2 | 纯 Lin `--bare` `@NoGC` | 掉电安全（Power-Loss Resilient）日志/COW 块文件系统（对标 LittleFS / 精简 ext2+WAL），定义 `BlockDevice` 并适配 `storage-kit` |
| **`net-bare`** | L2 | 纯 Lin `--bare` `@NoGC` | 复用 **`net-pkt`** 实现零堆分配 ARP、IPv4/IPv6、ICMP、UDP、精简状态机 TCP 与 DHCP 客户端（对标 `smoltcp`），驱动抽象为 `NetDevice` Trait（virtio-net / MCU MAC） |
| **`vmm`** | L4 | 宿主机 VMM 引擎（DAG） | ELF/Linux/lin-os 内核加载、内存槽映射、virtio-mmio (`blk`/`net`/`console`/`vsock`/`rng`)、串口重定向、微秒级启动与 REST 管理口；底层通过 `HypervisorBackend` DIP Trait 挂载 `kvm` / `hvf` |
| **`kvm` / `hvf`** | L4 (FFI) | 极薄平台绑定（`<800L`） | 分别封装 Linux `/dev/kvm` `ioctl`（`792L`）与 macOS `Hypervisor.framework`（`774L`，ARM64），经 `dynload ^0.1.5` 动态加载，仅负责 vCPU 生命周期、内存映射与 VMExit 分发，所有设备模拟留在纯 Lin `vmm` |
| **`oci-runtime`** | L4 | 轻量容器/沙箱 CLI（DAG） | 复用 `vmm` + `tar` + `gzip`/`zstd-pure` + `s3` + `fs-bare` + `net-bare` 拉取/解包 OCI 镜像，支持直接拉起 `vmm` MicroVM 沙箱或 Linux namespace/cgroups v2 隔离进程 |

---

## 3. 与主轴 1、主轴 3 的共享核与双向验证闭环

| 联动主轴 | 共享核心库 | 双向验证闭环（互相烤机） |
| :--- | :--- | :--- |
| **↔ 主轴 1（云原生）** | `storage-kit`, `net-pkt`, `tar`, `zstd-pure`, `lin-edge`, `lin-redis` | ① `vmm` 直接启动承载 `lin-edge` `lin-fn` 的多租户沙箱，验证冷启动 `<10 ms` 与内存硬隔离；② `vmm` 的 `virtio-blk` 用 `lindb`/`storage-kit` 跑 `kill -9` 断电恢复烤机；③ `virtio-net` 用 `lin-redis` 跑真实 TCP 压测 |
| **↔ 主轴 3（工业物联网）** | `mcu-hal`, `tsdb-ring`, `modbus`, `can`, `net-pkt` | ① `rtos` + `mcu-hal` 在 QEMU ARM/RISC-V 与真实 MCU 上跑 `1 kHz` 硬实时控制环（验证最大中断抖动 `<50 us`）；② `net-bare` 跑通无 OS 裸机 Modbus TCP / MQTT-SN 遥测上报；③ `fs-bare` 承载 `tsdb-ring` 掉电安全滚动落盘 |

---

## 4. 详细设计卡直达

- 核心系统设计卡：[lin-os-rtos-and-vmm.md](cards/lin-os-rtos-and-vmm.md)（包含 Firecracker / seL4 / FreeRTOS / smoltcp 三维竞品对比、DIP Trait 契约与 QEMU/KVM/HVF Gate 1–7 验收标准）。

---

## 5. L4 → L3 → L2 → L1 分层依赖矩阵

| LV 层级 | 核心库与系统 | 向下依赖（严格单向） |
| :---: | :--- | :--- |
| **L4（系统与虚拟化）** | `lin-os`, `vmm`, `kvm`, `hvf`, `oci-runtime` | `fs-bare`, `net-bare`, `rtos`, `storage-kit`, `tar`, `gzip`/`zstd-pure`, `s3`, `dynload` |
| **L3（实时内核与硬件抽象）** | `rtos`, `mcu-hal` | `fs-bare`, `net-bare`, `core.atomic`, `core.mem`（严格 `--bare` + `@NoGC`） |
| **L2（裸机协议与存储核）** | `fs-bare`, `net-bare`, `net-pkt`, `storage-kit` | `bytes`, `crc32c`（内置于 `storage-kit`）, `encoding` |
| **L1（零依赖基础）** | `bytes`, `encoding`, `tar`, `gzip`, `zstd-pure`, `blake3` | 仅 `core` / `std` |

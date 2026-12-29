[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 2](../02-lin-os-virtualization.md)

# 设计卡：`lin-os` + `rtos` + `fs-bare` + `net-bare` + `vmm` (`kvm`/`hvf`) + `oci-runtime`

> **状态（`2026-12-29`）：`✅ 8/8 本地已达 A（Gates A + B + C 全部独立验证 PASS，待 0.22.0 GA 统一复验发版）`**
> - 本卡涉及的 8 个新建系统/模块（`fs-bare`、`net-bare` [Gate A]、`rtos`、`vmm` [Gate B]、`lin-os`、`hvf`、`kvm`、`oci-runtime` [Gate C]）全部已在冻结 `lin 0.22.0-dev @ d511180` 上通过 `fmt`/`check 0w`/`test ×4`/`bench` 与独立只读审计。
> - `lin-os` 与 `oci-runtime` 采用无环 DAG `src/`；`hvf`（`774L`）与 `kvm`（`792L`）严格 `<800` 非测行并经 `dynload ^0.1.5` 实现 `vmm.backend.HypervisorBackend`。
> - 阶段 B 诚实差距：推进真机 QEMU 启动、macOS HVF / Linux KVM 实机微虚机冒烟与 `dynload 0.1.5` 先行发布。

## 1. 定位、LV 层级与演进定级

- **覆盖仓库（全部新建，归属主轴 2）**：
  - `fs-bare`（`L2`，`--bare` `@NoGC`）& `net-bare`（`L2`，`--bare` `@NoGC`）：`空白 → A/S`
  - `rtos`（`L3`，`--bare` `@NoGC`）：`空白 → A`
  - `lin-os`（`L4`，`--bare` 微内核）：`空白 → A`
  - `vmm`（`L4` 纯 Lin VMM 核心）+ `kvm`/`hvf`（`L4` 极薄 FFI）+ `oci-runtime`（`L4`）：`空白 → A/S`
- **一句话定位**：用最小代码量发挥 Lin `--bare` 与 `@NoGC` 的极限优势——底层两块可复用纯核心（`fs-bare`/`net-bare`）向上同时驱动 **MCU 硬实时 RTOS**、**QEMU/MicroVM 可启动微内核 `lin-os`** 以及 **Firecracker 级轻量云沙箱 `vmm`**。

---

## 2. 硬核竞品三维对比表

| 对比维度 | Firecracker (Rust) | FreeRTOS / Zephyr (C) | smoltcp (Rust) | Lin 主轴 2 栈目标 |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 生产 KVM MicroVM (`virtio-blk/net/vsock/serial`) | 工业级 MCU RTOS + 海量芯片 BSP | 无堆 `no_std` L2–L4 TCP/IP 协议栈 | **高杠杆核心覆盖**：`vmm` 支持 Linux KVM **+ macOS HVF 双平台** `virtio-mmio`；`rtos` 确定性抢占+优先级继承；`net-bare` 零堆 ARP/IP/ICMP/UDP/TCP/DHCP；`fs-bare` 掉电安全块文件系统 |
| **性能吞吐 / 延迟** | MicroVM 启动 `~125 ms` (内核+用户态)；VMM 开销 `~5 MiB` | 任务切换 `<2 us`；中断延迟 `<5 us` | 无堆零拷贝，100 Mbps+ MCU 跑满 | `vmm` 拉起 `lin-os` 微内核 **`<15 ms`**；`rtos` 上下文切换 **`<3 us`**（零 GC 停顿）；`net-bare` 解析复用 `net-pkt` `0 allocs` |
| **体积与内存 RSS** | Firecracker `~4 MB` / RSS `~5 MiB` | FreeRTOS ROM `8–20 KB` / RAM `2–8 KB` | ROM `~35 KB` | `vmm` 静态二进制 **`<2.5 MB`** / 开销 **`<5 MiB`**；`rtos` 核心 ROM **`<24 KB`**；`lin-os` 内核 ELF **`<256 KB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
1. **`fs-bare` & `net-bare`（先建底座，独立可测）**：
   - `fs-bare`：基于 `storage-kit.PageIo` Trait 实现日志型/COW 块文件系统（目录树、文件读写、磨损/坏块跳过、CRC32C 校验、`kill -9`/随机断电测试 100% 元数据一致），支持在宿主机内存/文件上用 `lin test --race` 跑满测试，同时 `--bare` 编译零报错。
   - `net-bare`：直接复用 **`net-pkt` (`S`)** 实现零堆 ARP 缓存、IPv4/IPv6、ICMP Echo、UDP、RFC 9293 精简 TCP 状态机（SYN/ACK/FIN/RST/滑动窗口/重传超时）与 DHCPv4；可通过宿主机 TAP/虚拟网卡或回环队列端到端与真实 OS 互通！
2. **`rtos`（硬实时 MCU 内核）**：
   - 严格 `--bare` + `@NoGC`：静态任务控制块（无动态堆分配）、固定优先级抢占调度、优先级继承互斥锁（杜绝优先级反转）、计数信号量、ISR 安全环形队列、滴答定时器；与主轴 3 `mcu-hal` 协同通过 `thumbv7em`/`riscv32` 交叉编译与 QEMU 仿真验证。
3. **`lin-os`（教学与云沙箱双用微内核）**：
   - 支持 `aarch64` (`qemu-system-aarch64 -M virt`) 与 `x86_64` (`q35`) 引导，完成页表隔离、物理页帧分配、时钟/UART 中断、virtio-mmio 块/网驱动、挂载 `fs-bare` + `net-bare` 并暴露 Capability 权限表与轻量 IPC；能在 QEMU 与 `vmm` 中真实启动并响应外部 `ping` / HTTP 探针。
4. **`vmm` + `kvm` / `hvf` + `oci-runtime`**：
   - 纯 Lin `vmm` 实现 ELF/Linux 内核加载、物理内存槽、设备树/ACPI 最小表生成、virtio-mmio (`console`/`blk`/`net`/`vsock`/`rng`) 模拟；
   - `kvm`（Linux `/dev/kvm`，`792L`）与 `hvf`（macOS `Hypervisor.framework`，`774L`）各自保持 `<800` 行极薄 FFI，实现统一 `vmm.backend.HypervisorBackend` Trait；
   - `oci-runtime` 复用 `vmm` + `tar` + `gzip`/`zstd-pure` + `s3` + `fs-bare` + `net-bare` 拉取 OCI 镜像并一键以 `vmm` MicroVM 拉起。

### 诚实克制边界
- `lin-os` **不做** POSIX 全兼容层、桌面图形驱动、USB/PCIe/Wi-Fi 海量物理硬件驱动（只做 virtio + UART/GIC/APIC）。
- `vmm` **不做** 实时热迁移（Live Migration）、GPU VFIO 直通与 BIOS/UEFI 全套旧主板模拟（纯现代直启内核）。
- `net-bare` **不做** 完整 IPSec/BGP/多播路由表。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: oci-runtime → vmm → (kvm | hvf)
L4: lin-os ──┐
L3: rtos   ──┼─→ L2: fs-bare (定义 BlockDevice, 适配 storage-kit) + net-bare (依赖 net-pkt)
L3: mcu-hal ─┘       └─ L1: bytes / encoding / tar / gzip / zstd-pure
```

### 核心 DIP Trait 契约

```lin
pub trait NetDevice {
    pub fun Mtu(self) -> I64
    pub fun MacAddr(self) -> Array[U8, 6]
    pub fun RecvFrame(var self, dst: Slice[U8]) -> I64   // 0 = 无帧
    pub fun SendFrame(var self, frame: Slice[U8]) -> Bool
}

pub trait HypervisorBackend {
    pub fun CreateVm(self) -> VmHandle ! VmmError
    pub fun MapGuestMemory(self, vm: VmHandle, gpa: U64, hostPtr: U64, size: U64) -> Unit ! VmmError
    pub fun CreateVcpu(self, vm: VmHandle, id: U32) -> VcpuHandle ! VmmError
    pub fun RunVcpu(self, vcpu: VcpuHandle) -> VmExit ! VmmError
}
```

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 1**：`vmm` 直接承载 `lin-edge` 的多租户 `lin-fn` 沙箱，并以 `lindb` / `lin-redis` 压测 `virtio-blk` 与 `virtio-net`。
- **↔ 主轴 3**：`rtos` + `mcu-hal` + `fs-bare` + `net-bare` 组成工业边缘裸机固件基座，在 QEMU ARM/RISC-V 验证硬实时 Modbus/CAN 控制环。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **分阶段硬验收（杜绝 PPT 操作系统）**：
   - `fs-bare`：随机掉电测试（每写 1 页模拟 `kill`）1000 轮零元数据损坏；
   - `net-bare`：宿主机与虚拟网卡真实 `ping`（ICMP）+ `curl`（TCP HTTP）100% 互通；
   - `lin-os`：**真实 `qemu-system-aarch64 -M virt -nographic -kernel lin-os.elf`** 启动打印内核 Banner、完成页表/中断自检、挂载 `fs-bare` 并响应 TCP 探针；
   - `vmm`：在 macOS (`hvf`) 或 Linux (`kvm`) 上真实拉起 `lin-os`（及精简 Linux Kernel），测量冷启动毫秒数与 VMM RSS。
2. **开发者接入大纲**：`./vmm --kernel lin-os.elf --disk root.img --net tap0 --mem 64M` 或 `./oci-runtime run --vmm oci://registry/lin-fn:latest`。

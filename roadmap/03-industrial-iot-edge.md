[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[工业与能源协议矩阵](cards/industrial-protocols-stack.md) · [国标 GB/T 28181 全栈](cards/gb28181-full-stack.md) · [短板清零与 L1 升级](cards/c-tier-clearance-and-l1-b-upgrade.md)

# 主轴 3：工业 PLC/SCADA · 光储充能源 · 海洋 AIS · 车控诊断 · 合规读卡

> **蓝图定位**：以纯 Lin `@NoGC` / `--bare` 确定性编解码与单二进制低内存（`< 5 MiB` RSS）优势，直击工业现场「C/C++ 内存越界多、Go GC 抖动大、Java 吃内存」三重痛点，打通「MCU/PLC 现场总线 → 边缘数采网关 → 云边时序与视频联动 → 合规报表与审计」全链路。欢迎社区开发者按[认领流程](../ROADMAP.zh-CN.md)并发认领任一模块！

> **当前状态（`2026-12-29` · Lin `0.22.0` 预发布周期）：`✅ 既有核心 + 9/9 新建协议与硬件桥本地已达 A（Gates A–C 全部 PASS，待 0.22.0 GA 发布）`**
> - **已完成本地升级：** `coap`（`B→A`，`19/19 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`）、`edge-aiot-replay` Showcase（`B→A`，`11/11 ×4`，`EAR1` 归档与回环 Modbus→TsdbRing，支持 `--bare src/core`）；既有 `tsdb-ring`（`S`）、`modbus`（`A`）、`can`（`A`）、`smart-mqtt`（`A`）、`mqtt`（`A`）、`mcu-hal`（`A`）保持可用。
> - **阶段 A 新建 `9/9` 全部独立验证 PASS：** `iso7816`（Gate A，定义 `CardTransport` DIP）、`opcua`、`s7comm`、`power-grid`、`nmea`、`uds`（Gate B）、`pcsc`（实现 `iso7816.CardTransport`）、`serial`、`ble`（Gate C，均基于 `dynload ^0.1.5`）；阶段 B 推进真实 PLC/设备/读卡器/BLE/串口硬件实测。

---

## 1. 现状评估与认领矩阵

| 仓库 | LV | 当前状态（`2026-12-29`） | 非测行数 | 真实能力 | 阶段二 / 开放差距 | 目标档位 |
|---|---|---|---|---|---|---|
| `tsdb-ring` | L3 | **`✅ S`** | `1,345L` | `@NoGC` Gorilla XOR + Delta-of-Delta + SIMD 聚合，过 `--bare` | 单序列内存环；多点位持久化需配 `storage-kit`/`lindb` | **S** |
| `modbus` | L3 | **`✅ A`** | `1,516L` | 无溢出 CRC-16 + RTU 编解码 + TCP MBAP 客户端（FC01–06/15/16） | 缺 RS-485 串口驱动、从站（Slave）服务端与 Modbus/TCP Security（TLS） | **S** |
| `can` | L3 | **`✅ A`** | `1,163L` | Classic CAN / CAN FD + DBC 解析与 Intel/Motorola 位信号提取 | 缺 DBC 多路复用（`M`/`m0`）、`VAL_` 枚举表与 Linux SocketCAN 适配 | **S** |
| `smart-mqtt` | L3 | **`✅ A`** | `2,364L` | 单二进制 MQTT 3.1.1/5.0 Broker（TopicTrie/Retain/LWT/Auth/ACL/TLS） | 缺 QoS 2、持久化 WAL、WebSocket 接入与边缘桥接（Bridge） | **S** |
| `mqtt` | L3 | **`✅ A`** | `2,705L` | MQTT 3.1.1/5.0（含 Properties）+ TLS 1.3 客户端 | 缺 QoS 2、断线自动重连与离线消息队列 | **S** |
| `mcu-hal` | L3 | **`✅ A`** | `3,199L` | `@NoGC` / `bare=true` HAL Traits + STM32F4/ESP32-C3/RP2040 驱动 | 缺 DMA/中断向量封装、I2C/SPI 完整硬件驱动与实板长烤 | **S** |
| `coap` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `1,583L` | UDP 帧编解码、Blockwise 与重传追踪；`19/19 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w` | 阶段二补真 DTLS 外部对拍与 Observe 服务端压测 | **S** |
| **新建协议/桥接（9 仓）** | L2–L4 | **`✅ 本地已达 A（待 0.22.0 GA）`** | 平铺 `src/` | `opcua`、`s7comm`、`power-grid`、`nmea`、`uds`、`iso7816`（纯 Lin）、`pcsc`、`serial`、`ble`（`dynload ^0.1.5` mock `.dylib` E2E 全绿） | 阶段 B 补真 PLC/电网/读卡器/串口/BLE 实机联调与 `dynload 0.1.5` 先行发布 | **S** |

---

## 2. 目标版图与新建矩阵

```mermaid
flowchart TB
  subgraph Field["现场总线与物理接口（L4 轻 FFI / L3 @NoGC 编解码）"]
    SERIAL["serial (RS-232/RS-485 DE/RE)"]
    BLE["ble (GATT/扫描 跨平台薄绑定)"]
    PCSC["pcsc (WinSCard/PC/SC 薄绑定)"]
    MCU["mcu-hal (STM32F4/ESP32-C3/RP2040)"]
  end

  subgraph Proto["工业 / 能源 / 海洋 / 车控 / 读卡协议族（L3 纯 Lin Sans-IO）"]
    MODBUS["modbus v0.2 (RTU+TCP+Slave+TLS)"]
    OPCUA["opcua (Binary/Security/Browse/Sub)"]
    S7["s7comm (RFC1006/ISO-on-TCP/S7comm)"]
    IEC["power-grid (IEC 60870-5-104 + DL/T 645 + OCPP)"]
    NMEA["nmea (NMEA 0183/2000 + AIS 1-27)"]
    AUTO["uds (ISO-TP + UDS 14229 + OBD-II)"]
    SC["iso7816 (ISO 7816-4 APDU + TLV + 合规只读)"]
    CAN["can v0.2 (CAN FD + DBC Mux/VAL)"]
  end

  subgraph Edge["边缘汇聚与云边协同"]
    TSDB["tsdb-ring (边缘环形压缩)"]
    SMQTT["smart-mqtt v0.2 (QoS2 + WAL + 云桥接)"]
    GATEWAY["工业边缘网关 / SCADA 采集引擎"]
  end

  SERIAL --> MODBUS
  SERIAL --> IEC
  SERIAL --> NMEA
  PCSC --> SC
  MCU --> MODBUS
  MCU --> CAN
  CAN --> AUTO
  CAN --> NMEA
  MODBUS --> GATEWAY
  OPCUA --> GATEWAY
  S7 --> GATEWAY
  IEC --> GATEWAY
  NMEA --> GATEWAY
  AUTO --> GATEWAY
  SC --> GATEWAY
  BLE --> GATEWAY
  GATEWAY --> TSDB
  GATEWAY --> SMQTT
```

### 2.1 新建 8 大核心模块定位

1. **`opcua`（L3 纯 Lin）**：OPC UA Binary 线协议（`HEL/ACK/OPN/MSG/CLO`）、`Basic256Sha256` 安全通道、NodeId/Variant/DataValue、`Browse`/`Read`/`Write`/`CreateSubscription`/`Publish`，直连 Kepware / 西门子 TIA / open62541。
2. **`s7comm`（L3 纯 Lin）**：TPKT（RFC 1006）+ COTP（ISO 8073）+ S7comm（PDU Job/AckData、DB/M/I/Q 区域批量读写、CPU 状态），直连 S7-300/400/1200/1500（Put/Get 与 Snap7 实测互通）。
3. **`power-grid`（L3 纯 Lin）**：光储充与电力配网三合一——**IEC 60870-5-104**（APCI I/S/U 帧 + ASDU 遥测/遥信/遥控总召）、**DL/T 645-2007**（智能电表规约）、**OCPP / IEC 61850 MMS-lite**。
4. **`nmea`（L3 纯 Lin `@NoGC`）**：NMEA 0183（GGA/RMC/VTG/HDT/MWV）、NMEA 2000（基于 `can` 29-bit PGN 快包重组）、AIS（AIVDM/AIVDO 6-bit 装甲解码，覆盖 Type 1/2/3/4/5/18/19/24）。
5. **`uds`（L3 纯 Lin `@NoGC`）**：ISO 15765-2（ISO-TP 单帧/多帧重组流控）+ ISO 14229-1（UDS `0x10`/`0x11`/`0x14`/`0x19`/`0x22`/`0x27`/`0x2E`/`0x3E`）+ SAE J1979 OBD-II（Mode 01/02/03/09 PID 与 DTC 解码）。
6. **`iso7816`（L2 纯 Lin `@NoGC`）+ `pcsc`（L4 薄 FFI）**：ISO 7816-4 Command/Response APDU、ATR 解析、BER-TLV（复用 `asn1`）、合规则证/PIV/国密金融 IC 卡公开应用只读解析；`pcsc` 实现 `iso7816.CardTransport` 并通过 `dynload ^0.1.5` 封装 `WinSCard`/`libpcsclite`。
7. **`serial`（L4 薄 FFI）**：跨平台串口（POSIX `termios` + Windows `DCB/COMMTIMEOUTS`），支持波特率、奇偶校验、超时与 RS-485 DE/RE 方向切换。
8. **`ble`（L4 薄 FFI）**：BLE Central 扫描/连接/GATT 读写/Notify 抽象（macOS CoreBluetooth / Linux BlueZ D-Bus / Windows WinRT 轻适配器），服务智能家居传感器与储能 BMS 近场调试。

---

## 3. 安全与合规红线（不可逾越）

> [!CAUTION]
> 以下两条红线适用于本主轴全部社区包：
>
> 1. **车控诊断红线（ISO 26262 边界）**：`can` 与 `uds` 严格定位于**非安全关键诊断、标定采集、台架仿真与后装监测（OBD-II / UDS 只读与台架测试）**，严禁宣称或用于量产车辆 ISO 26262 ASIL-D/B/C 线控底盘（转向/制动/动力）安全控制；高危刷写/重置服务默认锁定，须显式开启 `allowWriteControls = true`。
> 2. **智能卡与读卡合规红线**：`iso7816` 与 `pcsc` **仅支持标准 ISO 7816-4 合规读写、公开证照/门禁标准协议与合法授权的密钥认证**；**严禁任何绕过访问控制、侧信道攻击、MIFARE Classic 密钥破解（Darkside/Nested）、卡片克隆或未授权复制功能**。

---

## 4. L4 → L3 → L2 → L1 完整分层依赖矩阵

| 层次 | 模块 | 向下依赖 | `@NoGC` / `--bare` | 职责 |
|---|---|---|---|---|
| **L4 硬件薄桥** | `serial`, `pcsc`, `ble`, `socketcan`(可选) | `dynload`, OS C API | 宿主 OS | 仅做最小句柄安全封装，不含协议解析逻辑 |
| **L3 工业协议** | `opcua`, `s7comm`, `power-grid`, `nmea`, `uds`, `iso7816`, `modbus`, `can`, `coap` | `bytes`, `net-pkt`, `tls`, `ws`, `asn1`, `can`, `gm` | 编解码核全 `@NoGC` | 100% Sans-IO 协议状态机 + 有界防溢出校验 |
| **L3 边缘存储/消息** | `tsdb-ring`, `smart-mqtt`, `mqtt`, `mcu-hal` | `smart-socket`, `storage-kit`, `tls` | `tsdb-ring`/`mcu-hal` 过 `--bare` | 毫秒级压缩缓存、可靠消息路由、MCU 寄存器抽象 |
| **L2 传输/安全底座** | `smart-socket`, `tls`, `tlcp`, `ws`, `storage-kit` | `asn1`, `gm`, `rsa`, `bytes`, `lz4` | 宿主 OS | 高并发 TCP/TLS/国密与可靠本地 WAL |
| **L1 纯核算法** | `bytes`, `net-pkt`, `asn1`, `gm`, `erasure` | 0 外部依赖 | 100% `@NoGC` | 位运算、校验和、ASN.1/TLV、国密算法底座 |

---

## 5. 跨主轴双向验证闭环

- **↔ 主轴 2（[Lin-OS / RTOS / VMM](02-lin-os-virtualization.md)）**：`modbus` RTU、`can`、`nmea`、`uds`、`tsdb-ring` 与 `mcu-hal` 全部过 `--bare` + `thumbv7em-none`/`riscv32-none`，直接运行在 `rtos` 工业固件之上；不可信 PLC 采集插件可在 `vmm` 轻虚机内隔离运行。
- **↔ 主轴 1（[微服务与云原生](01-microservices-cloud.md)）**：边缘数据经 `smart-mqtt v0.2` 桥接至云端，落库 `lindb v0.2` 与 `lin-s3` 归档，经 `otel` 上报端到端采控链路指标。
- **↔ 主轴 4（[音视频与 GB28181](04-av-live-rtc.md)）**：工业越限告警毫秒级联动 `iot-media-hub v0.2` 与 `gb28181` 触发摄像头 PTZ 预置位、抓拍关键帧并录像归档至 `lin-s3`。
- **↔ 主轴 6（[Office / BI 与商业报表](06-office-bi-workspace.md)）**：SCADA 班次运行报表、光伏发电日报直接喂入 `report` → 一键导出带样式/公式的 `xlsx v0.2` 与 `pdf-gen v0.2`。

---

## 6. 深化设计卡导航

- 详细竞品三维对比、DIP Trait 契约与验收标准见 → **[工业与能源协议栈设计卡](cards/industrial-protocols-stack.md)**。

[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 3：工业 PLC/SCADA 与能源](../03-industrial-iot-edge.md) | 关联卡：[国标 GB/T 28181 全栈](gb28181-full-stack.md) · [xlsx v0.2 企业级](xlsx-v02-enterprise.md)

# 设计卡：工业与能源协议全栈（`opcua` / `s7comm` / `power-grid` / `nmea` / `uds` / `iso7816` + 现有库深化）

> **状态（`2026-12-29`）：`✅ 既有核心 + 9/9 新建协议与硬件桥本地已达 A（Gates A–C PASS，待 0.22.0 GA 发布）`**
> - **已完成本地升级：** `coap`（`B→A`，`19/19 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`）、`edge-aiot-replay` Showcase（`B→A`，`11/11 ×4`，`EAR1` 归档与回环 Modbus→TsdbRing）；既有 `tsdb-ring`（`S`）、`modbus`（`A`）、`can`（`A`）、`smart-mqtt`（`A`）、`mqtt`（`A`）、`mcu-hal`（`A`）可用。
> - **阶段 A 新建 `9/9` 全部独立验证 PASS：** `iso7816`（Gate A，定义 `CardTransport` DIP）、`opcua`、`s7comm`、`power-grid`、`nmea`、`uds`（Gate B）、`pcsc`（实现 `iso7816.CardTransport`）、`serial`、`ble`（Gate C，均基于 `dynload ^0.1.5`）。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：构建覆盖「离散制造 PLC（Modbus/OPC UA/S7）+ 光储充电力（IEC 104/DLT645/OCPP）+ 航海（NMEA/AIS）+ 车控诊断（CAN/ISO-TP/UDS/OBD-II）+ 合规读卡（ISO 7816/PC/SC）+ 边缘 MQTT Broker」的完整纯 Lin 工业协议家族。
- **LV 层级**：协议核全为 **L2/L3 纯 Lin（编解码 `@NoGC`）**；物理串口/读卡器/蓝牙为 **L4 最小薄绑定**（`serial`、`pcsc`、`ble`）。
- **定级跃迁**：
  - 现有深化：`modbus`(`A→S`)、`can`(`A→S`)、`smart-mqtt`(`A→S`)、`mqtt`(`A→S`)、`coap`(`B→A`)、`mcu-hal`(`A→S`)
  - 阶段 A 新建（已达本地 `A`）：`opcua`/`s7comm`/`power-grid`/`nmea`/`uds`/`iso7816`（**`A` → 目标 `S`**）；`serial`/`pcsc`/`ble`（**`A` → 待实机验证**）

---

## 2. 硬核竞品三维对比表

| 维度 | Lin 工业协议栈（目标） | **open62541 / libmodbus / Snap7 (C/C++)** | **gopcua / goburrow/modbus / EMQX-Nano (Go/C)** | **opcua-rs / tokio-modbus (Rust)** |
|---|---|---|---|---|
| **功能覆盖** | 单一语言统一 Sans-IO 范式覆盖 8 大工业/能源/车控/海洋协议 + 统一边缘 Broker + `@NoGC` MCU 复用 | 单库功能极深，但分散在 8 个不同 C 仓库，ABI/错误模型/内存安全割裂 | 生态丰富，但嵌入式裸机不可用，缺少统一 DBC/NMEA/UDS 栈 | 内存安全强，但编译慢、工业全协议覆盖碎片化 |
| **性能吞吐与延迟** | `@NoGC` 解析器零分配（`modbus` `220 ns/帧`、`tsdb-ring` `30 MB/s` 已实证）；PLC 周期采集抖动 `< 100 us` | C 极速，但畸形帧历史 CVE（栈溢出/越界读）频发 | Go GC 在 100Hz 采控中存在 ms 级尾延迟毛刺 | 性能顶尖，零成本抽象 |
| **体积与内存 RSS** | 边缘数采网关单二进制 **`< 3 MiB`**，RSS **`< 6 MiB`**；MCU 固件片上 RAM `< 16 KiB` | 动态库小但多库组合部署运维重 | Go 单二进制 20–40 MiB，RSS 40–100 MiB | 二进制 4–10 MiB |

---

## 3. 核心必保 vs 诚实克制边界

| 模块 | 核心必保（绝不能少） | 诚实克制边界（含合规红线） |
|---|---|---|
| **`opcua`** | Binary 协议（HEL/ACK/OPN/MSG/CLO）、`Basic256Sha256` 签名加密、`Browse`/`Read`/`Write`/`CreateSubscription`/`Publish`、NodeId/Variant/DataValue | 首期做客户端为主 + 轻量嵌入 Server，不做完整历史访问（HDA）与复杂信息模型 XML 自动代码生成 |
| **`s7comm`** | RFC1006 TPKT + ISO 8073 COTP + S7comm Job/AckData、DB/M/I/Q 批量读写与 CPU 状态、S7-300/400/1200/1500 Put/Get 互通 | 不逆向/破解西门子 S7-1500 私有专有加密认证（加密场景统一走标准 `opcua`） |
| **`power-grid`** | **IEC 60870-5-104**（I/S/U 帧、总召唤 `C_IC_NA_1`、遥测/遥信/遥控单双点）；**DL/T 645-2007**（电表规约读写）；**OCPP / IEC 61850 MMS-lite** | 不做完整变电站保护规约（留后续扩展槽） |
| **`nmea`** | NMEA 0183（GGA/RMC/VTG/HDT/MWV/DBT 校验解析）、NMEA 2000（基于 `can` 29-bit PGN 快包重组）、AIS Type 1/2/3/4/5/18/19/24 船位静态解码 | 不内置海图渲染引擎（S-57/ENC），定位精确为航海传感器与 AIS 报文引擎 |
| **`uds`** | ISO 15765-2（ISO-TP 单/多帧重组流控）、UDS 14229（`0x10`/`0x14`/`0x19`/`0x22`/`0x27`/`0x2E`/`0x3E`）、OBD-II Mode 01/03/09 与 DTC 故障码表 | **红线：严格限定非量产安全诊断与台架采集，绝不宣称 ISO 26262 ASIL-D 量产线控安全；写/刷写/复位服务默认锁定需显式授权** |
| **`iso7816`+`pcsc`** | ISO 7816-4 APDU、ATR 解析、BER-TLV、标准合规 PIV/公开证照与授权密钥通道；`pcsc` 实现 `iso7816.CardTransport` 并经 `dynload ^0.1.5` 封装 WinSCard/libpcsclite | **红线：仅合规标准读写，严禁任何卡片破解、密钥爆破、绕过访问控制或未授权克隆功能** |
| **既有库深化** | `modbus` 补从站(Slave)+TLS；`can` 补 DBC 多路复用+`VAL_`；`smart-mqtt`/`mqtt` 补 **QoS 2 + WAL 持久化 + 桥接**；`coap` 补 **DTLS** | `mcu-hal` 聚焦 STM32F4/ESP32-C3/RP2040 3 款代表芯片做深做透 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L4 (可选物理口): serial (RS-232/485) · pcsc (WinSCard/pcsclite) · ble (GATT)
 ├── L3 协议族: opcua · s7comm · power-grid · nmea · uds · iso7816 · modbus · can · coap · smart-mqtt
 │    ├── L2: smart-socket · tls · tlcp · ws · storage-kit
 │    └── L1: bytes · net-pkt · asn1 · gm · rsa
 └── L3 边缘核: tsdb-ring (@NoGC) · mcu-hal (@NoGC / --bare)
```

### 统一 DIP Trait 契约
- `pub trait ByteTransport`：RS-485 `serial`、TCP `smart-socket`、TLS `tls`、`mcu-hal` UART 全部实现同一字节读写契约，所有协议编解码核零改动跑在 Linux 网关、macOS 调试机与 Cortex-M 裸机上。
- `pub trait CanBus`：`mcu-hal` 硬件 CAN、Linux SocketCAN（L4）与离线回放文件共享同一帧收发接口，驱动 `nmea`（NMEA 2000）与 `uds`（ISO-TP/UDS）。
- `pub trait TelemetrySink`：采集点位统一输出 `(tagId, tsMs, value, quality)`，直插 `tsdb-ring`、`smart-mqtt v0.2` 与 `lindb v0.2`。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 2（[Lin-OS / RTOS / VMM](../02-lin-os-virtualization.md)）**：`modbus`/`can`/`nmea`/`uds`/`tsdb-ring` 全过 `--bare` + `thumbv7em-none`/`riscv32-none`，直接充当 `rtos` 实时载荷。
- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：边缘 `smart-mqtt v0.2` 启用 WAL 断网续传 + 桥接上云至 `lindb v0.2` / `lin-s3`，并用 `otel` 追踪采控延迟。
- **↔ 主轴 4（[音视频与 GB28181](../04-av-live-rtc.md)）**：PLC/逆变器告警点位联动 `gb28181` 摄像头抓拍与预置位转动。
- **↔ 主轴 6（[Office / BI 与报表](../06-office-bi-workspace.md)）**：采集数据经 `report` 定时输出带样式与公式的 `xlsx v0.2` 班次日报和 `pdf-gen v0.2` 合规检测单。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：协议解析核 100% 0 `unsafe`/0 FFI、减法防溢出边界、覆盖 `0..40B` 截断/CRC 篡改/非法长度/超深嵌套畸形包测试；`--opt none/size/speed` + `--race` 全绿；`@NoGC` 协议核全部通过 `--bare` 与 `riscv32-none --bare` `0w`。
- **Gate 5**：`BenchModbusRtuDecode`（`< 300 ns`, `0 allocs`）、`BenchOpcuaBinaryDecode`、`BenchIec104AsduParse`、`BenchAisVdmDecode`、`BenchIsoTpReassemble`。
- **Gate 7（真实第三方模拟器/服务互通）**：
  - `opcua` ↔ Docker `open62541` / `eclipse/milo` 真连完成 `Browse`/`Read`/`Subscription`；
  - `s7comm` ↔ `snap7` server 真实 DB 读写；
  - `power-grid` ↔ IEC 104 模拟器 + OCPP 模拟桩真实 WS 事务；
  - `smart-mqtt v0.2` ↔ `mosquitto_pub`/`mosquitto_sub` 实测 QoS 0/1/2 + `kill -9` WAL 恢复。

```lin
// 开发者接入示例大纲：一条管线统一采集 Modbus + OPC UA + IEC 104 -> TSDB + MQTT + 报表
var gw = try EdgeCollector.New(tsdbRing, smartMqttBridge)
gw.Mount(try opcua.Client.Connect("opc.tcp://plc-line1:4840", secPolicy))
gw.Mount(try s7comm.Client.Connect("10.0.1.20:102", 0, 1))
gw.Mount(try power_grid.Iec104Client.Connect("10.0.2.10:2404"))
try gw.RunPollingLoop(100) // 100ms 确定性周期采控
```

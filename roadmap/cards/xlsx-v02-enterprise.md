[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 6：WPS/Office 与商业报表](../06-office-bi-workspace.md) | 关联卡：[图表/SVG/图标/报表](chart-svg-icons-report.md) · [短板清零与 L1 升级](c-tier-clearance-and-l1-b-upgrade.md)

# 设计卡：`xlsx v0.2` 企业级纯 Lin Excel 引擎（对标 `excelize` / EasyExcel）

> **状态（`2026-12-29`）：`✅ 本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：** `xlsx` 已升级通过 `20/20 ×4`（跨 `native`/`x86_64-linux`/`wasm32-wasi` `0w`），`BenchStreamWriter1000Rows6Cols` 实测 `6.9 ms`（`2.3 MB`）；依赖底座 `zip`（`23/23 ×4`）与 `csv`（`18/18 ×4`）同步达 A/S。
> - **阶段二冲刺 S：** 补充 `openpyxl` / LibreOffice headless 对复杂样式、公式与百万行流式导出（RSS `<= 24 MiB`）的 Gate 7 实测对拍。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **仓库名与定位**：`xlsx`（L3 纯 Lin 电子表格读写引擎），补齐 v0.1 缺失的**样式系统、合并单元格、列宽行高/冻结/筛选、常用公式求值与百万行恒定内存流式读写**，使 Lin 后端服务可直接输出财务/ERP/BI 生产级报表。
- **LV 层级**：L3（文档与办公数据层），100% 纯 Lin（0 `unsafe`、0 FFI，全平台含 `wasm32`/`js-none` 可运行）。
- **定级跃迁**：当前 **`B · 半成品`（2,043L，无样式/无合并/无公式/全内存）** → 目标 **`S · 很强`**。

---

## 2. 硬核竞品三维对比表

| 维度 | `xlsx v0.2`（Lin 目标） | **excelize (Go)** | **EasyExcel (Java)** | **calamine + rust_xlsxwriter (Rust)** |
|---|---|---|---|---|
| **功能覆盖** | 样式(`styles.xml` 字体/填充/边框/对齐/数字日期格式)+`mergeCells`+列宽行高/冻结/筛选+40+ 高频公式求值+内嵌图片/超链接+百万行 `StreamWriter`/`StreamReader`+`dataframe` 直转 | 全生态最全（含透视表/宏透传/图表），企业标杆 | 百万行低内存流式读写真强，依赖 Apache POI 生态 | 读(`calamine`)与写(`rust_xlsxwriter`)分属两库，API 不统一 |
| **性能吞吐与延迟** | 流式写 100 万行 × 10 列目标 **`<= 4.5s`**；流式读 **`>= 250k 行/s`**；ZIP/XML 零回溯单遍扫描 | Go 流式写 100 万行约 5–8s | Java EasyExcel 写 100 万行约 8–15s | Rust 写 100 万行约 3–5s |
| **体积与内存 RSS** | 百万行 `StreamWriter` 峰值 RSS **`<= 24 MiB`**（恒定缓冲）；纯库增量 `< 400 KiB` | 百万行流式写峰值 RSS ~60–120 MiB | JVM 起步 256–512 MiB | 峰值 RSS ~20–40 MiB |

---

## 3. 核心必保 vs 诚实克制边界

| 分类 | 具体清单 |
|---|---|
| **核心必保（`B → S` 必须全部落地）** | ① **完整 `xl/styles.xml` 样式系统**：字体（名/号/粗体/斜体/颜色）、单元格填充（纯色 RGB）、四向边框（Thin/Medium/Dashed/Double）、对齐（水平/垂直/自动换行）、内置与自定义 `numFmt`（日期 `yyyy-mm-dd`、货币 `#,##0.00`、百分比 `0.0%`），带去重池避免样式表膨胀；② **布局与版式**：`mergeCells` 合并区域（读写双向校验防重叠）、自定义列宽/行高、冻结首行/首列（`sheetViews/pane`）、自动筛选（`autoFilter`）、页面打印设置；③ **高频公式求值引擎**：有界安全求值器，支持区间引用（`A1:D10`、`Sheet2!B2`）与 40+ 核心函数（`SUM`/`AVERAGE`/`MIN`/`MAX`/`COUNT`/`COUNTA`/`IF`/`AND`/`OR`/`SUMIF`/`COUNTIF`/`ROUND`/`ABS`/`LEFT`/`RIGHT`/`MID`/`LEN`/`CONCAT`/`VLOOKUP`/`INDEX`/`MATCH`/`IFERROR`），自动防循环引用；④ **百万行恒定内存流式引擎**：基于 `zip v0.2` 流式写入与 ZIP64，提供 `StreamWriter`（行级增量压缩直写磁盘/流）与 `StreamReader`（XML 事件流逐行产出）；⑤ **图片与生态直连**：支持 `xl/drawings` 嵌入 PNG/JPEG（直接嵌入 `chart v0.2` 与 `barcode` 生成图）以及与 `dataframe` / `decimal` 零损互转；⑥ **安全护栏延续**：保留 ZIP 炸弹配额、路径穿越拦截、XXE 拒收与单元格数上限。 |
| **诚实克制** | ① 不支持 VBA 宏（`.xlsm`）执行与加密工作簿破解；② 不做透视表（PivotTable）动态计算引擎与复杂条件格式动画规则；③ 不内置 400+ 冷门函数（未支持函数原样保留公式文本与缓存值，不破坏原表）。 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L3: xlsx v0.2 (DOM Workbook + Styles + Formula Eval + StreamWriter/StreamReader + Drawings)
 ├── L2: dataframe  (可选桥接适配器：DataFrame <-> Sheet 零拷贝类型映射)
 ├── L1: zip v0.2   (新增流式 Deflate Entry Writer + ZIP64 >4GB/65535 条目支持)
 ├── L1: xml        (事件流扫描器 + 安全序列化 + 防 XXE)
 ├── L1: gzip       (有界预算 Deflate 编解码)
 ├── L1: decimal    (财务高精度数值无损格式化，消除 F64 精度漂移)
 └── L1: bytes      (A1 坐标与 UTF-8 零分配缓冲)
```

### 核心 DIP Trait 契约
- `pub trait WriteSink` / `pub trait ReadSource`：流式读写器面向抽象流接口工作，既可直接落本地文件，也可直接写入 `grove.http` 响应流或 `lin-s3` Multipart 分片流，消除大文件内存翻倍。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：业务后台、`lin-bastion` 审计台账、`lin-s3` 计费清单直接调用 `xlsx v0.2` 导出带表头样式、冻结首行与汇总公式的生产报表。
- **↔ 主轴 3（[工业与 IoT](../03-industrial-iot-edge.md)）**：光储充日发电汇总、PLC 告警台账经 `report` 驱动 `xlsx v0.2` 定时生成并归档。
- **↔ 主轴 6 内部闭环**：作为 `report` 商业报表引擎的一等输出后端，嵌入 `chart v0.2` 图表与 `barcode` 二维码，同时验证 `zip v0.2` 流式 Deflate 与 ZIP64。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：0 `unsafe`/0 FFI；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；`native`/`x86_64-linux`/`wasm32-wasi`/`js-none` 全 `0w`；含 ZIP 炸弹、重叠 `mergeCells`、循环公式与 0..40B 截断文件对抗测试。
- **Gate 5（基准与内存门槛）**：`BenchStreamWrite100kRows`（`>= 150k 行/s`，堆内存持平不随行数增长）、`BenchStreamRead100kRows`、`BenchFormulaEval10kCells`。
- **Gate 7（真实第三方互操作）**：
  - 用 Python `openpyxl` / LibreOffice headless 打开 `xlsx v0.2` 生成的带样式、合并单元格、日期货币格式、内嵌图表与 `SUM/VLOOKUP` 公式的工作簿，校验样式/合并/公式计算结果 100% 匹配且零修复警告；
  - 用 `xlsx v0.2` 读取 Excel/LibreOffice 导出的真实复杂中文 `.xlsx` 与 100 万行流式表，校验数据无损且峰值 RSS `<= 24 MiB`。

```lin
// 开发者接入示例大纲：恒定内存流式写财务报表 + 样式 + 公式
var sw = try xlsx.StreamWriter.Open("sales_2026.xlsx")
let hdrStyle = sw.AddStyle(xlsx.Style.Bold().FillHex("#0F172A").FontColor("#FFFFFF").BorderThin())
let moneyStyle = sw.AddStyle(xlsx.Style.NumFmt("#,##0.00").AlignRight())
var sh = try sw.NewSheet("Q4营收")
try sh.SetColWidth(1, 4, 18.0)
try sh.FreezePane(1, 0)
try sh.WriteRowStyled(["订单号", "客户", "日期", "金额(元)"], hdrStyle)
// ... 写入 1,000,000 行 ...
try sh.MergeCells("A1000002", "C1000002")
try sh.WriteFormulaRow(["总计", "", "", "=SUM(D2:D1000001)"], moneyStyle)
try sw.Close()
```

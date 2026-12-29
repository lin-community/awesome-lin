[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md) | 关联设计卡：[xlsx v0.2 企业级](cards/xlsx-v02-enterprise.md) · [图表/SVG/图标/报表](cards/chart-svg-icons-report.md) · [Office/CRDT/流程图](cards/office-docx-pptx-crdt-diagram.md)

# 主轴 6：WPS/Office 办公套件 · 企业级 Excel · BI 图表与图标 · 商业报表 · 多人协同

> **蓝图定位**：这是 Lin 社区**横跨全部 6 大主轴的通用生产力与输出中枢**。无论是主轴 1 的微服务后台与对象存储管理台、主轴 3 的 SCADA 工业报表、主轴 4 的导播台巡检报告，还是独立的开源办公与协同文档（对标 **excelize / EasyExcel / ECharts / JasperReports / OnlyOffice-lite / Excalidraw**），都依赖本主轴提供生产级数据导出、可视化与富文档能力。

> **当前状态（`2026-12-29` · Lin `0.22.0` 预发布周期）：`✅ 核心报表 + 5/5 协同新库本地已达 A（Gates A–B PASS，待 0.22.0 GA 发布）`**
> - **已本地完备（待 `0.22.0` GA 发布）：** `xlsx`（`20/20 ×4`，流式 `6.9 ms/1k×6`）、`chart`（`11/11 ×4`）、`svg`（`3/3 ×4`，XSS/SSRF 加固）、`icons`（`2/2 ×4`，208 个原创 24×24 `.rodata` 图标）、`report`（`3/3 ×4`，4 渲染器）、`pdf`（`17/17 ×4`）、`pdf-gen`（`A`）、`gui-kit`（`7/7 ×4`）、`gui`（`27/27 ×4`）、`pinyin`（`3/3 ×4`）、`i18n`（`3/3 ×4`）、`zip`（`23/23 ×4`，**`7fc8ac8` `js-none 0w` PASS**）、`csv`（`18/18 ×4`）。
> - **阶段 A 新建 `5/5` 全部独立验证 PASS：** `crdt`、`diagram`（严格 L2，定义 `DiagramExporter` DIP，无 `pdf-gen` 依赖）、`ime-core`（Gate A）、`docx`、`pptx`（Gate B，共享 OPC 约定并严格复用 `zip`/`xml`/`image`/`chart`）。
> - **阶段 B 冲刺 S：** LibreOffice/MS Office 对 `xlsx`/`docx`/`pptx` 与百万行流式表 Gate 7 实测、`pdf-gen` CJK 子集化 PDF 体积与预览验证、`gui-kit` 接入主轴 5 真机 GPU 窗口与 `ime-core`。

---

## 1. 现状评估与认领矩阵

| 仓库 | LV | 当前状态（`2026-12-29`） | 非测行数 | 已验证真实能力 | 阶段二 / 开放差距 | 目标档位 |
|---|---|---|---|---|---|---|
| `text-rope` | L1 | **`✅ S`** | `1,335L` | 红黑树 PieceTree + UTF-8 行列索引，大文本编辑扎实 | 需与开放项 `crdt` 对接协作编辑 | **S** |
| `markdown` | L3 | **`✅ S`** | `3,069L` | 完整 GFM AST + 表格/TOC/安全 HTML | 作为轻量文档源格式与 `docx`/`pdf-gen` 互通 | **S** |
| `barcode` | L3 | **`✅ S`** | `6,884L` | QR V1–40 + 10 种 1D 条码全量编解码 | 已嵌入 `report`/`pdf-gen`/`xlsx` 商业单据 | **S** |
| `loom-ui` | L2 | **`✅ A`** | `2,022L` | Lin Cyan 双主题 SSR 组件 + 防 XSS | 持续融合 `icons` + `svg` + `chart` | **S** |
| `pdf-gen` | L3 | **`✅ A`** | `2,320L` | 精确 xref/FlateDecode/表格/图片/嵌 TrueType CJK | 阶段二推进 CJK 字体子集化与跨页续表 Gate 7 校验 | **S** |
| `xlsx` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `2,043L+` | `20/20 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`，流式写 `6.9 ms`（1000×6，2.3 MB） | 阶段二补 LibreOffice/openpyxl 复杂样式/公式与百万行流式 RSS Gate 7 对拍 | **S** |
| `chart` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `2,815L+` | `11/11 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`，SVG/PNG 双后端 | 阶段二补 12+ BI 图型浏览器渲染与标签避碰校验 | **S** |
| `svg` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | 新建纯 Lin | `3/3 ×4`，XML DOM + 路径/变换/渐变光栅 + XSS/SSRF 严格清洗（仅允许 `#id` `href`） | 阶段二对拍更多真实矢量样本 | **S** |
| `icons` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | 新建纯 Lin | `2/2 ×4`，208 个原创 24×24 几何图标（8 类×26）`.rodata` + `IconProvider` DIP | 持续按需扩充业务图标集 | **S** |
| `report` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | 新建纯 Lin | `3/3 ×4`，4 个真实 `ReportRenderer`（XLSX/PDF/XSS 安全 HTML+SVG/Table），HTML `212.5 us` / XLSX `472.0 us` | 阶段二深化分页续表、水印与中文 PDF 子集化联动 | **S** |
| `pdf` | L3 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `4,164L+` | `17/17 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`；已在 `media-pdf-studio` 验证 R4 AES-128-CBC 解密与 `RenderPageRgbaWithOptions` | 阶段二补更多加密 PDF 与复杂字体实样回归 | **S** |
| `gui-kit` | L2 | **`✅ 本地已达 A（待 0.22.0 GA）`** | `2,724L+` | `7/7 ×4`，零依赖 `FontProvider`/`GlyphRasterizer` DIP、UTF-8 换行、`ImeCompositionState`、Mock 窗口/剪贴板 | 阶段二接主轴 5 `wgpu`+`window` 真机 GPU 渲染与系统中文 IME | **S** |
| **协同新库（5 仓）** | L2–L3 | **`✅ 本地已达 A（Gates A–B PASS）`** | 平铺 `src/` | `docx`、`pptx`（复用 `zip`/`xml`/`image`/`chart`）、`crdt`（绑定 `text-rope`）、`diagram`（`DiagramExporter` DIP，无 `pdf-gen` 依赖）、`ime-core` | 阶段 B 补 LibreOffice/MS Office 实开校验与真机 GPU/IME 联调 | **S / A** |

---

## 2. 统一数据 → 可视化 → 商业报表 → 多端导出全链路

```mermaid
flowchart LR
  subgraph Data["数据源层（横跨主轴 1 / 3 / 4）"]
    DB["lindb / postgres / mysql / sqlite"]
    DF["dataframe (Parquet/CSV/GroupBy/Join)"]
    TS["tsdb-ring / prometheus / otel"]
  end

  subgraph Visual["可视化与图形资产层"]
    SVG["svg (L2 矢量DOM/路径/光栅化)"]
    ICONS["icons (L2 200+ 内置矢量图标集)"]
    CHART["chart v0.2 (12+ BI图型 + 碰撞布局)"]
    BAR["barcode (QR/Code128/EAN 单据码)"]
    DIAG["diagram (流程图/拓扑/UML/泳道)"]
  end

  subgraph Report["统一商业报表与文档引擎（L3）"]
    RPT["report (模板绑定/分组小计/分页/水印)"]
    XLSX["xlsx v0.2 (样式/合并/公式/百万行流式)"]
    PDFG["pdf-gen v0.2 (CJK子集化/续表/页眉页脚)"]
    DOCX["docx / pptx (OOXML 读写)"]
  end

  subgraph Surface["消费端（Web / 桌面 / CLI）"]
    WEB["loom-ui + loom (后台大屏/协同编辑器)"]
    DESK["gui-kit v0.2 (吃主轴5 wgpu+window+font+ime-core)"]
    CLI["table + tui (终端报表预览)"]
  end

  DB --> DF
  TS --> DF
  DF --> CHART
  DF --> RPT
  SVG --> ICONS
  SVG --> CHART
  SVG --> DIAG
  CHART --> RPT
  ICONS --> RPT
  BAR --> RPT
  DIAG --> RPT
  RPT --> XLSX
  RPT --> PDFG
  RPT --> DOCX
  RPT --> WEB
  RPT --> DESK
  RPT --> CLI
```

---

## 3. 核心模块群攻坚重点

### 3.1 企业级电子表格 **`xlsx v0.2`（`B → S`）**
- 完整 `xl/styles.xml`（字体、填充、边框、对齐、内置与自定义 `numFmt` 日期/货币/百分比）、`mergeCells`、列宽/行高、冻结窗格、自动筛选、超链接与批注。
- 内置安全公式求值子集（覆盖 `SUM`/`AVERAGE`/`MIN`/`MAX`/`COUNT`/`IF`/`SUMIF`/`ROUND`/`VLOOKUP`/`INDEX`/`MATCH`/`CONCAT` 等 40+ 高频财务与统计函数）。
- **百万行恒定内存 `StreamWriter`**（联动 L1 `zip v0.2` 流式 Deflate 与 ZIP64）+ `dataframe` 零拷贝双向转换，对标 Go `excelize` 与 Java `EasyExcel`。

### 3.2 可视化资产与统一报表 **`svg` + `icons` + `chart v0.2` + `report` + `pdf`/`pdf-gen v0.2`**
- **`svg`（L2 纯 Lin）**：SVG 1.1/Tiny DOM 解析与安全生成（严格防 XSS 剥离 `<script>`/`on*`/`foreignObject`）、路径解析与 `draw2d` 光栅化。
- **`icons`（L2 纯 Lin）**：内置 200+ 零外部依赖商用友好矢量图标，同时输出内联 `<svg>`（`loom-ui`）与 `draw2d` 路径（`gui-kit`）。
- **`chart v0.2`（`B → S`）**：扩充至 **12+ 生产 BI 图型**（堆叠柱/面积、双 Y 轴组合、水平条形、箱线、热力、雷达、K 线、仪表盘、漏斗等），补齐真实文本边界盒避碰与图例自动折行。
- **`report`（L3 纯 Lin）**：声明式商业报表引擎（Header/Detail/GroupBy 小计/Footer/页码/水印/条码/嵌入图表），一稿一键导出 `xlsx v0.2`、`pdf-gen v0.2`、`loom-ui` HTML 与 `table` ASCII。
- **`pdf-gen v0.2` & `pdf v0.2`**：`pdf-gen` 补齐 TrueType 字体表级子集化（CJK PDF 体积从 10MB 压至 `< 150KB`）、自动折行与跨页续表；`pdf` 补齐 R2–R6 加密解密与基于 `draw2d`+`font` 的基础 `RenderPageRgba` 光栅化。

### 3.3 开源办公套件与协同底座 **`docx` + `pptx` + `crdt` + `diagram` + `ime-core`**
- **`docx` / `pptx`（L3 纯 Lin）**：复用 `zip v0.2` + `xml`，实现 Word/PPT 读写与模板填充（合同/公文/自动汇报胶片）。
- **`crdt`（L2 纯 Lin）**：RGA/YATA 文本 CRDT（绑定 `text-rope`）+ LWW-Map/OR-Set + 二进制 Delta 编解码，经 `ws`/`socket-io` 与 `lin-redis` 实现多人无冲突协同。
- **`diagram`（L2 纯 Lin）**：分层 DAG 自动布局、正交连线、泳道与状态机图，输出 `svg`/`draw2d`/`icons` 并定义 `DiagramExporter` DIP（无 `pdf-gen` 依赖）。
- **`ime-core`（L2/L4）**：预编辑组合串状态机 + 候选窗定位协议（对接主轴 5 `window`），让 `gui-kit` 原生可用中文输入法。

---

## 4. L4 → L3 → L2 → L1 完整分层依赖矩阵

| 层次 | 模块 | 向下依赖 | 职责 |
|---|---|---|---|
| **L4 平台出口** | `window`（吃主轴 5 升级）, `wgpu`, `ime-core`(OS 桥) | `dynload`, OS C API | 原生窗口、GPU 渲染、系统中文 IME 与剪贴板 |
| **L3 办公与报表** | `xlsx v0.2`, `report`, `chart v0.2`, `pdf-gen v0.2`, `pdf v0.2`, `docx`, `pptx` | `diagram`, `svg`, `icons`, `dataframe`, `barcode`, `font`, `draw2d`, `image`, `zip v0.2`, `xml`, `expr` | 企业级文档、商业报表、BI 可视化与模板导出 |
| **L2 UI/协同/图形** | `diagram`, `svg`, `icons`, `crdt`, `loom-ui`, `gui-kit v0.2`, `draw2d`, `font`, `text`, `image` | `text-rope`, `bytes`, `xml`, `gzip` | 矢量图形、图标资产、多人协同内核、Web/桌面 UI |
| **L1 纯核底座** | `zip v0.2`(ZIP64/流式), `xml`, `csv v0.2`, `text-rope`, `gzip`, `decimal`, `bytes` | 0 外部依赖 | 流式压缩打包、XML 防 XXE、高精度财务数值、大文本核 |

---

## 5. 跨主轴双向验证闭环

- **→ 反哺全部 5 大主轴**：
  - 给主轴 1（`lin-edge`/`lin-s3`/`lindb`/`lin-bastion`）提供 `loom-ui` + `icons` + `chart v0.2` 统一控制台与 `report` 审计导出；
  - 给主轴 3（工业 SCADA/光储充）提供工艺流程图（`diagram`）与每日班次运行报表（`report` → `xlsx v0.2`）；
  - 给主轴 4（`iot-media-hub`）提供导播台图标/图表与监控巡检报告导出；
- **← 接收主轴 5 反哺（[游戏与 GPU 管线](05-games-3d-creative.md)）**：`gui-kit v0.2` 直接接入主轴 5 的 `wgpu` + `window` + `font` + `text` + `ime-core`，彻底告别纯软离屏与 8×8 点阵字。

---

## 6. 深化设计卡导航

- **[xlsx v0.2 企业级电子表格设计卡](cards/xlsx-v02-enterprise.md)**（`B→S`，对标 `excelize`/EasyExcel）
- **[图表 / SVG / 图标 / 商业报表 / PDF 深化卡](cards/chart-svg-icons-report.md)**（12+ 图型 + 字体子集化 + 加密 PDF）
- **[Office (docx/pptx) + CRDT + 流程图 + IME 设计卡](cards/office-docx-pptx-crdt-diagram.md)**（开源协同办公底座）

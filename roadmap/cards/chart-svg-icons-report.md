[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 6：WPS/Office 与商业报表](../06-office-bi-workspace.md) | 关联卡：[xlsx v0.2 企业级](xlsx-v02-enterprise.md) · [Office/CRDT/流程图](office-docx-pptx-crdt-diagram.md)

# 设计卡：可视化资产与商业报表家族（`chart v0.2` + `svg` + `icons` + `report` + `pdf`/`pdf-gen v0.2`）

> **状态（`2026-12-29`）：`✅ 全家族本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S`**
> - **已验证交付：**
>   - `chart`（`11/11 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`）；
>   - `svg`（新建纯 Lin，`3/3 ×4`，跨 4 目标 `0w`，严格 XSS/SSRF 清洗仅允许 `#id` `href`；解析清洗 `19.7 us`、32×32 光栅 `32.0 us`）；
>   - `icons`（新建纯 Lin，`2/2 ×4`，跨 4 目标 `0w`，208 个原创 24×24 `.rodata` 图标 + `IconProvider` DIP）；
>   - `report`（新建纯 Lin，`3/3 ×4`，跨 4 目标 `0w`，4 个真实 `ReportRenderer`：XLSX/PDF/HTML+SVG/Table，HTML `212.5 us` / XLSX `472.0 us`）；
>   - `pdf`（`17/17 ×4`，已在 `media-pdf-studio` 验证 R4 AES-128-CBC 解密与 `RenderPageRgbaWithOptions`）、`pdf-gen`（`A`）。
> - **阶段二冲刺 S：** `pdf-gen` CJK 字体子集化体积与 Preview/`pdftotext` Gate 7 实测、12+ BI 图型浏览器渲染与标签避碰校验。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：构建 Lin 生态统一的数据可视化、矢量图形、内置图标库、声明式商业报表与生产级 PDF 读写闭环，让所有业务系统无需外置无头浏览器（Puppeteer/Chromium）即可生成 BI 图表、财务单据、中文合同与多端大屏。
- **LV 层级**：`svg`/`icons`（L2 纯 Lin）、`chart v0.2`/`report`/`pdf v0.2`/`pdf-gen v0.2`（L3 纯 Lin）。
- **定级跃迁**：
  - `chart`：**`B`（仅 5 基础图） → `S`**
  - `svg` / `icons` / `report`：**待建 → `A / S`**
  - `pdf-gen`：**`A`（缺字体子集化） → `S`**
  - `pdf`：**`B`（无加密/无光栅） → `A`**

---

## 2. 硬核竞品三维对比表

| 维度 | Lin 报表可视化家族（目标） | **ECharts + Puppeteer (JS)** | **go-echarts / gopdf / maroto (Go)** | **plotters + typst / resvg (Rust)** |
|---|---|---|---|---|
| **功能覆盖** | `chart` 12+ BI 图型（SVG/PNG）+ `svg` 安全解析光栅 + `icons` 200+ 矢量图标 + `report` 一稿多出(`xlsx`/`pdf-gen`/`loom-ui`/`table`) + `pdf-gen` CJK 字体子集化 + `pdf` 加密解析/光栅 | ECharts 图型全生态领先，但服务端出图/PDF 须拉起 300MB+ Chromium | 生态碎片化（图/PDF/Excel/图标各自为政，无统一报表模型） | `typst` 排版优秀、`resvg` 光栅极强，但商业报表/Excel 联动缺失 |
| **性能吞吐与延迟** | 渲染一张 1200×600 PNG BI 图 `< 8ms`；10 页含图表中文字体子集化 PDF `< 25ms` | 启浏览器截图单张 300–1500ms | Go 服务端纯出图 15–40ms | Rust 原生极速 5–15ms |
| **体积与内存 RSS** | 零 Chromium 依赖，服务端增量 **`< 1.2 MiB`**，CJK 子集化 PDF 产物从 10MB 骤降至 **`< 150 KiB`** | Headless Chrome 镜像 **> 600 MiB**，RSS 300MB+ | ~20 MiB 二进制；无子集化时 CJK PDF 动辄 8–15 MiB | 体积小，内存紧 |

---

## 3. 核心必保 vs 诚实克制边界

| 模块 | 核心必保（绝不能少） | 诚实克制边界 |
|---|---|---|
| **`svg`（L2）** | SVG 1.1/Tiny DOM 解析与序列化、严格安全清洗（剥离 `<script>`/`on*`/`javascript:`/`foreignObject` 防 XSS）、完整路径指令（`M/L/H/V/C/S/Q/T/A/Z`）+ 基础几何 + 线性/径向渐变 + `draw2d` 光栅化到 RGBA/PNG | 不支持 SMIL 动画、SVG Filter 复杂滤镜链（`feGaussianBlur` 等）与外部 `<image href="http://...">`（防 SSRF） |
| **`icons`（L2）** | 内置 200+ 商用友好矢量图标（覆盖系统/导航/数据/服务器/安全/工业/音视频/办公 8 大类），同一图标按需输出内联 `<svg>`、SVG Path 数据与 `draw2d` 绘制指令 | 不强绑外部 iconfont `.ttf` 文件，坚持 0 外部资产依赖编译进 `.rodata` |
| **`chart v0.2`（L3）** | 从 5 图扩至 **12+ 生产 BI 图型**：折线/平滑曲线、柱状/堆叠柱、水平条形、面积/堆叠面积、双 Y 轴组合图、散点/气泡、饼/环形图、箱线图、热力图、雷达图、K 线（OHLC）、仪表盘、漏斗图；补齐真实文本边界盒防重叠布局、智能刻度与图例自动折行 | 服务端确定性静态 SVG/PNG 为主，可附带轻量交互元数据（`data-point` 属性供 `loom` 悬停提示），不造 3D WebGL 地球仪 |
| **`report`（L3）** | 声明式报表文档模型（PageHeader/GroupHeader/Detail/GroupFooter/PageFooter/水印/动态页码 `第 N 页 共 M 页`），内嵌 `chart v0.2`、`barcode`、`icons` 与汇总函数（Sum/Avg/Count），一键渲染为 **`xlsx v0.2` / `pdf-gen v0.2` / `loom-ui` HTML / `table` ASCII** | 不做拖拽式可视化报表设计器 GUI（先做强类型 DSL + JSON 模板驱动） |
| **`pdf-gen v0.2`（L3）** | **TrueType 字体表级子集化**（按实际出现码点裁剪 `glyf`/`loca`/`hmtx`/`cmap` 并重算校验和，CJK 体积缩 95%+）、多行自动折行（CJK 标点避头尾）、跨页自动续表与重复表头、页眉页脚与旋转水印 | 不做 LaTeX/Typst 级复杂学术公式排版与 PDF/X 印刷分色 |
| **`pdf v0.2`（L3）** | 补齐 **R2–R6 加密 PDF 解密**（RC4-40/128 + AES-128/256-CBC，基于用户/空密码合法解密）与 **`RenderPageRgba` 基础软件光栅化**（基于 `draw2d`+`font`+`image`，覆盖文本/矢量路径/JPEG&Flate 图片） | 不做密码暴力破解；极复杂 Type3 字体/软遮罩/ICC 色彩空间降级告警而非崩溃 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
L3: report (统一商业报表引擎)
 ├── L3: xlsx v0.2    (带样式/合并/公式 Excel 输出)
 ├── L3: pdf-gen v0.2 (字体子集化/续表 PDF 输出)
 ├── L3: chart v0.2   (12+ BI 图型 SVG/PNG 渲染)
 ├── L3: barcode      (QR/Code128/EAN 单据条码)
 ├── L2: loom-ui      (Web 报表 HTML 渲染)
 ├── L2: svg + icons  (矢量解析光栅 + 200+ 内置图标)
 ├── L2: dataframe    (数据源 GroupBy/排序/聚合)
 ├── L2: draw2d + font + image (光栅化与 TTF 解析)
 └── L1: xml + gzip + decimal + table + bytes
```

### 核心 DIP Trait 契约
- `pub trait ReportRenderer`：`XlsxReportRenderer`、`PdfReportRenderer`、`HtmlReportRenderer`、`TableReportRenderer` 共享同一 `ReportDocument` 输入，确保一份报表代码零改动多端一致输出。
- `pub trait IconProvider`：`icons` 内置图标库与业务自定义 SVG 图标集实现同一检索接口，无缝接入 `loom-ui` 与 `gui-kit`。

---

## 5. 跨主轴互相验证闭环

- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：`lin-edge`/`lin-s3`/`lindb`/`lin-bastion` 控制台接入 `loom-ui` + `icons` + `chart v0.2`；审计与账单报表走 `report` 一键导出。
- **↔ 主轴 3（[工业与 IoT](../03-industrial-iot-edge.md)）**：光储充电站每日功率曲线与班次巡检单全自动产出。
- **↔ 主轴 4（[音视频与 RTC](../04-av-live-rtc.md)）**：导播台码率/丢包/卡顿实时图表与国标巡检报告复用同一引擎。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：全系 0 `unsafe`/0 FFI；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；`native`/`x86_64-linux`/`wasm32-wasi`/`js-none` 全 `0w`；重点审计 `svg` XSS 清洗与 `pdf` 加密/畸形流防 OOM。
- **Gate 5**：`BenchChart12TypesSvgAndPng`、`BenchPdfGenSubsetCjk10Pages`（产物 `< 150 KiB`、耗时 `< 25ms`）、`BenchSvgRasterize256`。
- **Gate 7（真实第三方校验）**：
  - `pdf-gen v0.2` 生成的子集化中文续表 PDF 经 `pdfinfo`/`pdftotext`/macOS Preview 打开，校验中文完整无乱码、文件体积 `< 150 KiB`；
  - `pdf v0.2` 对真实加密 PDF（AES-128/AES-256）解密并 `RenderPageRgba` 导出 PNG 校验非空清晰内容；
  - `chart v0.2` 12 类图 SVG 经浏览器/校验器无 XML 语法错、无标签重叠。

```lin
// 开发者接入示例大纲：一份商业报表同时输出 PDF + Excel + Web HTML
let rpt = report.Report.New("2026 Q4 能源运营月报")
	.WithWatermark("内部机密")
	.AddChart(chart.Spec.ComboBarLine(powerDf))
	.AddTable(report.TableFromDataFrame(detailDf).GroupBy("station").Sum("kwh"))
	.AddBarcode(barcode.QrCode("https://portal.example.com/r/2026q4"))
try rpt.RenderPdfToFile("q4.pdf", cjkFontBytes)    // 自动字体子集化 < 150KB
try rpt.RenderXlsxToFile("q4.xlsx")                // 带样式+合并+汇总公式
let html = try rpt.RenderHtml()                    // loom-ui + 内联 SVG 图表与图标
```

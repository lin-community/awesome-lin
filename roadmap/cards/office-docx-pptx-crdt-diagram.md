[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [主轴 6：WPS/Office 与商业报表](../06-office-bi-workspace.md) | 关联卡：[xlsx v0.2 企业级](xlsx-v02-enterprise.md) · [图表/SVG/图标/报表](chart-svg-icons-report.md)

# 设计卡：开源协同办公与图形工作台（`docx` + `pptx` + `crdt` + `diagram` + `ime-core` + `gui-kit v0.2`）

> **状态（`2026-12-29`）：`✅ gui-kit / gui + 5/5 协同新库全部本地已达 A（Gates A–B PASS，待 0.22.0 GA 发布）`**
> - **已完成本地升级：** `gui-kit`（`B→A`，`7/7 ×4`，跨 `x86_64-linux`/`wasm32-wasi` `0w`，`FontProvider`/`GlyphRasterizer` DIP、UTF-8 换行、`ImeCompositionState`）与 `gui`（`B→A`，`27/27 ×4`，`GpuRenderBackend` DIP、无障碍焦点树）；`text-rope`（`S`）、`zip`（`23/23 ×4`，`js-none 0w` PASS）就绪。
> - **阶段 A 新建 `5/5` 全部独立验证 PASS：** `crdt`、`diagram`（严格 L2，定义 `DiagramExporter` DIP，无 `pdf-gen` 依赖）、`ime-core`（Gate A）、`docx`、`pptx`（Gate B，复用 `zip`/`xml`/`image`/`chart`）。

## 1. 定位、LV 层级与定级跃迁（当前 → 目标）

- **定位**：围绕已达 `S` 档的 `text-rope`（PieceTree），补齐 Word/PPT 文档编解码（`docx`/`pptx`）、多人无冲突实时协同引擎（`crdt`）、流程图/架构图引擎（`diagram`）与中文输入法组合层（`ime-core`），同时让 `gui-kit v0.2` 吃进主轴 5 的真 GPU + OS 窗口管线，奠定开源 WPS/Office 与协同工作台底座。
- **LV 层级**：`crdt`/`diagram`/`ime-core`/`gui-kit v0.2`（L2），`docx`/`pptx`（L3），`ime-core` OS 适配桥（L4）。
- **定级跃迁**：
  - `gui-kit`：**`B`（纯软离屏 + 8×8 点阵字） → `A`**
  - `docx` / `pptx` / `crdt` / `diagram` / `ime-core`：**阶段 A 已达 `A`（待 `0.22.0` GA 统一复验发版）**

---

## 2. 硬核竞品三维对比表

| 维度 | Lin 办公协同栈（目标） | **OnlyOffice / LibreOffice (C++/JS)** | **Yjs / Automerge (JS/Rust)** | **Excalidraw / Mermaid / python-docx** |
|---|---|---|---|---|
| **功能覆盖** | `docx`/`pptx` 读写与模板填充 + `crdt`（RGA 文本+LWW-Map+二进制 Delta）+ `diagram`（DAG/泳道/正交连线）+ `ime-core` 中文输入 + `gui-kit v0.2` GPU 桌面渲染 | 全功能 Office 套件，但代码库千万行级、依赖极重 | CRDT 业界标杆（Yjs 极快、Automerge 语义全） | `python-docx` 仅服务端生成；Excalidraw 仅前端画板 |
| **性能吞吐与延迟** | `crdt` + `text-rope` 10 万次并发编辑合并 `< 30ms`；`docx` 模板渲染 `< 10ms`；`gui-kit v0.2` GPU 60fps 稳帧 | LibreOffice 启动 2–5s、大文档卡顿 | Yjs JS ~15ms/10万编辑；Automerge Rust ~25ms | 浏览器 Canvas 60fps |
| **体积与内存 RSS** | 协同文档服务端单二进制 `< 4 MiB`；桌面编辑器客户端 `< 8 MiB`（对比 Electron 150MB+） | LibreOffice 安装包 > 600 MiB；OnlyOffice Docker > 2 GiB | 前端 bundle + Node 服务 50–100 MiB | Electron/Web 桌面端 RSS 200–500 MiB |

---

## 3. 核心必保 vs 诚实克制边界

| 模块 | 核心必保（绝不能少） | 诚实克制边界 |
|---|---|---|
| **`docx`（L3）** | OOXML `word/document.xml` + `styles.xml` + `numbering.xml` 读写：段落/标题/粗斜下划线/颜色/列表/表格（含合并）/内嵌图片/页眉页脚/占位符模板填充（`{{name}}` 合同与公文批量生成），防 ZIP 炸弹与 XXE | 不做 Word 复杂排版引擎（修订痕迹 TrackChanges、数学公式 OMML、宏 `.docm` 原样透传不求值） |
| **`pptx`（L3）** | OOXML `ppt/slides/slide*.xml` 读写：母版布局、文本框/字体颜色、基础几何形状、表格、内嵌图片/图表（`chart v0.2` PNG）、备注页与自动化汇报 PPT 模板填充 | 不做复杂 PPT 3D 转场动画与 SmartArt 渲染引擎 |
| **`crdt`（L2）** | **文本序列 CRDT（RGA/YATA 精简版）**直接绑定 `text-rope` + **LWW-Register / LWW-Map / OR-Set** + 向量时钟 + 紧凑二进制增量 Delta 编解码 + 快照压缩（GC 墓碑）；**强数学保证：任意乱序/重复/分区合并满足强最终一致性（SEC）** | 首期不做富文本跨块树移动（Tree Move CRDT）与端到端加密协同密钥树（MLS） |
| **`diagram`（L2）** | 有向图/分层 DAG 自动布局（Sugiyama 精简算法）、节点端口、正交避让连线、泳道/分组容器、状态机与架构拓扑图；输出 `svg` / `draw2d` / `icons` 并定义 `DiagramExporter` DIP（无 `pdf-gen` 依赖） | 不替代 Visio/Figma 全量矢量布尔运算与百万节点超大图可视化 |
| **`ime-core`（L2/L4）** | 纯 Lin 组合串状态机（`CompositionStart`/`Update(preedit, cursor)`/`Commit`/`Cancel`）+ 光标候选窗坐标协议；L4 接入主轴 5 `window`（macOS NSTextInputClient / Win32 IMM32 / Linux IBus），打通中文/日文拼音输入 | 不自研本地拼音词库与输入法引擎，复用宿主 OS 原生输入法 |
| **`gui-kit v0.2`（L2）** | 保留离屏 `SoftwareSurface` 供 headless/WASM/测试，新增 **`GpuSurface` 后端对接主轴 5 `wgpu` + `window`**，并将 8×8 点阵字替换为 **`font` TrueType + `text` GlyphAtlas 中文排版 + `ime-core`** | 聚焦工作台/编辑器/监控台常用控件（停靠面板/树/虚拟表/富文本/画布），不做完整浏览器 CSS 盒模型引擎 |

---

## 4. L4 → L3 → L2 → L1 向下依赖树与 DIP Trait 契约

```text
Application: lin-workspace (协同文档 + 表格 + 流程图 桌面/Web双端工作台)
 ├── L3: docx · pptx · xlsx v0.2 · markdown
 ├── L2: diagram · crdt (RGA/LWW-Map/OR-Set) ←→ L1: text-rope (PieceTree)
 ├── L2: gui-kit v0.2 + loom-ui + svg + icons + font + text + draw2d
 ├── L2: ws / socket-io + lin-redis (多人协同 Delta 实时广播)
 ├── L1: zip v0.2 + xml + gzip + bytes
 └── L4 (吃主轴5出口): wgpu + window + ime-core (原生窗口/GPU/中文IME/剪贴板)
```

### 核心 DIP Trait 契约
- `pub trait RenderBackend`：`SoftwareSurface`（headless/WASM/CI 像素哈希验证）与 `WgpuSurface`（桌面 60fps 硬件渲染）共享同一 `gui-kit` 绘制命令流。
- `pub trait CrdtTransport`：`ws`/`socket-io`、`lin-link`（P2P 弱网）与内存模拟通道共享同一 Delta 同步接口，方便离线编辑与重连自动合并。

---

## 5. 跨主轴互相验证闭环

- **← 接收主轴 5（[游戏与 GPU 管线](../05-games-3d-creative.md)）反哺**：直接验证窗口事件、TrueType 字形纹理图集与中文 IME，让 Lin 桌面 GUI 具备真实生产力。
- **↔ 主轴 1（[微服务与云原生](../01-microservices-cloud.md)）**：多人协同房间通过 `ws` 广播 `crdt` Delta、经 `lin-redis` 跨节点同步、定期快照持久化到 `lin-s3` 与 `lindb`。
- **↔ 主轴 3（[工业与 IoT](../03-industrial-iot-edge.md)）**：`diagram` 直接渲染工厂 SCADA 工艺拓扑与配电单线图；`docx`/`pptx` 自动生成验收报告与月度胶片。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

- **Gate 1–4**：纯核 0 `unsafe`/0 FFI；`lin fmt --check`；`--opt none/size/speed` + `--race` 全绿；`crdt` 必须通过**随机属性测试（10,000 次乱序/丢包/重复/分区合并后全部副本文本与 Map 状态 100% 字节相等）**。
- **Gate 5**：`BenchCrdtApply10kOps`（`< 15ms`）、`BenchDocxTemplateFill`（`< 5ms`）、`BenchDiagramLayout200Nodes`（`< 10ms`）。
- **Gate 7（真实第三方互操作）**：
  - `docx`/`pptx` 产物由 LibreOffice / Microsoft Office / python-docx / python-pptx 零警告打开并验证段落、中文、表格合并、内嵌图表完整；
  - `gui-kit v0.2` 在真实桌面窗口以 60fps 渲染 TrueType 中文文档并完成真实中文 IME 拼写上屏与复制粘贴；
  - 3 端并发客户端经 `ws` 协同编辑同一 `crdt` 文档，断网编辑后重连收敛至完全一致内容。

```lin
// 开发者接入示例大纲：多人协同文档 + 一键导出 Word
var doc = crdt.TextDoc.New(peerId: 1u64)
let delta1 = doc.InsertAt(0, "2026 年度架构评审纪要\n")
try wsRoom.Broadcast(delta1.EncodeBytes())
// 接收远端乱序增量，零冲突收敛
try doc.ApplyRemoteDelta(remoteDeltaBytes)
// 一键渲染为标准 .docx 公文
var w = docx.Document.New().AddHeading(1, "架构评审纪要").AddParagraph(doc.Text())
try w.WriteToFile("review_2026.docx")
```

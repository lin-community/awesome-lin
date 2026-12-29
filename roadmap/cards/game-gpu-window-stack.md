[← 返回总蓝图](../../ROADMAP.zh-CN.md) · [English](../../ROADMAP.md) | [← 返回主轴 5](../05-games-3d-creative.md)

# 设计卡：`wgpu` + `window` + `miniaudio` + `render3d` / `physics2d/3d` / `tilemap` / `godot`（GPU 窗口反哺大动脉）

> **状态（`2026-12-29`）：`✅ L4 FFI 7/7 清零与基础核本地已达 A（待 0.22.0 GA 发布）` · `🚧 阶段二冲刺 S（真机 GPU / 上游动态库）`**
> - **已验证交付：**
>   - `gfx-ffi`：`22/22 ×4`（76 项 Vulkan 1.3 引用 + RAII 延迟父子销毁），跨 `x86_64-linux`/`x86_64-windows` `0w`；
>   - `window`：`11/11 ×4`（Clipboard/IME/FileDrop/ScaleFactor + 新增 16 符号 Wayland 客户端并平滑回退 X11），`ConvertRgbaToBgra720p` `467.4 us`（`7.35 GB/s`）；
>   - `raylib`（`19/19 ×4`，273 符号，待 `dynload 0.1.5` 发布）、`sdl3`（`20/20 ×4`，169 符号，待 `dynload 0.1.5` 发布）、`dialogs`（`17/17 ×4`，tinyfd + tray + 零 DLL 回退）、`godot`（`21/21 ×4`，17 个 Godot 4 类 + `extension_api.json` 代码生成）；
>   - `tilemap`（`12/12 ×4`）、`gui-kit`（`7/7 ×4`）、`gui`（`27/27 ×4`）、`media-pdf-studio`（`9/9 ×4`）本地达 A。
> - **阶段二诚实差距：** 以上 L4 FFI 当前通过无头 `Mock*` 与严格 `clang -O2 -Wall -Wextra -Werror` 原生 C ABI shim 验证，尚未挂载真实上游 Vulkan/Metal GPU、Raylib、SDL3、Godot 4、Wayland/Win32 动态库与 `miniaudio` 实时声卡；`raylib` 的 `DrawTexturePro`/`DrawModelEx`（>8 个浮点寄存器溢出）待上游编译器修复后复验。

## 1. 定位、LV 层级与演进定级

- **覆盖仓库**：
  - `window`（`L4 FFI`）、`wgpu`（`L4 FFI`）、`miniaudio`（`L4 FFI`）、`godot`（`L4 FFI`）：`B → S`
  - `render3d`（`L2`，`12,023L`）、`physics2d`（`L2`，`3,033L`）、`physics3d`（`L2`，`4,662L`）、`gltf`（`L2`，`4,296L`）：`A → S`
  - `tilemap`（`L3`，`988L`）：`B → A`
  - 5 大游戏 Showcase（`jump-quest`, `neon-survivor-2d`, `stage3d-sandbox`, `voxel-craft`, `media-pdf-studio`）：`B → A/S`
- **一句话定位**：打通「**OS 原生窗口 (`window`) + 真硬件 GPU (`wgpu`) + 实时低延迟音频 (`miniaudio`) + 物理关节/地图/热更**」的完整实时图形栈，既让 Lin 游戏真机 60/120 FPS 丝滑运行，更直接作为底层渲染与交互大动脉**反哺主轴 4（桌面/移动媒体播放器）与主轴 6（`gui-kit` / 开源 WPS 桌面办公）**！

---

## 2. 硬核竞品三维对比表

| 对比维度 | Bevy (Rust) | Macroquad / Raylib (Rust/C) | egui + eframe (Rust) | Lin GPU/窗口/游戏栈目标 |
| :--- | :--- | :--- | :--- | :--- |
| **功能覆盖** | 全能 3D ECS + PBR + wgpu（编译慢/体积重） | 极简 2D/3D 跨端游戏开发 | 跨端 GPU 即时 UI 桌面壳 | **双栈融合**：ECS + PBR (`render3d` 软/硬双后端) + 2D/3D 物理含 Joints/CCD + Tiled TMX+zlib + 实时 `miniaudio` + 统一 `GfxSurface` 同时支撑游戏、YUV 视频播放器与桌面 Office UI |
| **性能吞吐 / 延迟** | 120 FPS 硬件渲染，全量编译 `>20s` | 120 FPS，编译 `~2–4s` | 60/120 FPS，输入延迟 `<8 ms` | **真机 `wgpu` 1080p 60–120 FPS**；10,000 个 2D Sprite 批绘制 `<1.5 ms/frame`；`miniaudio` 回调零 GC 抖动 `<10 ms`；增量编译 `<1.5s` |
| **体积与内存 RSS** | Release 二进制 `35–80 MB` / RSS `120+ MiB` | `3–10 MB` / RSS `25–50 MiB` | `10–20 MB` / RSS `40–80 MiB` | 单游戏/桌面应用二进制 **`3–8 MB`**（链接系统 Metal/Vulkan/wgpu-native）；空窗口 Idle RSS **`<25 MiB`** |

---

## 3. 核心必保 vs 诚实克制边界

### 核心必保（绝不能少）
1. **`window` 生产级桌面窗口能力（反哺主轴 4 & 6 的关键）**：
   - 原生窗口创建/缩放/全屏/无边框/HiDPI 缩放比 (`scaleFactor`)；
   - 完整键鼠/滚轮/游戏手柄事件 + **原生系统剪贴板读写** + **原生 IME 组合输入事件（Preedit/Commit/光标定位，主轴 6 中文办公绝对刚需！）** + 文件拖拽。
2. **`wgpu` 真硬件渲染闭环 + 统一 `GfxSurface` DIP Trait**：
   - 完整 Surface/SwapChain 生命周期（含窗口 Resize 重建与设备丢失恢复）；
   - 内置 3 条开箱即用 GPU 渲染管线：
     - **2D UI / Sprite 批渲染管线**（Instanced Quad + 圆角矩形 + 纹理图集 + 裁剪框，直接服务 `gui-kit`、`gui` 与 2D 游戏）；
     - **YUV420p / NV12 视频着色器管线**（三平面纹理直传 GPU 色彩转换，直接服务主轴 4 播放器与 `lin-bastion` 远控画面，CPU 占用下降 >70%！）；
     - **3D PBR + 阴影贴图管线**（将 `render3d` 现有 `webgpu_wire` 真正接入 `wgpu` 设备执行，同时保留 `SoftwareSurface` 供无头 CI 像素确定性回归！）。
3. **`miniaudio` 无锁实时音频闭环**：
   - 封装无锁环形缓冲，直接拉取 `audio-mixer` 与 `media-player` 的 PCM 样本，保证主轴 4 音画同步主时钟误差 `<=10 ms` 与主轴 5 游戏音效零爆音。
4. **物理、地图与脚本热更补齐**：
   - `physics2d` 补齐 `Revolute`/`Distance`/`Prismatic` Joints + 2D 扫掠 CCD；
   - `physics3d` 补齐 `Hinge`/`BallSocket`/`Fixed` Joints + 胶囊体角色控制器；
   - `tilemap` (`B → A`) 补齐 TMX XML、base64 + `gzip`/`zlib`/`zstd-pure` 压缩图层、等距/无限分块；
   - 跑通 `--hot-update` 动态重载游戏逻辑（ECS 状态零丢失）与 `godot` GDExtension 动态库注入验证。

### 诚实克制边界
- **不做** Unreal/Unity 级自带庞大可视化 3D 关卡编辑器 IDE 与光线追踪全局光照（RTGI）。
- **移动端 GPU 渲染** 通过 `ios-bridge` (Metal Layer) / `android-bridge` (ANativeWindow Vulkan) / `ohos-bridge` (XComponent) 透传原生句柄给 `wgpu`，不在各平台重复写 3 套着色器后端。

---

## 4. `L4 → L3 → L2 → L1` 向下依赖树与 DIP Trait 契约

```text
L4: 5大游戏 Showcase / 桌面播放器(主轴4) / 桌面 Office(主轴6) / godot 插件
 ├─ L4 (硬件薄层): window / wgpu / miniaudio / dialogs / dynload
 ├─ L3: tilemap / anim / input / replay
 ├─ L2: media-player / render3d / gltf / physics2d / physics3d / draw2d / gui-kit / font / text / audio-mixer / image / audio / mp3
 └─ L1: vecmath / linalg / ecs / pathfinding / xml / gzip / lz4 / zstd-pure
```

### 核心跨主轴反哺 DIP Trait 契约

```lin
pub trait GfxSurface {
    pub fun Size(self) -> struct(I64, I64)
    pub fun ScaleFactor(self) -> F32
    pub fun Submit2dCommands(var self, cmds: Slice[DrawCmd]) -> Unit ! GfxError
    pub fun UploadRgbaTexture(var self, id: U32, w: I64, h: I64, rgba: Slice[U8]) -> Unit ! GfxError
    pub fun UploadYuv420pTexture(var self, id: U32, w: I64, h: I64, y: Slice[U8], u: Slice[U8], v: Slice[U8]) -> Unit ! GfxError
    pub fun Present(var self) -> Unit ! GfxError
}
```

---

## 5. 跨主轴互相验证闭环（主轴 5 成为生态图形心脏）

- **反哺主轴 4（音视频/直播）**：`media-player` + `iot-media-hub` 桌面端直接调用 `GfxSurface.UploadYuv420pTexture` + `miniaudio` 输出硬件加速画面与声音，实现真机可看可听的酷狗/VLC 级播放器。
- **反哺主轴 6（Office/BI）**：`gui-kit`（`B→S`）与 `gui` 挂载 `WgpuSurface` + `window` 原生 IME 组合输入 + `font`/`text` 字形图集，支撑桌面版电子表格/文档/流程图编辑器真机 60 FPS 流畅编辑。
- **反哺主轴 1（远控/运维）**：`lin-bastion` 桌面远控台直接享用 GPU 加速帧绘制与低延迟键鼠抓取。
- **反向借力主轴 1**：5 大游戏 Showcase 资源包与 `--hot-update` 热更补丁托管在 `lin-s3` + `lin-edge` CDN。

---

## 6. 生产级 Gate 1–7 验收标准与开发者接入示例大纲

1. **双模式验收（CI 无头 + 真机 GPU）**：
   - 无头 CI：`SoftwareSurface` 跑全量 `none`/`size`/`speed`/`--race` 差分测试、`physics2d/3d` 关节与 CCD 确定性回归、`tilemap` 真实 Tiled 导出压缩 `.tmx` 加载测试；
   - 真机 GPU（Gate 7）：在 macOS (Metal via `wgpu`) / Linux (Vulkan via `wgpu`) 实跑窗口创建、HiDPI 缩放、中文 IME 输入回调、`10,000` Sprite 60+ FPS 压测、`YUV420p` GPU 渲染帧率、`miniaudio` 实时播放无爆音，以及 `neon-survivor-2d` `--hot-update` 不停服热更验证。
2. **开发者接入大纲**：
   - 创建 `window.Open(cfg)` → 绑定 `wgpu.CreateSurface(win)` → 主循环拉取 `win.PollEvents()`（含 IME/手柄）→ 步进 `ecs`/`physics` → `gfx.Submit2dCommands(...)` + `render3d.Render(gfx)` → `gfx.Present()`。

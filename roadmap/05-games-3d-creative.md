[← 返回总蓝图](../ROADMAP.zh-CN.md) · [English](../ROADMAP.md)

# 主轴 5：游戏引擎 · 3D/物理 · GPU 与跨端创作（反哺窗口与渲染大动脉）

> **核心架构使命**：主轴 5 不仅是「用 Lin 写 2D/3D 游戏」，更肩负全生态最关键的底层反哺任务——**把 `window`（OS 原生窗口/事件/IME）+ `wgpu`（真实硬件 GPU 渲染）+ `miniaudio`（实时低延迟音频输出）+ `font`/`text`（TrueType + 复杂排版）打穿成一套生产级跨端图形与交互底座，直接反哺主轴 4（三端媒体播放器）与主轴 6（桌面 WPS/Office 与 `gui-kit`）！**

> **当前状态（`2026-12-29` · Lin `0.22.0` 预发布周期）：`✅ L4 FFI 7/7 与基础库本地已达 A` · `🚧 阶段二冲刺 S（真机 GPU / 上游二进制实测）`**
> - **L4 FFI `7/7` 已清零（离线 Mock + 严格 `clang -O2 -Wall -Wextra -Werror` 原生 C ABI shim 验证，跨 `x86_64-linux`/`x86_64-windows` `0w`）：** `gfx-ffi`（`22/22 ×4`，76 项 Vulkan 1.3 引用）、`window`（`11/11 ×4`，新增 16 符号 Wayland 客户端并平滑回退 X11）、`raylib`（`19/19 ×4`，273 符号，待 `dynload 0.1.5` 发布）、`sdl3`（`20/20 ×4`，169 符号，待 `dynload 0.1.5` 发布）、`dialogs`（`17/17 ×4`，tinyfd + tray + 零 DLL 回退）、`godot`（`21/21 ×4`，17 个 Godot 4 类 + `extension_api.json` 代码生成）、`ffmpeg`（`10/10 ×4`，`C→A`）。
> - **L2/L3 与 Showcase 本地达 A：** `gui-kit`（`7/7 ×4`）、`gui`（`27/27 ×4`）、`tilemap`（`12/12 ×4`）、`media-pdf-studio`（`9/9 ×4`，R4 AES-128 解密 + `gui.SoftwareSurface` 预览）；其余 Showcase 已全部达阶段一 A 档。
> - **阶段二冲刺 S（诚实差距）：** 在真实 GPU/Metal/Vulkan/Raylib/SDL3/Godot 4/Wayland/Win32 宿主上跑通实机窗口与 `wgpu` + `miniaudio` 声画闭环；待上游编译器修复后收尾 `raylib` 中超过 8 个浮点寄存器的 ABI 边界（`DrawTexturePro`/`DrawModelEx`）。

---

## 1. 现状诊断与阶段二重点

| 类别 | 当前状态（`2026-12-29`） | 真实强项 | 阶段二 `A → S` 重点 |
| :--- | :---: | :--- | :--- |
| **纯 Lin 图形/物理核** | **`✅ S / A`** | `draw2d`(S)、`render3d`(A, 12kL PBR+阴影+BVH+骨骼)、`gltf`(A)、`physics2d/3d`(A)、`ecs`(A)、`font`(A)、`text`(A)、`audio-mixer`(A)、`tilemap`(`12/12 ×4` 本地达 A)、`gui-kit`/`gui`(本地达 A) | 补通用关节约束（Joints）、2D CCD 与 BiDi 复杂脚本塑形；验证 `render3d` 直连 `wgpu` 硬件驱动 |
| **原生硬件绑定层 (L4 FFI)** | **`✅ 本地 7/7 A · 🚧 阶段二实机`** | `gfx-ffi`/`window`(+Wayland)/`raylib`/`sdl3`/`dialogs`/`godot`/`ffmpeg` 全部通过 `Mock*` 与严格原生 C ABI shim 四档测试 | 接入真实上游 Vulkan/Metal GPU、Raylib、SDL3、Godot 4、FFmpeg、`miniaudio`；发布 `dynload 0.1.5` 以解除 `raylib`/`sdl3` 发布前置 |
| **游戏与多媒体 Showcase** | **`✅ 本地达 A · 🚧 阶段二实机`** | `jump-quest`、`neon-survivor-2d`、`stage3d-sandbox`、`voxel-craft`、`media-pdf-studio`（`9/9 ×4`）本地验证通过 | 阶段二跑通真机 60/120 FPS GPU 渲染、音频混音、手柄/高 DPI 实测与 `--hot-update` 脚本热更闭环 |

---

## 2. 架构核心：GPU + OS 窗口 + 音频反哺三主轴总图

```mermaid
flowchart TD
    subgraph HostLayer["L4 原生硬件与平台层 (主轴 5 扛起打穿)"]
        Win["window (macOS/Win/Linux 原生窗口 · HiDPI · 键鼠/手柄 · 剪贴板 · IME 组合输入)"]
        Gpu["wgpu (真实 Vulkan/Metal/DX12/WebGPU 硬件渲染 · SwapChain · 2D/3D/YUV 着色器)"]
        Aud["miniaudio (低延迟硬件音频输出 · 无锁环形缓冲对接 audio-mixer)"]
        Mob["ios-bridge / android-bridge / ohos-bridge (Metal/Vulkan/XComponent Surface 注入)"]
    end

    subgraph EngineCore["L2/L3 共享图形与物理引擎核"]
        R3D["render3d (软渲染 + wgpu 硬件双后端) + gltf + physics2d/3d (补 Joints/CCD)"]
        TextGfx["draw2d + font (TTF/OTF/SDF) + text (Atlas/BiDi/换行) + tilemap (TMX+zlib)"]
        Game["ecs + anim + input + replay + pathfinding + --hot-update 热更"]
    end

    subgraph Consumers["三大主轴直接受益"]
        C5["主轴 5: 5 大真可玩 2D/3D 游戏 + godot GDExtension 插件"]
        C4["主轴 4: 酷狗/VLC 级桌面与移动端播放器 (YUV GPU 着色器 + miniaudio 硬同步)"]
        C6["主轴 6: gui-kit / gui 升级真 GPU 窗口 + IME + 矢量字体 → 开源 WPS/Office"]
    end

    Win --> Gpu
    Win --> Mob
    Gpu --> R3D
    Gpu --> TextGfx
    Aud --> Game
    R3D --> C5
    TextGfx --> C5
    Game --> C5
    Win --> C4
    Gpu --> C4
    Aud --> C4
    Win --> C6
    Gpu --> C6
    TextGfx --> C6
```

---

## 3. 五大技术升级清单

1. **统一图形渲染后端 Trait (`GfxBackend`)**：
   - 将 `render3d`、`gui-kit`、`gui`、`media-player` 共用的画面输出统一抽象为 `GfxSurface`（支持 `SoftwareSurface` 无头确定性测试 与 `WgpuSurface` 真机 60/120 FPS 硬件渲染一键切换），彻底解决「无头单测好写，真机跑不动 GPU」的割裂。
2. **`window` + `wgpu` + `miniaudio` 生产闭环（含 IME & 剪贴板）**：
   - `window` 补齐高 DPI 缩放因子、系统剪贴板读写、原生 IME 组合框回调（Preedit/Commit 事件）与文件拖拽；
   - `wgpu` 补齐 SwapChain 重建、纹理上传（支持 RGBA8 与 YUV420p 三平面直传供主轴 4 硬解码/软解码渲染）、2D Instanced Quad + MSDF 字体管线（供主轴 6 `gui-kit`）；
   - `miniaudio` 暴露无锁音频回调环，直接拉取 `audio-mixer` 与 `media-player` 的 PCM 帧。
3. **游戏核心引擎补齐（`physics2d`/`physics3d` + `tilemap` + `godot`）**：
   - `physics2d` 补齐 `DistanceJoint` / `RevoluteJoint` / `PrismaticJoint` 与 2D 扫掠 CCD；
   - `physics3d` 补齐 `BallSocket` / `Hinge` / `Fixed` 关节与基础胶囊体角色控制器；
   - `tilemap` 从 `B→A`：补齐 TMX XML 解析、base64 + `gzip`/`zlib`/`zstd-pure` 压缩图层、等距与无限分块地图；
   - `godot`（GDExtension FFI）验证纯 Lin 脚本逻辑以动态库注入 Godot 4 场景树。
4. **`--hot-update` 游戏逻辑热更实战**：
   - 依托 Lin 工具链热更能力（基于 Lin 官方热更新机制），让游戏关卡脚本、AI 状态机、数值配置与 UI 布局在不重启进程、不丢 ECS 实体状态的前提下毫秒级热更新；静态资源通过主轴 1 `lin-s3` + `lin-edge` CDN 分发并做 SHA-256 签名校验。
5. **5 大真可玩 Showcase 升维（告别演示壳）**：
   - **`jump-quest`**（2D 平台动作）：接入 `tilemap` TMX 关卡 + `physics2d` 平台碰撞 + `miniaudio` 音效 + `replay` 录像回放；
   - **`neon-survivor-2d`**（割草弹幕）：`ecs` 万级实体 + `wgpu` 批渲染 120 FPS + `--hot-update` 技能/波次热更；
   - **`stage3d-sandbox`**（3D PBR 场景）：`gltf` 骨骼动画 + `render3d` `wgpu` 硬件 PBR + `physics3d` 刚体关节互动；
   - **`voxel-craft`**（体素沙盒）：Chunk 网格异步生成 + 贪心网格合并 + 持久化存档（复用 `storage-kit` + `lz4`）；
   - **`media-pdf-studio`**（桌面多媒体/PDF 创作台）：同时验证主轴 5 GPU 窗口 + 主轴 4 媒体解码 + 主轴 6 `pdf`/`gui-kit` 融合。

---

## 4. 详细设计卡直达

- 核心技术设计卡：[game-gpu-window-stack.md](cards/game-gpu-window-stack.md)（对标 Bevy / Macroquad / Raylib / egui 的三维指标对比、`GfxSurface` DIP 契约与跨主轴反哺验收标准）。

---

## 5. L4 → L3 → L2 → L1 分层依赖矩阵

| LV 层级 | 核心库与系统 | 向下依赖（严格单向） |
| :---: | :--- | :--- |
| **L4（硬件绑定与 Showcase）** | `window`, `wgpu`, `gfx-ffi`, `miniaudio`, `openal`, `glfw`, `sdl3`, `raylib`, `godot`, `dialogs`, 5 大游戏 Showcase | `render3d`, `physics2d`, `physics3d`, `draw2d`, `gui-kit`, `gui`, `audio-mixer`, `ecs`, `tilemap`, `anim`, `input`, `replay`, `dynload` |
| **L3（游戏玩法与关卡系统）** | `tilemap`, `anim`, `input`, `replay` | `gltf`, `image`, `audio`, `mp3`, `xml`, `gzip`/`zstd-pure`, `vecmath` |
| **L2（渲染/物理/音视频/桥接核）** | `render3d`, `gltf`, `physics2d`, `physics3d`, `draw2d`, `font`, `text`, `gui-kit`, `gui`, `media-player`, `image`, `audio`, `mp3`, `audio-mixer`, `rudp`, `ios-bridge`, `android-bridge`, `ohos-bridge` | `vecmath`, `linalg`, `ecs`, `pathfinding`, `bytes`, `encoding`, `lz4`/`gzip`, `storage-kit` |
| **L1（零依赖数学与基础）** | `vecmath`, `linalg`, `ecs`, `pathfinding`, `bytes`, `encoding`, `xml`, `lz4`, `gzip`, `zstd-pure`, `bridge-core` | 仅 `std` / `core` |

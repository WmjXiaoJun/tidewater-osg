# 开源范围、来源与第三方声明 / Scope, provenance and third-party notices

本仓库（GitHub `WmjXiaoJun/tidewater-osg`）只包含 **Tidewater 场景的 osgVerse/OpenGL 复刻部分**：
移植应用代码（`osgverse/applications/tidewater_demo`）、GLSL 着色器（`osgverse/assets/shaders/tidewater`）、
构建/截图/对拍/资产转换工具（`tools/`）与文档/效果图/视频（`docs/`、`README*.md`、`TIDEWATER_FIDELITY_PLAN.md`）。

不包含：

- **上游参考项目** `dgreenheck/tidewater` 的源码与素材（`reference/`）——MIT，见
  <https://github.com/dgreenheck/tidewater>；本复刻的布局、参数、着色算法、资产格式与验收基准均来自该项目。
- **运行资产**（`osgverse/applications/tidewater_demo/assets/`，约 125 MiB（压缩包约 76 MB）：音频/鲸鱼/道具/村落贴图/云形状/keyart）
  与运行时生成缓存（`gen_cache/`）。它们由上游 MIT/CC0 素材转换或派生而来；复现方法见 README「运行资产」。
- **osgVerse / OpenSceneGraph 引擎本体**；复刻代码以 `osgverse/` 子目录下的 overlay 形式提供。

## 上游 Tidewater（参考项目）

- 仓库：<https://github.com/dgreenheck/tidewater> — MIT License, Copyright (c) 2026 DRG Software Solutions LLC
- 场景布局、地形/海面/天空/植被/村落/礁石/角色/船的生成算法与参数、面板结构、音频事件、对拍机位与验收基准
  均移植/改写自上游 TypeScript + WGSL 实现；移植报告见 `docs/fidelity/`。
- 上游素材授权（见上游 `LICENSE` / `CREDITS.md`）：代码 MIT；音频为 Freesound CC0；扫描道具为 Poly Haven CC0；
  角色为 Microsoft Rocketbox（MIT）；字体为 OFL/Apache；云形状 `baseShape64.bin` 为上游烘焙（MIT）。

## osgVerse

- 仓库：<https://gitee.com/XiaoXiaowj/osgverse>（上游：<https://github.com/openscenegraph/osgVerse>）
  — MIT License, Copyright (c) 2023-2025 Wang Rui
- 本复刻运行在 osgVerse 的桌面应用框架上；本仓库不重复分发引擎代码。

## OpenSceneGraph

- <https://github.com/openscenegraph/OpenSceneGraph> — OSGPL（OpenSceneGraph Public License，LGPL 风格）
- 构建依赖；本仓库不分发 OSG 源码/二进制。

## 本仓库新增内容

- 移植代码、GLSL 着色器、工具链、中文面板、文档、效果图与视频：MIT License（见 `LICENSE`），
  Copyright (c) 2026 XiaoJun (WmjXiaoJun)。
- 若需再分发运行资产或上游素材，请同时遵守上游 Tidewater 的 `LICENSE`、`CREDITS.md` 与各项素材许可。

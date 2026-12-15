# Tidewater · osgVerse 复刻版

> 把 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，用 **C++17 + OpenSceneGraph + osgVerse** 复刻成原生桌面程序。
>
> 范围：**M0–M2**（参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互）；**不做 M3 游戏层**（钓鱼循环、交易/商店、存档、背包、小地图等）。

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## 效果图

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **村落与栈道** — 14 张烘焙贴图、7 个村落 chunk、77 栋/段建筑与门廊/屋顶/招牌；棕榈、芭蕉、龟背竹、蕨与草甸 | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **栈桥与浅滩** — 折射/SSR/Snell 窗、逐像素海床、back-reef 海草草甸、湿沙与浪花 |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **俯瞰海湾** — 地形/山体/森林/canopy 代理、海湾礁石、潮汐与水体吸收 | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **棕榈林** — 231 棵棕榈 + 292 棵幼棕榈、14 叶冠 + 远 LOD、alpha-cutout 阴影、风摆 |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **低太阳/黄金时刻** — 17.6h 基准机位、bench EV 校准、长阴影与暖光 | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **水线** — 半分辨折射源、近平面水体、泡沫/浪脊与水下/水上过渡 |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **水下** — Snell 窗、水下雾/吸收、礁石与海床、鱼群 62 群/1996 尾 | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **夜景** — 102 个局部灯（81 窗 + 6 船 + 15 灯）、月光、手电、夜间曝光 |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **船与尾迹** — 船体 PBR/玻璃/航灯、WakeSim 尾迹/曝气、追尾相机 | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App 外壳** — keyart 启动页、HUD、F1 控制表、拍照模式、中文设置面板 |

**对比图（左：参考 / 右：复刻）**：

![cmp-beach](docs/fidelity/media/screenshots/cmp-beach.jpg)

![cmp-village](docs/fidelity/media/screenshots/cmp-village.jpg)

**Wave 12 前后对比（上参考 / 中 Wave 11 / 下 Wave 12）**：

![cmp-beach-shore](docs/fidelity/media/screenshots/cmp-beach-shore.jpg)

![cmp-village-hill](docs/fidelity/media/screenshots/cmp-village-hill.jpg)

![cmp-tlow-sun](docs/fidelity/media/screenshots/cmp-tlow-sun.jpg)

## 视频

- [船尾迹 + 追尾相机（6 s，1280×720，60 fps）](docs/fidelity/media/boat_wake_6s.mp4)
- [栈道→沙滩步行（5 s，1280×720，60 fps）](docs/fidelity/media/beach_walk_5s.mp4)

> 视频由 `TW_SEQ` 逐帧序列（`tools/shot.ps1`）在最终 exe 上录制、ffmpeg 编码；画面为默认 `renderScale 0.8 + TAA + FFT/3 + OMP passive + vsync off`。

## 对拍与验收（M0–M2）

参考静帧来自上游 Tidewater 的真实 WebGPU 抓帧（23 个参考机位 + 夜景/水下，`tools/ref_capture/`），复刻端用确定性 `--shot`（固定 `dt=1/60`、warm-up 120 帧、capture frame 120、`T0=0.26`）在 **2560×1267** 下逐像素对拍（RMSE / SSIM / 均值差 / 直方图 L1）。

**20 个验收机位（最终 exe，Wave 11，详见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md)）**：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **19.61 / 0.8066** | pier | **28.92 / 0.5036** |
| village | **31.58 / 0.4484** | aerial | **27.68 / 0.4196** |
| palms | **32.81 / 0.6476** | sunGlitter | 37.44 / 0.4564 |
| tLowSun | **27.87 / 0.5508** | sunFlare | 53.20 / 0.8266 |
| waterline | **45.87 / 0.6279** | swashAbove | **31.17 / 0.5414** |
| swashFilm | **15.09 / 0.7930** | sunset | 12.09 / 0.8373 |
| sunsetWest | 31.62 / 0.7077 | boatHelm | **30.31 / 0.5263** |
| boatFish | **60.24 / 0.3642** | under | **35.60 / 0.5124** |
| night-beach | **35.12 / 0.6435** | night-pier | 36.88 / 0.4670 |
| night-village | **16.40 / 0.6376** | night-aerial | 14.00 / 0.5418 |

- **20/20 机位容差内、0 超阈值回归**（最终 exe 08:38:55；相对 Wave 11）：**11/20 明显改善** —— beach 22.43→**19.61**（−2.82）、swashAbove 34.20→**31.17**（−3.03）、swashFilm 17.50→**15.09**（−2.41）、boatFish 62.62→**60.24**（−2.38）、boatHelm 31.87→**30.31**（−1.57）、night-beach 36.79→**35.12**（−1.67）、village 32.77→**31.58**（−1.19）、aerial 28.80→**27.68**（−1.12）、tLowSun 28.83→**27.87**（−0.96）、palms 33.58→**32.81**（−0.77）、waterline 46.30→**45.87**（SSIM +0.0124）；pier/under/night-village 微改善；sunsetWest SSIM **0.7175→0.7077（−0.0098，边界内）**、night-pier 0.4767→0.4670（−0.0097）、sunset 0.8379→0.8373（−0.0006）、night-aerial 0.5426→0.5418（−0.0008）为容差内小幅回落（低太阳/夜间湿膜，已加 `twWetDim` 衰减：sunsetWest RMSE 32.12→31.62、sunset SSIM 0.8329→0.8373）。
- **37/37 系统断言 PASS**：fish 62 群/1996 尾 + `fish_check` 逐字节 PASS、audio 35/35 事件 + 16 voices + 9 loops、birds 33、rocks 366、debris 768、pebbles 278、props 14、village maps 14/14、colliders 120/74、shadow cascades 4096/2048/2048²、hill shadow、local lights 102、TAA 链、Reef 1,944,815 verts、Ocean rings 791 等。
- **功能闭环**：board（walk→deck→helm→chase→leave→jump→swim→ashore→board）、drive（1.9–2.1 m/s、jump/swim、splash、尾迹）、MKEY/LKEY/TKEY/PANELKEY、HUD/`E Board boat` 提示、F1 控制表、拍照模式、shell 启动页。
- **确定性**：960×540 默认两次运行逐字节一致 `C0A09F3A…586777`（Wave 12 海岸线/植被改动后；`TW_SHORE_OFF`/`TW_OCEAN_OFF`/`TW_NOBRK`/`TW_CANOPYPROXY=0` 均可 A/B 复现不同结果）；`TW_FFT_EVERY=1/2`、`TW_VSYNC=1`、`TW_EV_BENCH=0` 不改变静帧；`TW_TAA=0`、`TW_RENDERSCALE=1`、`TW_TAAU=1`、`TW_BLOOMLEVELS=7` 按预期改变且无异常。
- **性能（2560，默认 vsync off；122 帧 avg / 末尾 EMA；Wave 12 最终 exe）**：beach 63.59/95.21、pier 62.73/96.79、village 61.98/97.85、palms 65.44/105.32、sunFlare 58.61/110.27、sunset 64.45/98.42、sunsetWest 60.46/93.43、boatHelm 62.69/99.75、swashFilm 67.78/107.89、under 60.09/100.53、night-beach 58.92/91.10、night-pier 58.76/87.44、night-village 58.73/89.83、waterline 57.85/94.97、sunGlitter 57.89/85.42、boatFish 57.25/86.52、swashAbove 57.29/85.50、aerial 53.07/74.03、tLowSun 52.58/75.33、night-aerial 49.05/67.89。**矩阵单次 avg≥60 为 9/20**（热态复测 beach 65.5 / sunFlare 67.2 / night-beach 66.7 → 约 11–12/20）；**20/20 机位 steady EMA ≥67.9 fps**。Wave 12 新增树冠代理 646k tris（仅 shadow pass）/广场/海岸管线使多数机位 −1~−3 avg（与 Wave 11 同量级）。`TW_VSYNC=1` 本机受 present 等待限制约 46 avg。
- 参考噪声地板约 0.7 RMSE（上游自身重抓的抖动）；逐像素不是 bit-exact 目标（WebGPU→GL）。

## 主要特性

### 渲染与后处理
- 后处理链：beauty（AO/体积光/水下/热浪/薄膜）→ 9 级 bloom → 曝光计量 → AirHaze/云透射率 → LensDroplets → LensFlare.js → MotionBlur → ACES/色调映射 → FXAA/TAA → 最终输出；`renderScale 0.8 + TAA` 默认，`TW_TAAU=1` 真 TAAU（2048 内部 + Lanczos 上采样）可选；`TW_COPYSCALE` 控制折射源分辨率（默认 0.5，对应参考 `RefractionPass scale 0.5`）；`TW_SHORE_OFF`（默认 2.7：shore 浪序相位 + breakers + water query，对齐参考 bench t=1000 的浪序）/`TW_OCEAN_OFF`（默认 0：FFT/SeaDetail）分开校准；`TW_NOBRK`/`TW_P8_FOAM`/`TW_CANOPYPROXY` A/B。
- 天空/云：参考 `SkyProClouds` 的 Perlin-Worley 64³ 云形状 + 天气场 + 3D 云 march（`tw_gen_cloud.h`）、云影、SH9 环境光、GroundBounce、512² 山影、3 级 4096/2048/2048² 级联阴影 + 4 级接触阴影 blob。
- 低太阳/逆光曝光校准（bench EV，`TW_EV_BENCH=0` 可关）；`TW_EV` 叠加。

### 海面与水体
- FFT 海面（3 级联、每 3 帧更新）、参考吸收系数 `(0.42, 0.075, 0.035)`、`sandK=0.71`（参考等效）、in-scatter/backscatter/SSS、折射/SSR/Snell 窗/水面厚度/岸边泡沫、WakeSim 尾迹与曝气、拍岸浪脊、湿沙/潮线。
- 海床：terrain 逐像素海床（沙/海草叶纹/珊瑚碎石/礁坪/湿沙）、back-reef 海草草甸 patch（pier 前景）、366 岩石 + 768 杂物 + PebbleField。
- **海岸线（Wave 12，用户标注两框）**：`ocean.vert` 按参考 `WaterSurface.js:198-223` 用 smooth max（薄水膜贴沙、不再沉入沙下）→ 冲流湿膜 30px→110px 连续镜面 + 底缘 foam 线；shore 浪序对齐后白浪带全宽并落到参考 640–680 行；`drain` 20%→5%、rill 25→15% 去掉干沙放射纹；低太阳/夜间加 `twWetDim` 衰减湿膜镜面（`TW_SHORE_OFF/TW_OCEAN_OFF/TW_NOBRK/TW_P8_FOAM` 可 A/B）；waterline 机位特例（2cm 贴水面：两 offset 归 0 + 眼睛重放到局部水面 +6mm）。beach 水带分区 45.17→34.67、湿膜 30→110px。

### 地形/沙面/岩石/杂物
- 程序化地形/山体/沙滩（`tw_gen_terrain.h`）、沙纹法线/湿沙/潮线、366 岩石（stack/shore/talus/outcrop/bay-end/seabed）、768 杂物（浮木/椰子/壳/海草/礁石）、PebbleField、Props 14 个扫描道具、湿岩、鲸鱼 slick。

### 植被
- 棕榈 231 + 幼棕榈 292（17 行非均匀树干环 + 9 边、基部根瘤/叶鞘、每株 6 颗椰果、14 叶 + alpha-cutout 阴影 + 远 LOD 70 tiles；叶隙抗锯齿修正让 95 片羽状小叶在评审距离可见）、蕨 44,551、阔叶热带植物（芭蕉/龟背竹/海芋/蝎尾蕉/鹤望兰）、canopy 18,331 株/5 变体 + **8 叶团小椭球/株阴影代理（646,808 tris，仅 shadow pass；`TW_CANOPYPROXY=0`）+ 远冠 80–180 m +10% 填充**；山坡从「黑斑+软团块」变「树干+分叶树冠+林下斑驳阴影」（village −1.19、tLowSun −1.18、aerial −1.54）。

### 村落与建筑
- 7 chunks / 127,185 verts / 75,073 tris / 14 张 PBR 贴图（`bake_village_maps.mjs` 用参考的 WGSL TextureBaker 烘焙）；**VDA1 vdata trailer 让 107,121 个顶点用上参考的真实 WOOD/HARD 调色板数据**；屋顶檐口锈带/肋法线、逐板漆面色差/clapboard 缝、玻璃/窗帘、Joe's Fish 摊横板墙/深色木；**Wave 12 深化**：檐/廊顶局部遮蔽（门廊 0.42→0.32）、奶油墙提亮（0.71→0.76）、水箱圆柱特判、招牌零梯度采样（0.66→0.81）、Joe 摊 counter 0.21→0.134、**补回参考广场**（茅草市场摊 462 tris/1 draw、彩漆长椅×2、灯柱、木桶×2、围栏；+~3.1k tris）；碰撞 120 boxes / 74 cylinders。

### 系统与氛围
- 夜景/月相/星空/窗灯/船灯/路灯/手电（102 局部灯）、鱼群 18 种/62 群/1996 尾（参考逐字节 bake + prepass 修复）、鸟 33（含落栖/返航/ShadowBlobs）、鲸鱼（breach/尾击/slick/换气 4 资产 7.3 MiB）、螃蟹、海龟/水母等生活层。
- 音频：35 事件 / 16 voices / 9 loops / 3 层环境（surf/wind/gulls）+ 水下闷响（Win32 `waveOut` 3 路混音，参考音频 CC0 转码）。
- App 外壳：keyart 启动页/加载条、HUD、F1 控制表（960 无截断，`H 设置面板`）、拍照模式、**全中文设置面板**（9 页中文 tab + 图标、139 控件；每页 `弹出/关闭`、每个分组 `关闭/弹出`、顶栏 `关闭`/× 收起为 232×46 迷你条 `画质设置 [弹出]`、H 键切换；560 px 宽，960/2560 无截断；`TW_PANELSHOT`/`TW_PANELACT`/`TW_PANELLIST` 可证据化）。
- 玩家：walk/sprint/crouch/jump/swim/dive、上船/掌舵/离船/跳海/上岸、船 1st/3rd 相机、尾迹、碰撞、脚本化测试（`TW_BOARD_TEST`/`TW_DRIVE_TEST`/`TW_MKEYTEST`/`TW_LKEYTEST`）。

## 快速开始

### 环境

- Windows 10/11 x64（Win32 `waveOut`、GDI+ 面板、DPI 感知、DPI 缩放为 Windows-only 实践；Linux 未验证）
- Visual Studio 2022/2026（MSVC 14.4x/14.5x，实测 VS 18 / 14.51；旧 MinGW-w64 UCRT + Ninja 也可）
- CMake ≥ 3.10、Node.js ≥ 22、ffmpeg（音频/并排图；默认探测 `C:\Program Files\nodejs\ffmpeg.exe`，`FFMPEG` 覆盖）
- OpenSceneGraph 3.6.5（本机 `build/sdk` + `osgPlugins-3.6.5`）与一个可构建桌面配置的 osgVerse 工作树
- 真 GPU（参考抓帧与移植渲染都需要；远程桌面/无 GPU 会失败）

本仓库是 **复刻部分**（overlay）：把 `osgverse/` 下的两个目录放进一个 osgVerse 工作树即可构建；完整可构建工作树（含 osgVerse 引擎）见 gitee 分支 `tidewater-osg`。

```powershell
# 方式 A：直接克隆完整 fork（含 osgVerse 引擎 + 复刻）
git clone -b tidewater-osg https://gitee.com/XiaoXiaowj/osgverse.git tidewater-osg
cd tidewater-osg

# 方式 B：把本仓库 overlay 到已有的 osgVerse 工作树（osgverse/ 与 tools/、docs/ 放工作树根）
```

配置一次（见 `osgverse/applications/tidewater_demo/README.md` 的 Building；`OSG_ROOT` 换成你的 OSG 安装）：

```powershell
cmake -S osgverse -B build/verse -G "Visual Studio 18 2026" -A x64 `
      -DCMAKE_INSTALL_PREFIX="$PWD/build/verse/sdk" -DOSG_ROOT="$PWD/build/sdk" `
      -DVERSE_BUILD_WITH_QT=OFF -DVERSE_BUILD_WITH_CUDA=OFF
powershell -NoProfile -ExecutionPolicy Bypass -File tools/build.ps1
# BUILD OK exe=... build\verse\bin\osgVerse_Tidewater.exe
```

`tools/build.ps1` 会同步 `osgverse/assets/shaders/tidewater/*` 到 `build/verse/shaders/tidewater/` 并构建 `osgVerse_Tidewater`；`-SyncOnly` 只同步 shader。

### 运行资产（不入库）

运行资产约 **125 MiB**（音频 54 MiB、村落贴图 32.5 MiB、道具 29.1 MiB、鲸鱼 7.3 MiB、云形状 1 MiB、keyart 0.8 MiB；GitHub Release 压缩包约 76 MB）由上游 Tidewater（MIT/CC0）素材转换而来，不随仓库分发。**两种获取方式**：

1. **从 GitHub Release 下载** `tidewater-assets-v0.1.0.zip`（<https://github.com/WmjXiaoJun/tidewater-osg/releases>），解压到 `osgverse/applications/tidewater_demo/assets/`。
2. **从上游重新生成**（需要网络与 Node）：

```powershell
git clone https://github.com/dgreenheck/tidewater reference   # MIT；需要 reference/public 与 reference/src
cd reference; npm install; cd ..        # bake_village_maps.mjs 需要 reference/node_modules/webgpu
node tools/assets/convert_audio.mjs
node tools/assets/convert_audio_events.mjs
node tools/assets/extract_cloudshape.mjs       # reference/public/clouds/baseShape64.bin → cloudshape64.raw
node tools/assets/make_whale_assets.mjs
node tools/assets/repack_props.mjs
node tools/assets/ui_keyart.mjs
node tools/assets/bake_village_maps.mjs        # 14 张村落 PBR 贴图（参考 TextureBaker，Node Dawn WebGPU）
```

细节见 `osgverse/applications/tidewater_demo/assets/MANIFEST.md` 与 `tools/README.md`；其余几何/纹理由 C++ 生成器运行时构建到 `gen_cache/`（首次启动较慢，之后走缓存）。

### 运行

```powershell
$env:TW_ASSET_DIR = "$PWD/osgverse/applications/tidewater_demo/assets"
.\build\verse\bin\osgVerse_Tidewater.exe
# 交互启动脚本：.\run_tidewater.ps1（会设置 TW_ASSET_DIR 等）
```

### 截图 / 对拍 / 验收

```powershell
# 确定性静帧（2560×1267，默认机位与 TOD）
powershell -NoProfile -ExecutionPolicy Bypass -File tools/shot.ps1 -Out tmp/review/beach -Res 2560x1267 -View beach
# 与参考静帧对比（左参考/右复刻 + RMSE/SSIM）
node tools/ref_capture/compare.mjs --view beach --ref tmp/refstills/ref-beach.bgra --port tmp/review/beach.bmp_0.bmp --out tmp/review/cmp-beach.png
# 内置 QA 证据：docs/fidelity/m2/acceptance.md（20 机位矩阵 / fps / 37 断言 / 回退开关 / 功能 CSV）
```

参考静帧抓取（Chrome headless + WebGPU）与全部机位见 `tools/ref_capture/README.md`。

### 操作

| 按键 | 动作 | 按键 | 动作 |
|---|---|---|---|
| `W A S D` | 移动 | `Mouse` | 视角（点击捕获） |
| `Shift` | 冲刺 / 船加速 | `Space` | 跳跃 / 上浮 |
| `C` | 下蹲 / 下潜 | `F` | 自由相机 |
| `E` | 交互（上船/掌舵/上岸） | `V` | 船相机（1st/3rd） |
| `L` | 手电 | `T` | 暂停时间 |
| `M` | 静音 | `+/-` / `0` | 时间流速 / 重置 |
| `H` | 设置面板（中文） | `P` | 拍照模式（隐藏界面） |
| `F1` / `?` | 控制表 | `Esc` | 关闭控制表 / 退出拍照 / 释放鼠标 |

## 仓库结构

```
README.md / README.en.md        中文/英文总览（本文件）
LICENSE / NOTICE.md             MIT + 来源/第三方声明
TIDEWATER_FIDELITY_PLAN.md      M0–M2  fidelity 计划与任务状态
docs/fidelity/                  各工作包报告、QA 验收（m2/acceptance.md §0–§16）、媒体（docs/fidelity/media/）
osgverse/applications/tidewater_demo/   移植应用（tidewater_main.cpp + *.inc + gen/ 生成器 + tools/*_check.cpp）
osgverse/assets/shaders/tidewater/      61 个 GLSL 着色器（ocean/terrain/reef/palm/village/post/...）
tools/                          build.ps1、shot.ps1、assets/（资产转换）、ref_capture/（参考抓帧+对比）、opensource/（打包）
```

## 开源范围

- **GitHub 开源仓库（仅复刻部分）**：<https://github.com/WmjXiaoJun/tidewater-osg> —— 代码/着色器/工具/文档/效果图/视频；不含上游 `reference/`、运行资产、osgVerse/OSG 引擎。
- **完整工作树（含 osgVerse 引擎 + 构建环境）**：gitee `osgverse` 分支 `tidewater-osg`（<https://gitee.com/XiaoXiaowj/osgverse/tree/tidewater-osg>）。
- 参考项目：<https://github.com/dgreenheck/tidewater>（MIT）。

## 许可与致谢

- 本复刻代码/文档：MIT（`LICENSE`）。
- 上游 [Tidewater](https://github.com/dgreenheck/tidewater)（MIT, © 2026 DRG Software Solutions LLC）：场景、算法、数据、面板、验收基准；音频（Freesound CC0）、Poly Haven CC0 扫描道具、Rocketbox 角色（MIT）、OFL/Apache 字体等见上游 `CREDITS.md`。
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse)（MIT, © 2023-2025 Wang Rui）与 [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph)（OSGPL）。
- 详见 `NOTICE.md`。

## 已知限制 / 路线图

- **60 fps 口径**：20/20 机位稳态 EMA ≥68 fps；含 120 帧 warm-up 的 avg 在重负载机位（night-aerial/tLowSun/aerial 等）低于 60；`TW_VSYNC=1` 受本机 present 等待限制约 46 avg。
- **近似项**：TAAU 默认 0（`TW_TAAU=1` 可选）；GTAO 为 beauty 内手写 horizon AO；AirHaze 为屏幕空间 + 云透射率；MotionBlur 无 velocity buffer；无 3D 云体积渲染（用参考云形状/天气场 march）。
- **画面残余**：waterline 为复刻 split 视图（参考是水面之上视角，Wave12 45.87/0.6279）；aerial 深水 G/B 仍偏暗（27.68/0.4196，bed 63% / in-scatter 37%）；tLowSun ΔG −8.4；sunFlare +27R；低太阳/夜间湿膜略亮（sunsetWest SSIM −0.0098 / night-pier −0.0097，边界内）；水带 630–650 行仍比参考亮 +20–30R、湿膜比参考亮 ~+10R、栈桥/桩影 SSR 反射弱、底缘 foam 线偏细；Joe 摊招牌对比度与 NPC 人物（M3 角色）为既有；山坡森林仍是散点布局（参考 `hasVillage=true` 重烘未做）。
- **M3 不做**：钓鱼循环、交易/商店、存档、背包、小地图、角色完整动画。
- **面板**：仍 9 页/139 控件（未对齐参考 6 页/47），但已全中文并支持每页/每组弹出与关闭。
- 最新整包验收：`docs/fidelity/m2/acceptance.md` §17（Wave 12：11/20 改善、20/20 容差内、37/37 断言、面板/F1 通过；§17.1 低太阳湿膜衰减补丁），最终 exe **08:38:55 / 3,362,304 B / sha256 `55F3C828…1303110`**。
- **平台**：Windows-only 实践；Linux/macOS 未验证。

更细的缺口与风险（QA R1–R8）见 `docs/fidelity/m2/acceptance.md` §8/§15/§16。

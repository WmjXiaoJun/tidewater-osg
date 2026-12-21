# Tidewater · osgVerse 复刻版

> 用 **C++17 + OpenSceneGraph + osgVerse** 复刻 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，作为原生桌面程序运行。
>
> 范围 **M0–M2**：参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互。**不做 M3 游戏层**（钓鱼/交易/存档/背包/小地图），**不做 NPC 摊主**。

**当前交付：Wave 16**（2026-12-20，见下方「最新进展」）
最终 exe **15:35:35 / 3,435,008 B / sha256 `1CA9F6FB…90A4F64B`** · QA §21：20 机位 **0 回归 / 3 改善（aerial、night-beach、night-village）/ 17 容差内**。**2026-12-21 已同步上游 master `7dec046a`**（新 exe `17:28:35 / 3,437,568 B / 865237AB…`，20 机位复测一致）。

| | |
|---|---|
| **gitee（唯一维护分支 `tidewater`，默认）** | <https://gitee.com/XiaoXiaowj/osgverse> — 完整 fork 工作树（根目录与上游同构）+ 中文 README / 效果图 / 宣传片 / 工具 |
| **GitHub（仅复刻 overlay + 文档/媒体）** | <https://github.com/WmjXiaoJun/tidewater-osg> — Release 提供运行资产 zip |
| **上游 osgVerse** | 基线 master `7dec046a`（2026-12-21 拉取）；PR #36（Wave 14）已合并；复刻在 `applications/game_tidewater/`，Wave 16/17 新 PR 见 ` pulls ` |
| **验收 / 报告** | [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) §0–§21；[`docs/fidelity/README.md`](docs/fidelity/README.md) |

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## 效果图

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **村落与栈道** — 14 张烘焙 PBR 贴图、7 个村落 chunk、门廊/屋顶/招牌；棕榈、芭蕉、龟背竹、蕨与草甸 | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **栈桥与浅滩** — 折射/SSR/Snell 窗、逐像素海床、back-reef 海草草甸、湿沙与浪花 |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **俯瞰海湾** — 地形/山体/森林/canopy 地毯、海湾礁石、潮汐与水体吸收 | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **棕榈林** — 233 棵棕榈 + 268 棵幼棕榈、14 叶冠 + 远 LOD、alpha-cutout 阴影、风摆 |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **低太阳/黄金时刻** — 17.6h 基准机位、bench EV 校准、长阴影与暖光 | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **水线** — 半分辨折射源、近平面水体、泡沫/浪脊与水下/水上过渡 |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **水下** — Snell 窗、水下雾/吸收、礁石与海床、鱼群 62 群/1996 尾 | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **夜景** — 105 个局部灯、栈道灯暖光池、拱门灯笼/窗光、月光、手电、夜间曝光 |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **船与尾迹** — 船体 PBR/玻璃/航灯、WakeSim 尾迹/曝气、追尾相机 | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App 外壳** — keyart 启动页（中文提示+键位条）、HUD、全中文 F1 控制表、拍照模式 |
| ![panel](docs/fidelity/media/screenshots/12-panel-cn.jpg) **中文设置面板** — 10 页/167 控件：显示、操作手感、配置文件（保存/恢复默认，`tidewater_settings.ini` 自动持久化） | ![fs](docs/fidelity/media/screenshots/16-fullscreen-start.jpg) **全屏 2560×1440 启动页** — F11 / Alt+Enter 即时切换全屏↔窗口；~99 fps 全屏游玩 |

**精选对比（上/左：参考；下/右：当前）**：

![cmp-beach](docs/fidelity/media/screenshots/cmp-beach.jpg)
![cmp-village](docs/fidelity/media/screenshots/cmp-village.jpg)
![cmp-tlow-sun](docs/fidelity/media/screenshots/cmp-tlow-sun.jpg)

**Wave 15 三行对比（上：参考；中：Wave 14；下：Wave 15）**：

![cmp15-night-sky](docs/fidelity/media/screenshots/cmp15-night-sky.jpg)
![cmp15-aerial-forest](docs/fidelity/media/screenshots/cmp15-aerial-forest.jpg)
![cmp15-night-joe](docs/fidelity/media/screenshots/cmp15-night-joe.jpg)

**Wave 16 三行对比（上：参考；中：Wave 15；下：Wave 16）**：

![cmp16-night-sky](docs/fidelity/media/screenshots/cmp16-night-sky.jpg)
![cmp16-night-joe](docs/fidelity/media/screenshots/cmp16-night-joe.jpg)
![cmp16-aerial-forest](docs/fidelity/media/screenshots/cmp16-aerial-forest.jpg)
![cmp16-palms-hill](docs/fidelity/media/screenshots/cmp16-palms-hill.jpg)
![cmp16-beach-band](docs/fidelity/media/screenshots/cmp16-beach-band.jpg)
![cmp16-night-beach](docs/fidelity/media/screenshots/cmp16-night-beach.jpg)

更多对比图（Wave 12–16）与全尺寸效果图在 [`docs/fidelity/media/screenshots/`](docs/fidelity/media/screenshots/)。

## 视频

[![promo](docs/fidelity/media/promo/poster.jpg)](docs/fidelity/media/promo/tidewater_promo_1080p60.mp4)

- **宣传片：[`tidewater_promo_1080p60.mp4`](docs/fidelity/media/promo/tidewater_promo_1080p60.mp4)（64.4 s，1920×1080，60 fps，立体声）** — 用 **C++17 + OpenSceneGraph + osgVerse** 实时渲染的 Tidewater 复刻版画面逐帧录制：第一人称漫步、俯瞰海湾、驾船尾迹、跃入浅海、珊瑚礁鱼群、黄金时刻、落日、夜色村落、村落/棕榈、全中文控制表、实时设置面板、HUD 与拍照模式、**OSG C++ 技术卡**与片尾。所有画面均由该 C++/OSG 程序实时渲染，无预渲染视频或离线烘焙动画；音轨由游戏自带音频资产合成。
- 素材与录制参数：[`docs/fidelity/media/promo/`](docs/fidelity/media/promo/README.md)（11 段 1080p60 原始片段、7 张 1080p UI 截图、时间线与复现命令）；后期管线在 [`tools/promo/`](tools/promo/)（`timeline.py` / `make_overlays.py` / `make_audio.py` / `build_promo.py`）。
- 早期短片（Wave 14 exe，1280×720）：[船尾迹 + 追尾相机（6 s）](docs/fidelity/media/boat_wake_6s.mp4)、[栈道→沙滩步行（5 s）](docs/fidelity/media/beach_walk_5s.mp4)。

> 宣传片在 **Wave 16 最终 exe**（2026-12-20 15:35:35，3,435,008 B）上以 `TW_SEQ` 逐帧渲染 + `ffmpeg` 编码；早期两段短片为 Wave 14 录制。

## 最新进展：Wave 16（2026-12-20）

- **海岸白带（coast7）**：`ocean.frag` 凹段色 `(0.60,0.62,0.64)→(0.44,0.60,0.63)` + 左水带安全掩码（depth 1.5–9.5 + world x/y + bandGrazing + **eyePos 视角门控**，pier 视角为 0）→ **beach 17.91→17.68/0.8046**（RMSE 达标 ≤17.7；SSIM 0.8046，−0.0002 容差内）、左水带 rows 595–625 RMSE 57→49 / 57→43 / 29→24；pier 27.11 不变。底缘 foam、湿膜 2-tap、卷唇几何的 A/B 均伤其他机位，已回退保留余量。
- **夜空/夜云（night7）**：夜间云采样倾角（`sky.vert` 视空间 yaw −5° / pitch −1°；`twNight` 0.15–0.60 门控，太阳/月/星/渐变/海面反射仍用原方向）→ **night-village 13.03→12.40/0.8501**（−0.63/+0.0020）、**night-beach 33.58/0.6569**（−0.61；SSIM −0.0042 容差内）、night-pier 36.54/0.5076（+0.09/−0.0011 容差内）、night-aerial 9.03 不变；sunset 逐位不变。海天线暗带根因已定位：远带 ocean `alphaOut≈0.15`（薄水片叠暗夜空）；按 depth/V.z 门控的 3 版 night-only 试验均 no-op，留待后续用干净 debug 读数再修。
- **山坡森林（forest7）**：carpet 顶点色按太阳高度门控（`sunDir.z` 0.62–0.68；高日光压暗 0.30、B 只压 50%，低日光/夜 1.0）+ 高日光冠层内部压暗（0.55×噪声×AO，`twNight` 门控）→ **aerial 26.40→25.74/0.4443**（密林 crop RMSE 22.49→19.58；dark<50 13.9→34.1% vs ref 36.3%）、**palms 30.78→30.49/0.6567**；village/beach/swashAbove/tLowSun/sunset 逐位或持平。tLowSun 左山丘仍未解（暖补光 8 组 A/B 都掉 SSIM，默认关）。
- **村落（village7）**：Joe 灯侧墙夜间翻转法线取灯照（mat6 夜 ×3.1）；mat7 拆冰床/深木台面；新增 mat8 前柜台檐下/左端遮蔽；lap 墙夜 2.2；鱼摊灯 7.5→6.0、拱门灯笼 6.0→5.2、栈道光 2.5→2.3 → **Joe 灯侧墙 56→87（ref 88）**、**冰/台面 41→27（ref 22）**、Joe 区 25.9→21.4、C 远窗 6.4→3.6；**night-village 12.40/0.8501**；village 白天 29.90 不变；0 新资产/几何/光源，colliders 120/74。
- **交互/收尾（ux7）**：**Esc 根因** = OSG Viewer 的 `_keyEventSetsDone` 默认把 Esc 当退出 → 主循环退出（不是丢键）；加 `viewer.setKeyEventSetsDone(0)`（WM_CLOSE/QUIT 仍退出）→ 合成/真实键 Esc 后 T/H/Tab 正常（403–566 帧），start 屏 Esc 不再退出；`TW_PANELSHOT_EXIT` 不再误报 FAIL（27 PNG / exit 0）；设置非法值夹取/拒绝（999×999 被拒→默认窗口；FOV 250→90、sens 99→2.5 等，env 同样夹取）；`TW_SHELL_FORCE_DUMP=1` 让 HUD=0 也能出截图；`audio_drive` 的 voice 差异为 mixer 时序噪声（事件序列一致，board/drive CSV 仍逐字节同 W15）；**干净 checkout 无 gen_cache 首跑可复现 960 hash**（生成确定、与缓存逐字节同）。
- **已知残留**：beach SSIM 0.8046（未到 0.806）、白带右段仍偏亮/卷唇 tube 未做、底缘 foam/湿膜未动；tLowSun 27.56、swashAbove 30.45 未动；night-pier SSIM −0.0011、night-beach SSIM −0.0042（tilt 折中，容差内）；`-View village` 960×540 冠层像素偶发 150–220 px 非确定性（既有，TW_TAA=0 仍抖）；aerial 深水 G/B 偏低。

## 上游同步 + 结构对齐（2026-12-21）

- 拉取王锐最新 `xarray/osgverse` master `7dec046a`（相对 `f524d9a0`：182 个文件的上游改动）。Tidewater 侧唯一重叠是 `applications/game_tidewater/shaderlib.inc` 把超长 GLSL 字符串改为 `std::string` 分段；已合并并保留 Wave 15 的 `twFog` 修复。
- **仓库结构按上游改成根布局**：去掉原来的 `osgverse/` 包装 —— 根目录现在就是上游 osgVerse 的目录树（`applications/game_tidewater/`、`assets/shaders/tidewater/`、`pipeline/`、`plugins/`、`tools/`、`helpers/` …）+ 我们的 README/效果图/宣传片/文档。构建命令变为 `cmake -S . -B build`，exe 在 `build/bin/osgVerse_Game_TideWater.exe`。
- 在 `7dec046a` 上重新构建：**exe 17:28:35 / 3,437,568 B / sha256 `865237AB…B4422474`**；shader 树不变 `2CB33B34…`；**960×540 hash 仍为 `3E36507A…`**；**20 机位复测 18/20 与 Wave 16 完全相同**（其余 night-beach 33.58→33.61/0.6569→0.6566、night-pier 36.54→36.47/0.5076→0.5072，容差内）→ 上游改动不影响复刻画面。
- gitee 的 `tidewater` 重构为 fork 根布局（仍单分支）；PR 分支（`tidewater-wave17`）只含相对上游的代码/工具/报告改动（不含根 README、媒体与宣传片）。
- 另新增 **宣传片** `docs/fidelity/media/promo/tidewater_promo_1080p60.mp4`（64.4 s / 1080p60 / 立体声）与 `tools/promo/`，详见上方"视频"与 `docs/fidelity/README.md` §22。

<details>
<summary><b>Wave 15（2026-12-17）</b>：同步上游 f524d9a0 + 夜雾修复（night-village SSIM 0.6493→0.8481）、远冠暖调、白带 tone、Joe/拱门细节、walker GL OOM 修复、设置持久化、F1 全中文</summary>

- **夜空/夜雾（最大发现）**：`twFog` 错把 `skyIrradiance*night` 的蓝色夜空填充加进空气透视；参考 `AirHaze.js:361-366` 只用 sky LUT（夜 + `skyMoonSky`）。改用 `twSkyDome` 并加 twilight 门控（白天/sunset 与原式逐位等价）→ **night-village 13.76/0.6493 → 13.03/0.8481**、**night-aerial 14.00/0.5423 → 9.03/0.8738**、night-beach 34.19/0.6611、night-pier 36.45/0.5087。
- **山坡森林**：高日光冠层橄榄暖调 `(0.946,0.78,1.15)`（低日光/夜间门控回原色）+ 远冠暗部参数 + `g_carpetBright 0.9` → **aerial 26.91→26.40/0.4412**、village 29.90/0.4770、palms 30.78/0.6557、swashAbove 30.45/0.5461；`TW_CANOPYPROXY=<maxm>` 选择性树影默认关。
- **海岸**：`bandTone`（沿滩 ×0.88 / 凹段 ×0.66 / 远右 ×1.02）+ 凹段最终 ×0.60；左水带 `leftBay` 因伤 pier 回退 → **beach 18.21→17.91/0.8048**、pier 27.35→27.11/0.5098、swashFilm 14.26、sunsetWest 31.30/0.7120。
- **村落夜景**：Joe 背墙拆 mat6/mat7、招牌夜 ×0.10、拱门桩夜 0.14、lap 墙 0.95 / zenith 0.16 → Joe 后墙白天 76→64、夜拱门桩底 184→120/90/53（ref 118/92/58）、C 雨棚 10.0→5.7；+192 tris、0 新资产。
- **交互**：walker `GL OOM` 根因 = 相机跟随卵石场 PebbleField（唯一 DYNAMIC 数组+VBO）→ client-array + `count=0` + `dirty()`，**246→0 条**；`tidewater_settings.ini`（6 节 29 键、0.8s 防抖、面板保存/恢复默认、`--shot` 不读写）；F1 全中文；面板 10 页/167 控件；非默认船手感 A/B。
- **同步**：PR #36 已合并并重排为 `applications/game_tidewater/`；上游修复（Linux/GLES、reef 越界、`.obj.verse_mesh`、自动资产下载）已继承；本轮补 `osgdb_verse_mesh` CMake 依赖与 `tools/shot.ps1` 的 `TW_RES` 透传。

</details>

## 快速开始

### 环境

- Windows 10/11 x64；Visual Studio 2022/2026（MSVC 14.4x/14.5x，实测 VS 18 / 14.51）
- CMake ≥ 3.10、Node.js ≥ 22、ffmpeg（音频/对比图；`FFMPEG` 可覆盖）
- OpenSceneGraph 3.6.5（本机 `build/sdk` + `osgPlugins-3.6.5`）与一个可构建桌面配置的 osgVerse 工作树
- 真 GPU（参考抓帧与移植渲染都需要）

### 布局与分支

**gitee 只维护一个分支 `tidewater`**（默认）：完整 **fork 工作树**，根目录布局与上游 `xarray/osgverse` 一致（`applications/`、`assets/`、`pipeline/`、`tools/`、`helpers/` …，已同步到 master `7dec046a`）+ 复刻改动 + 中文 README/效果图/宣传片 + `docs/`、`refshots/`。旧分支与逐 Wave 历史已清理（单一 root commit + 后续提交）。

**GitHub 仓库是仅复刻的 overlay**：`applications/game_tidewater/`、`assets/shaders/tidewater/`、`tools/`、`docs/fidelity/`、根 README/NOTICE/PLAN（不含引擎与 `reference/`）。对已有 osgVerse 工作树（≥ `7dec046a`）：把 `applications/game_tidewater`、`assets/shaders/tidewater`、`tools/`、`run_tidewater.ps1` 拷到工作树根；`tools/build.ps1` 自动识别 upstream 布局（`TW_BUILD_DIR` 可选；首次 auto-configure 用 `OSG_ROOT` 或 `build/sdk`）。

```powershell
# 方式 A：gitee 完整 fork 工作树（根目录即上游 osgVerse 树 + 复刻 + 中文 README/工具/文档/参考静帧）
git clone -b tidewater https://gitee.com/XiaoXiaowj/osgverse.git tidewater
cd tidewater
# 本机把 OSG 3.6.5 装在 build/sdk，或自备 OSG（下面 -DOSG_ROOT 换成你的路径）

# 方式 B：GitHub overlay 到自己的 osgVerse 工作树（≥ 7dec046a）
#   applications/game_tidewater、assets/shaders/tidewater、tools/、run_tidewater.ps1 → 工作树根
```

### 构建

```powershell
cmake -S . -B build -G "Visual Studio 18 2026" -A x64 `
      -DCMAKE_INSTALL_PREFIX="$PWD/build/sdk-install" -DOSG_ROOT="$PWD/build/sdk" `
      -DVERSE_BUILD_WITH_QT=OFF -DVERSE_BUILD_WITH_CUDA=OFF
powershell -NoProfile -ExecutionPolicy Bypass -File tools/build.ps1
# BUILD OK exe=... build\bin\osgVerse_Game_TideWater.exe
```

`tools/build.ps1` 自动同步 `assets/shaders/tidewater/*` 到 `build/shaders/tidewater/`，并构建 `osgVerse_Game_TideWater`（`build/bin/`）；CMake 自动依赖 `osgdb_verse_mesh` 插件（14 个 `.obj.verse_mesh` 扫描道具），只 build app 也不会缺道具。`-SyncOnly` 只同步 shader。`tools/shot.ps1` 自动设置 `TW_RES` / `TW_ASSET_DIR` / `OSG_LIBRARY_PATH`（含 `osgPlugins-3.6.5` 与 exe 旁 `osgPlugins-*`）。细节见 `applications/game_tidewater/README.md` 与 [`tools/README.md`](tools/README.md)。

### 运行资产（不入库）

约 **125 MiB**（音频 54、村落贴图 32.5、道具 29.1、鲸鱼 7.3、云形状 1、keyart 0.8 MiB；GitHub Release zip ≈ 76 MB）。三种方式：

1. **首次启动自动下载/转换**：`applications/game_tidewater/download_assets.py` 在缺资产时由程序调用（Python 3 + ffmpeg；`TW_PYTHON`/`FFMPEG` 指定路径；`TW_TIDEWATER_SOURCE` 指向本地参考 checkout 可免下载），输出到 `<exe_dir>/../tidewater`。
2. **完整工作树 / Release 包**：`applications/game_tidewater/assets/` 已带转换好的资产；或从 GitHub Release 下载 `tidewater-assets-v0.1.0.zip` 解压到该目录。
3. **重新生成**：`tools/assets/` 的 Node 脚本（`convert_audio.mjs`、`convert_audio_events.mjs`、`extract_cloudshape.mjs`、`make_whale_assets.mjs`、`repack_props.mjs`、`ui_keyart.mjs`、`bake_village_maps.mjs`）。细节见 `applications/game_tidewater/assets/MANIFEST.md`。其余几何/纹理由 C++ 生成器运行时构建到 `gen_cache/`。

### 运行

```powershell
.\run_tidewater.ps1 -Res 1600x900      # 窗口 1600×900（1280x720 / 1920x1080 / 2400x1350 亦可）
.\run_tidewater.ps1 -Fullscreen        # 无边框全屏 2560×1440（F11 / Alt+Enter 即时切换）
# 直接运行：.\build\bin\osgVerse_Game_TideWater.exe
```

完整工作树会自动 `TW_ASSET_DIR=applications\game_tidewater\assets`；上游布局未带资产时走 `<exe_dir>/../tidewater` 自动下载；也可显式设 `TW_ASSET_DIR`。全屏内部输出固定 2560×1440（rs0.8 → 场景 2048×1152）。

### 操作

| 按键 | 动作 | 按键 | 动作 |
|---|---|---|---|
| `W A S D` | 移动 | `Mouse` | 视角（点击捕获） |
| `Shift` | 冲刺 / 船加速 | `Space` | 跳跃 / 上浮 |
| `C` | 下蹲 / 下潜 | `F` | 自由相机 |
| `E` | 交互（上船/掌舵/上岸） | `V` | 船相机（1st/3rd） |
| `L` | 手电 | `T` | 暂停时间 |
| `M` | 静音 | `+/-` / `0` | 时间流速 / 重置 |
| `H` | 设置面板（中文，10 页/167 控件） | `P` | 拍照模式（隐藏界面） |
| `F1` / `?` | 控制表（全中文） | `Esc` | 关面板/控制表 → 释放鼠标 |
| `F11` / `Alt+Enter` | 全屏↔窗口即时切换 | `Tab` / `Shift+Tab` | 面板翻页 |

### 截图 / 对拍 / 验收

```powershell
# 确定性静帧（2560×1267）
powershell -NoProfile -ExecutionPolicy Bypass -File tools/shot.ps1 -Out tmp/review/beach -Res 2560x1267 -View beach
# 与参考静帧对比（RMSE / SSIM / 均值差 / 直方图 L1）
node tools/ref_capture/compare.mjs --view beach --ref tmp/refstills/ref-beach.bgra --port tmp/review/beach.bmp_0.bmp
# 内置 QA 证据：docs/fidelity/m2/acceptance.md（20 机位 / fps / 断言 / 功能 CSV / 残留）
```

## 验收与性能

**20 个验收机位**（2560×1267，`--shot`，固定 `dt=1/60`、warm-up 120 帧、T0=0.26；参考静帧来自上游 WebGPU 真实抓帧；详见 [`acceptance.md`](docs/fidelity/m2/acceptance.md) §21）：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **17.68 / 0.8046** | pier | **27.11 / 0.5098** |
| village | **29.90 / 0.4770** | aerial | **25.74 / 0.4443** |
| palms | **30.49 / 0.6567** | sunGlitter | 36.97 / 0.4674 |
| tLowSun | 27.56 / 0.5591 | sunFlare | 53.20 / 0.8266 |
| waterline | 45.68 / 0.6273 | swashAbove | **30.45 / 0.5460** |
| swashFilm | 14.26 / 0.7931 | sunset | 12.00 / 0.8370 |
| sunsetWest | 31.31 / 0.7119 | boatHelm | **28.36 / 0.5329** |
| boatFish | 58.52 / 0.3703 | under | 35.60 / 0.5124 |
| night-beach | **33.58 / 0.6569** | night-pier | **36.54 / 0.5076** |
| night-village | **12.40 / 0.8501** | night-aerial | **9.03 / 0.8737** |

- **QA §21（Wave 16）**：**0 回归 / 3 改善（aerial、night-beach、night-village）/ 17 容差内**；37/37 断言、`fish_check` bin 逐字节（0/717093 float diff）、board 351 行 `34D219DA…` / drive 423 行 `39A04545…` 与 W15 逐字节相同（step ashore f197→f316→f317；Jump overboard 0）；Esc 修复（合成+真实键：Esc→T/H/Tab 正常 403–566 帧）、`TW_PANELSHOT_EXIT` 正常（27 PNG / exit 0）、设置夹取（999×999 拒绝→2400×1350；FOV 250→90 等）、`TW_SHELL_FORCE_DUMP=1`（hud-none 656 KB）、F11/Alt+Enter、29 键 save/load/env/CLI、walker OOM=0。
- **QA §20（Wave 15）**：0 项超阈值回归 / 5 改善（aerial、night-beach、night-pier、night-village、night-aerial）/ 15 容差内；37/37 断言、`fish_check` 逐字节、board 351 行 / drive 423 行与 W14 逐字节相同（step ashore f316；Jump overboard 0）、F1/面板 167/全屏/设置 29 键/walker OOM=0。
- **确定性**：960×540 beach ×3 **`3E36507AEC61B6DE6AE08B45D40566A590C811184B33FABF9D1C5E93F64CE650`**（`TW_RENDERWARM=0`/`TW_PERF=0` 同，5/5 一致）；960×480 ×3 **`7E527917FC569E34DCA70A2FDE5863F62EFDBA0191B6BE18BCB1EE384E226AF0`**（同 exe + 同 shader 树；与 W15 的 `D0E9D947…`/`29347F2C…` 不同是内容改动；跨 build 的 shader 同步会改像素；`--shot` 不读不写设置；无 gen_cache 的干净首跑同样复现）。**已知既有**：`-View village` 960×540 ×5 出现 4 个 hash（`0FD14AA3…`/`C3A65C9A…`/`84DD76FA…`/`D51A0D05…`，树冠区 4–258 px / max 58；`TW_TAA=0` 仍抖）——非 Wave 16 引入，已披露（§21.2）。
- **性能（Wave 16 最终 exe，QA 无并发负载；2560×1267 `--shot` / 交互全屏 2560×1440，122 帧 avg 与末尾 EMA）**：shot **avg 20/20 ≥60（min night-aerial 62.62）、EMA 19/20 ≥70（night-aerial 65.75；W15 63.70/67.74）**；**交互全屏 avg 20/20 ≥60（min 66.93）、EMA 19/20 ≥70（night-aerial 67.99，steady 67.66；W15 EMA 20/20 min 70.19 未保持）**。重测（同 exe/shader，仅 QA 自身）：night-aerial 56.50/48.53、57.38/55.49，tLowSun 63.03/63.80、61.62/63.56，night-village 86.63/75.88 —— 同 exe 波动大、boatHelm 反升、shot 口径仅 −1–2%、空闲 GPU 25% / 163 W → 疑环境/热漂移，非 Wave 16 成本证据（§21.3）。1600×900 抽查：night-aerial 95.68/101.14、tLowSun 67.38/72.52。手段：`TW_RENDERWARM=4`、仅交互 prepass 半频（`TW_PERF=0` 回退；`--shot` 全 prepass）、树影代理默认关、`TW_FFT_EVERY=3`。
- 说明：参考噪声地板约 0.7 RMSE；不追求 WebGPU→GL 的 bit-exact。阈值（沿用）：回归 = ΔRMSE > +0.5 或 ΔSSIM < −0.01；改善 = ΔRMSE < −0.5 或 ΔSSIM > +0.01。

## 主要特性

- **渲染/后处理**：beauty（AO/体积光/水下/热浪/薄膜）→ 9 级 bloom → 曝光计量 → AirHaze/云透射率 → LensDroplets → LensFlare → MotionBlur → ACES → FXAA/TAA；默认 `renderScale 0.8 + TAA`，`TW_TAAU=1` 可选真 TAAU；64³ Perlin-Worley 云 + 天气场 + 3D march、SH9 环境光、512² 山影、3 级 4096/2048/2048² 级联阴影 + 接触阴影 blob。
- **显示/窗口**：`window.inc`；F11 / Alt+Enter 即时全屏↔窗口；无边框预设 1280×720 / 1600×900 / 1920×1080 / 2400×1350 / 全屏 2560×1440；面板 5 档分辨率 + VSync；`-Fullscreen` / `TW_FULLSCREEN=1`。
- **海面/海岸**：FFT 海面（3 级联、每 3 帧）、参考吸收 `(0.42,0.075,0.035)`、`sandK=0.71`、in-scatter/backscatter/SSS、折射/SSR/Snell 窗、WakeSim 尾迹、拍岸浪脊、湿沙/潮线；湿膜倒影 `wetMirrorRefl`（40m 投影）；白带 `wwBand` + `bandAlong` + `bandTone` + 凹段 `bandDip`；浅水反射压暗 `surfReflW` 保留太阳眩光 `(1-sunGlint)`。
- **地形/植被**：程序化地形/山体/沙滩；366 岩石、748 杂物、PebbleField、14 个扫描道具；**65,383 株**（palms 233 / young 268 / canopy 18,343，与参考 scatter 逐字节一致）；`forestW/rockForest` 重算补回山坡 canopy 地毯/林内岩；128px/3 帧 impostor；树影代理默认关（`TW_CANOPYPROXY=<maxm>` 可选）。
- **村落**：7 chunks / 127,185 verts / 75,073 tris、14 张 PBR 贴图；VDA1 顶点数据、檐口锈带、逐板漆面色差、玻璃/窗帘、Joe's Fish 摊、Marta 店、栈道/码头、广场（市场摊/长椅/灯柱/木桶/围栏）；105 局部灯；night 分层修复（拱门灯/桩/窗光/Joe 背墙/冰床/招牌）。
- **系统/音频**：18 鱼种 / 62 群 / 1996 尾（`fish_check` 逐字节）、33 鸟、鲸鱼（breach/tail/slick/blow）、蟹/海龟/水母；35 音频事件 / 16 voices / 9 loops / 3 层环境（Win32 waveOut 混音）+ 水下闷响。
- **玩家/外壳**：walk/sprint/crouch/jump/swim/dive、上船/掌舵/离船/跳海/上岸、船 1st/3rd 相机、尾迹、碰撞；E 0.3s 防连按、step-ashore 0.6s 宽限、Esc 顺序、H 释放鼠标、点击捕获；中文 keyart 启动页、HUD、全中文 F1、拍照模式、**中文面板 10 页/167 控件**（显示/手感/配置文件）；手感：灵敏度 0.4–2.5×、反转 X/Y、FOV 60–90、相机平滑、油门/转向/追尾。
- **设置持久化**：`tidewater_settings.ini`（exe 同目录；6 节 29 键；0.8s 防抖 + 面板保存/恢复默认；`TW_SETTINGS=<path>`/`0`；`--shot`/`--bake-assets` 不读写；`-Res`/`-Fullscreen`/`TW_*` > 文件 > 默认；损坏容错）。

## 已知限制 / 后续

- **画面残余（Wave 16 后）**：海岸——白带右段仍偏亮（1500–1800 约 +14R、1800–2100 +26R）、卷唇/绿 tube 未做、底缘 foam 稀、湿膜 40m 单投影；tLowSun 左山丘偏暗（27.56）；swashAbove 30.45（棕榈/林下覆盖 ~2×）；aerial 25.74/0.4443（深水 G/B 偏低；暗部已接近 ref）；night-village SSIM 0.8501（未到 0.86，云位置/山脊）；night-beach 33.58/0.6569、night-pier 36.54/0.5076（海天线远带 ocean alpha≈0.15 残差；RMSE 还差 ~0.0–0.1 到旧目标）；Joe 冰/台面 27 vs 22、C 远窗略暗；sunFlare +27R。**`-View village` 960×540 的冠层像素偶发 150–220 px 非确定性（既有，非 Wave 16 引入；`TW_TAA=0` 仍抖）**。
- **交互**：walker GL OOM 已修；合成 PostMessage 在 Esc 后按键问题（ux7 处理中/见 §21）；交互全屏 rs0.8 为 2048×1152 上采样（`TW_RENDERSCALE=1` 全尺寸，帧率降）；非 16:9 桌面/多显示器未细测；非默认船手感仅 CSV A/B。
- **范围**：M3 游戏层不做；NPC 摊主不做；Windows-only 实践（上游已修 GCC/GLES 构建，但 Linux/macOS 未实机验证）；TAAU 默认 0；无 3D 云体积、MotionBlur 无 velocity。
- 更细缺口/风险见 `docs/fidelity/m2/acceptance.md` §21 与各 `tmp/m2/*7.md` 报告。

## 仓库结构

```
README.md / README.en.md          中文/英文总览（本文件）
LICENSE / NOTICE.md               MIT + 来源/第三方声明
RUN.md / TIDEWATER_FIDELITY_PLAN.md   运行手册与 M0–M2 fidelity 计划
docs/fidelity/                    审计/工作包报告、QA 验收（m2/acceptance.md §0–§21）、媒体（media/）
applications/game_tidewater/        移植应用（tidewater_main.cpp + *.inc + gen/ + download_assets.py + tools/*_check.cpp）
assets/shaders/tidewater/          85 个 GLSL
helpers/docs/fidelity/            上游 PR 同款报告（与 docs/fidelity 的 md 同步）
（根目录其余）                     上游 xarray/osgverse master 7dec046a（applications/、assets/、pipeline/、plugins/、tools/、helpers/ …）+ 复刻
tools/                            build.ps1 / shot.ps1 / assets / ref_capture / opensource
refshots/                         参考静帧（JPEG 基线）
```

## 文档与证据

- 验收：`docs/fidelity/m2/acceptance.md`（§20 Wave 15、§21 Wave 16；20 机位表/fps/断言/CSV/残留）、`docs/fidelity/README.md`（逐 Wave 索引 §0–§21）。
- 报告：`docs/fidelity/m2/{coast6,night6,forest6,village6,ux6,coast7,night7,forest7,village7,ux7}.md`；更早见 `docs/fidelity/audit/`、`m0/`、`m1/`、`m2/`。
- 媒体：`docs/fidelity/media/screenshots/`（效果图/三行对比图，Wave 15/16 对比）、`docs/fidelity/media/*.mp4`。
- 工具：`tools/README.md`、`tools/ref_capture/README.md`、`applications/game_tidewater/assets/MANIFEST.md`。

## 开源范围

- **gitee**：<https://gitee.com/XiaoXiaowj/osgverse> —— 唯一维护分支 `tidewater`（默认；完整 fork 工作树 + 中文 README/效果图/宣传片，图片为 Gitee raw 绝对地址）。
- **GitHub**：<https://github.com/WmjXiaoJun/tidewater-osg> —— 仅复刻 overlay（`applications/game_tidewater/`、`assets/shaders/tidewater/`、`tools/`、`docs/fidelity/`、promo）与 Release 资产 zip；不含 `reference/`、运行资产、osgVerse/OSG 引擎。
- **上游**：PR #36 已合并进 `xarray/osgverse`（Wave 14）；当前基线已同步到最新 master `7dec046a`（2026-12-21）；Wave 15/16 的改动通过 PR 提交（临时 PR 分支，合并/关闭后删除），`tidewater` 继续作为唯一长期展示分支。
- 参考项目：<https://github.com/dgreenheck/tidewater>（MIT）。

## 许可与致谢

- 本复刻代码/文档：MIT（`LICENSE`）。
- 上游 [Tidewater](https://github.com/dgreenheck/tidewater)（MIT，© 2026 DRG Software Solutions LLC）：场景、算法、数据、面板、验收基准；音频（Freesound CC0）、Poly Haven CC0 扫描道具、Rocketbox 角色（MIT）、OFL/Apache 字体等见上游 `CREDITS.md`。
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse)（MIT，© 2023-2025 Wang Rui）与 [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph)（OSGPL）。详见 `NOTICE.md`。

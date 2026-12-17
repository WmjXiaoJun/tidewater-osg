# Tidewater · osgVerse 复刻版

> 把 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，用 **C++17 + OpenSceneGraph + osgVerse** 复刻成原生桌面程序。
>
> 范围：**M0–M2**（参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互）；**不做 M3 游戏层**（钓鱼循环、交易/商店、存档、背包、小地图等）。
>
> **当前交付：Wave 15**（2026-12-17；已同步王锐上游最新 master `f524d9a0`——`applications/game_tidewater` + 自动资产下载 + Linux/GLES/reef 修复；最终 exe **17:47:31 / 3,430,400 B / sha256 `0A4714CF…12496B`**；shader 树 `2C74FE76…`；960×540 hash `D0E9D947…08553A019`（960×480 `29347F2C…3A9E6E`）；**20 机位 0 回归，night-village SSIM 0.6493→0.8481、night-aerial 0.5423→0.8738**）；整包验收见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §20；**Wave 15 PR**：[xarray/osgverse#37](https://gitee.com/xarray/osgverse/pulls/37)（PR #36 已合并）；gitee 中文 README+图：<https://gitee.com/XiaoXiaowj/osgverse>（默认分支 `tidewater`）。

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## 效果图

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **村落与栈道** — 14 张烘焙贴图、7 个村落 chunk、77 栋/段建筑与门廊/屋顶/招牌；棕榈、芭蕉、龟背竹、蕨与草甸 | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **栈桥与浅滩** — 折射/SSR/Snell 窗、逐像素海床、back-reef 海草草甸、湿沙与浪花 |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **俯瞰海湾** — 地形/山体/森林/canopy 代理、海湾礁石、潮汐与水体吸收 | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **棕榈林** — 233 棵棕榈 + 268 棵幼棕榈、14 叶冠 + 远 LOD、alpha-cutout 阴影、风摆 |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **低太阳/黄金时刻** — 17.6h 基准机位、bench EV 校准、长阴影与暖光 | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **水线** — 半分辨折射源、近平面水体、泡沫/浪脊与水下/水上过渡 |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **水下** — Snell 窗、水下雾/吸收、礁石与海床、鱼群 62 群/1996 尾 | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **夜景** — 105 个局部灯（81 窗 + 6 船 + 18 灯）、栈道灯暖光池、拱门灯笼/窗光、月光、手电、夜间曝光 |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **船与尾迹** — 船体 PBR/玻璃/航灯、WakeSim 尾迹/曝气、追尾相机 | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App 外壳** — keyart 启动页（中文提示+键位条）、HUD、F1 控制表（全中文，三列 20 行）、拍照模式 |
| ![panel](docs/fidelity/media/screenshots/12-panel-cn.jpg) **中文设置面板** — 10 页/167 控件：显示（分辨率/全屏/VSync/HUD/帧率浮层）+ 操作手感 + 配置文件（保存/恢复默认，`tidewater_settings.ini` 自动持久化） | ![fs](docs/fidelity/media/screenshots/16-fullscreen-start.jpg) **全屏 2560×1440 启动页** — F11 / Alt+Enter 即时切换全屏↔窗口；全屏游玩 ~99 fps |

**对比图（左：参考 / 右：复刻）**：

![cmp-beach](docs/fidelity/media/screenshots/cmp-beach.jpg)

![cmp-village](docs/fidelity/media/screenshots/cmp-village.jpg)

![cmp-tlow-sun](docs/fidelity/media/screenshots/cmp-tlow-sun.jpg)

**Wave 14 前后对比（上/左：参考；中：Wave 13；下/右：Wave 14）**：

![cmp-beach-shore](docs/fidelity/media/screenshots/cmp-beach-shore.jpg)

![cmp-palms-scatter](docs/fidelity/media/screenshots/cmp-palms-scatter.jpg)

![cmp-village-hill](docs/fidelity/media/screenshots/cmp-village-hill.jpg)

![cmp-aerial-forest](docs/fidelity/media/screenshots/cmp-aerial-forest.jpg)

![cmp-night-arch](docs/fidelity/media/screenshots/cmp-night-arch.jpg)

![cmp-night-joe](docs/fidelity/media/screenshots/cmp-night-joe.jpg)

**Wave 15 前后对比（上/左：参考；中：Wave 14；下/右：Wave 15）**：

![cmp15-night-sky](docs/fidelity/media/screenshots/cmp15-night-sky.jpg)

![cmp15-night-aerial](docs/fidelity/media/screenshots/cmp15-night-aerial.jpg)

![cmp15-aerial-forest](docs/fidelity/media/screenshots/cmp15-aerial-forest.jpg)

![cmp15-palms-hill](docs/fidelity/media/screenshots/cmp15-palms-hill.jpg)

![cmp15-night-joe](docs/fidelity/media/screenshots/cmp15-night-joe.jpg)

![cmp15-night-arch](docs/fidelity/media/screenshots/cmp15-night-arch.jpg)

![cmp15-beach-band](docs/fidelity/media/screenshots/cmp15-beach-band.jpg)

![fullscreen](docs/fidelity/media/screenshots/15-fullscreen.jpg)

## 视频

- [船尾迹 + 追尾相机（6 s，1280×720，60 fps）](docs/fidelity/media/boat_wake_6s.mp4)
- [栈道→沙滩步行（5 s，1280×720，60 fps）](docs/fidelity/media/beach_walk_5s.mp4)

> 视频由 `TW_SEQ` 逐帧序列（`tools/shot.ps1`）在 Wave 14 最终 exe 上录制（Wave 15 未重录）、ffmpeg 编码；画面为默认 `renderScale 0.8 + TAA + FFT/3 + OMP passive + vsync off`。

﻿## 对拍与验收（M0–M2）

参考静帧来自上游 Tidewater 的真实 WebGPU 抓帧（23 个参考机位 + 夜景/水下，`tools/ref_capture/`），复刻端用确定性 `--shot`（固定 `dt=1/60`、warm-up 120 帧、capture frame 120、`T0=0.26`）在 **2560×1267** 下逐像素对拍（RMSE / SSIM / 均值差 / 直方图 L1）。

**20 个验收机位（最终 exe 17:47:31，Wave 15，详见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §20）**：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **17.91 / 0.8048** | pier | **27.11 / 0.5098** |
| village | **29.90 / 0.4770** | aerial | **26.40 / 0.4412** |
| palms | **30.78 / 0.6557** | sunGlitter | 36.97 / 0.4674 |
| tLowSun | 27.56 / 0.5591 | sunFlare | 53.20 / 0.8266 |
| waterline | 45.69 / 0.6273 | swashAbove | **30.45 / 0.5461** |
| swashFilm | 14.26 / 0.7931 | sunset | 12.00 / 0.8372 |
| sunsetWest | 31.30 / 0.7120 | boatHelm | **28.36 / 0.5329** |
| boatFish | 58.52 / 0.3703 | under | 35.60 / 0.5124 |
| night-beach | **34.19 / 0.6611** | night-pier | **36.45 / 0.5087** |
| night-village | **13.03 / 0.8481** | night-aerial | **9.03 / 0.8738** |

- **Wave 15（最终 exe 17:47:31；已同步王锐上游 master `f524d9a0`；相对同步后基线）**：**0 项超阈值回归** —— **night-village 13.76/0.6493→13.03/0.8481（−0.73/+0.199）**、**night-aerial 14.00/0.5423→9.03/0.8738（−4.98/+0.332）**、night-beach 34.40→34.19/0.6611、night-pier 36.67→36.45/0.5087：根因是夜雾 `twFog` 错把 `skyIrradiance*night` 的蓝填充加进空气透视（参考 `AirHaze.js:361-366` 只用 sky LUT + moonSky），改为 `twSkyDome` 并对 twilight 门控（`twNight=0/0.0455` 原式恒等，白天/日落不变）→ 夜空/山脊 SSIM 0.40→0.90；**aerial 26.91→26.40/0.4412**（高日光冠层橄榄暖调 `(0.946,0.78,1.15)` + far 暗部 + carpet 0.8→0.9，低日光/夜间门控回原色）、village 30.01→29.90/0.4770、palms 30.88→30.78/0.6557、swashAbove 30.60→30.45/0.5461；**beach 18.21→17.91/0.8048**（白带沿滩 `bandTone` + 凹段 ×0.66 + 最终 ×0.60；左水带压暗 `leftBay` 因伤 pier 回退）、pier 27.35→27.11/0.5098、swashFilm 14.26、waterline 45.69、sunsetWest 31.30/0.7120、boatHelm 28.36、boatFish 58.52；tLowSun 27.32→27.56/0.5591、sunset 11.76→12.00/0.8372（均容差内）。**交互**：walker GL OOM 根因=PebbleField 动态 VBO → client-array + `count=0`/`dirty()`（0 条 OOM，修前 246 条/22 条；走动中卵石场不再消失）；`tidewater_settings.ini` 持久化（6 节 29 键、0.8s 防抖、面板保存/恢复默认、`--shot` 不读不写、env/CLI 优先）；F1 全中文；`TW_PANELACT` 多动作；面板 10 页/167 控件。
- **Wave 14（最终 exe 16:17:52；相对 Wave 13）**：**9 机位明显改善、0 项 SSIM 超阈值回归、0 项 RMSE 超阈值回归** —— beach 19.12→**18.21/0.8054**（−0.91/+0.0018；白带加厚+沿滩强弱、浅水反射压暗、保留太阳眩光）、pier 28.16→**27.35/0.5092**（−0.82）、village 31.03→**30.14/0.4745**（−0.89/+0.0056）、palms 31.83→**30.88/0.6553**（−0.95）、swashAbove 31.82→**30.60/0.5444**（−1.22/+0.0043）、swashFilm 14.82→**14.25/0.7931**（−0.57）、boatHelm 30.05→**28.38/0.5328**（−1.67）、boatFish 60.08→**58.49/0.3703**（−1.58）、night-village 14.59→**13.76/0.6493**（−0.83；SSIM −0.0011：夜空/山脊/云占 54% 误差，非村落；非天空区 SSIM 0.7698）；aerial 26.97→26.91/0.4380（SSIM +0.0080）、tLowSun 27.71→**27.32/0.5592**（+0.0052）、sunGlitter 37.12→**36.92/0.4671**（−0.20/+0.0060；lead sun-glint gate 修掉 +0.94 回归）、night-beach 34.78→34.40/0.6508、night-pier 36.78→36.67/0.4756、waterline 45.84→45.69、sunset 12.07→11.76、sunsetWest 31.26→31.18/0.7124、sunFlare/under 不变、night-aerial 13.91→14.00/0.5423（−0.0004 容差内）。
- **37/37 系统断言 PASS**：fish 62 群/1996 尾 + `fish_check` 逐字节 PASS、audio 35/35 事件 + 16 voices + 9 loops、birds 33、rocks 366、debris **748**、pebbles 278、props 14（**101,064 v / 65,053 tris**；Wave 15 Joe 摊 +192 tris）、village maps 14/14、**veg 65,383 株（palm 233 / young 268 / canopy 18,343；树影代理默认关，`TW_CANOPYPROXY=1` 可开）**、colliders 120/74、shadow cascades 4096/2048/2048²、hill shadow、**local lights 105（81 窗 + 6 船 + 18 灯）**、TAA 链、Reef 1,944,815 verts、Ocean rings 791 等。
- **功能闭环**：board（walk→deck→helm→chase→leave→**step ashore→walk**→board；E 0.3s 防连按、step-ashore 0.6s 宽限）、drive（1.9–2.1 m/s、jump overboard→swim、splash、尾迹）、MKEY/LKEY/TKEY/PANELKEY、HUD/提示、F1 控制表（三列 20 行，**Wave 15 全中文**）、拍照模式、shell 启动页（中文提示+键位条）；**全屏/分辨率**：F11 / Alt+Enter 即时切换全屏↔窗口、`-Fullscreen`/`TW_FULLSCREEN=1`、面板窗口分辨率 5 档、垂直同步运行时切换；**面板** 10 页/167 控件（显示 + 操作手感 + 配置文件组：保存/恢复默认、自动写 `tidewater_settings.ini`；灵敏度/反转 X·Y/FOV/镜头平滑/油门·转向/追尾）；**设置持久化**（6 节 29 键：display/hud/feel/boat/quality/audio，exe 同目录，`TW_SETTINGS=<path>`/`0`，损坏行忽略，`-Res`/`-Fullscreen`/`TW_*` env > 文件 > 默认，`--shot`/`--bake-assets` 不读不写）。
- **确定性（Wave 15）**：960×540 默认三次运行逐字节一致 **`D0E9D947398A58F29C026AF96501CA9BE5955A974A3CC41B01238BD08553A019`**（960×480 同样三次一致 **`29347F2C8B0C5052941645E017E96EFC74CD85D83F0F4DE22FEF4EF7323A9E6E`**）（最终 exe+shader 树；`TW_RENDERWARM=0`/`TW_PERF=0` 同 hash；同 exe+同 shader 树才可比——跨 build 的 shader 同步会改像素；Wave 14 的 `C6E34049…` 仅对应旧 exe+旧内容，`799757AE…` 是 TW_RES 修复前的 2400×1240 图，作废）；设置文件存在与否不影响 `--shot`（不读不写）。A/B env 可复现不同结果；`TW_FOV=85`/`TW_MOUSESENS=2`/`TW_INVERTY=1` 按预期改变输入/取景。
- **性能（2560×1267 `--shot`，默认 vsync off；122 帧 avg / 末尾 EMA；Wave 15 最终 exe + 新 shader，QA 无并发负载）**：beach 92.01/100.62、pier 91.07/98.10、village 90.94/99.43、aerial 71.24/75.33、palms 99.33/110.34、sunGlitter 79.47/78.31、tLowSun 70.65/73.48、sunFlare 105.88/119.93、waterline 88.98/99.51、swashAbove 79.95/79.32、swashFilm 105.76/115.94、sunset 92.64/95.47、sunsetWest 87.89/93.24、boatHelm 88.50/100.49、boatFish 78.89/80.74、under 99.21/111.76、night-beach 85.14/93.01、night-pier 81.16/87.17、night-village 84.26/91.96、night-aerial 63.70/67.74 → **avg 20/20 ≥60、EMA 19/20 ≥70（仅 night-aerial 67.74）**。**交互全屏 2560×1440**（默认 rs0.8 → 场景 2048×1152）：**avg 20/20 ≥60（最低 night-aerial 68.94）、EMA 20/20 ≥70（最低 night-aerial 70.19；tLowSun 78.23、aerial 81.59、sunGlitter 91.09）**（Wave 14 全屏 20/20 EMA≥70 保持；1600×900 抽查见 QA §20）。做法：`TW_RENDERWARM=4` 冷启动预热；**仅交互模式** prepass 半频（偶帧 shadow+NormalDepth、奇帧 SceneCopy；`TW_PERF=0` 回退；`--shot` 始终全 prepass）；树影代理默认关；`TW_FFT_EVERY=3`。

> 把 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，用 **C++17 + OpenSceneGraph + osgVerse** 复刻成原生桌面程序。
>
> 范围：**M0–M2**（参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互）；**不做 M3 游戏层**（钓鱼循环、交易/商店、存档、背包、小地图等）。
>
> **当前交付：Wave 15**（2026-12-17；已同步王锐上游最新 master `f524d9a0`——`applications/game_tidewater` + 自动资产下载 + Linux/GLES/reef 修复；最终 exe **17:47:31 / 3,430,400 B / sha256 `0A4714CF…12496B`**；shader 树 `2C74FE76…`；960×540 hash `D0E9D947…08553A019`（960×480 `29347F2C…3A9E6E`）；**20 机位 0 回归，night-village SSIM 0.6493→0.8481、night-aerial 0.5423→0.8738**）；整包验收见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §20；**Wave 15 PR**：[xarray/osgverse#37](https://gitee.com/xarray/osgverse/pulls/37)（PR #36 已合并）；gitee 中文 README+图：<https://gitee.com/XiaoXiaowj/osgverse>（默认分支 `tidewater`）。

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## 效果图

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **村落与栈道** — 14 张烘焙贴图、7 个村落 chunk、77 栋/段建筑与门廊/屋顶/招牌；棕榈、芭蕉、龟背竹、蕨与草甸 | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **栈桥与浅滩** — 折射/SSR/Snell 窗、逐像素海床、back-reef 海草草甸、湿沙与浪花 |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **俯瞰海湾** — 地形/山体/森林/canopy 代理、海湾礁石、潮汐与水体吸收 | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **棕榈林** — 233 棵棕榈 + 268 棵幼棕榈、14 叶冠 + 远 LOD、alpha-cutout 阴影、风摆 |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **低太阳/黄金时刻** — 17.6h 基准机位、bench EV 校准、长阴影与暖光 | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **水线** — 半分辨折射源、近平面水体、泡沫/浪脊与水下/水上过渡 |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **水下** — Snell 窗、水下雾/吸收、礁石与海床、鱼群 62 群/1996 尾 | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **夜景** — 105 个局部灯（81 窗 + 6 船 + 18 灯）、栈道灯暖光池、拱门灯笼/窗光、月光、手电、夜间曝光 |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **船与尾迹** — 船体 PBR/玻璃/航灯、WakeSim 尾迹/曝气、追尾相机 | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App 外壳** — keyart 启动页（中文提示+键位条）、HUD、F1 控制表（全中文，三列 20 行）、拍照模式 |
| ![panel](docs/fidelity/media/screenshots/12-panel-cn.jpg) **中文设置面板** — 10 页/167 控件：显示（分辨率/全屏/VSync/HUD/帧率浮层）+ 操作手感 + 配置文件（保存/恢复默认，`tidewater_settings.ini` 自动持久化） | ![fs](docs/fidelity/media/screenshots/16-fullscreen-start.jpg) **全屏 2560×1440 启动页** — F11 / Alt+Enter 即时切换全屏↔窗口；全屏游玩 ~99 fps |

**对比图（左：参考 / 右：复刻）**：

![cmp-beach](docs/fidelity/media/screenshots/cmp-beach.jpg)

![cmp-village](docs/fidelity/media/screenshots/cmp-village.jpg)

![cmp-tlow-sun](docs/fidelity/media/screenshots/cmp-tlow-sun.jpg)

**Wave 14 前后对比（上/左：参考；中：Wave 13；下/右：Wave 14）**：

![cmp-beach-shore](docs/fidelity/media/screenshots/cmp-beach-shore.jpg)

![cmp-palms-scatter](docs/fidelity/media/screenshots/cmp-palms-scatter.jpg)

![cmp-village-hill](docs/fidelity/media/screenshots/cmp-village-hill.jpg)

![cmp-aerial-forest](docs/fidelity/media/screenshots/cmp-aerial-forest.jpg)

![cmp-night-arch](docs/fidelity/media/screenshots/cmp-night-arch.jpg)

![cmp-night-joe](docs/fidelity/media/screenshots/cmp-night-joe.jpg)

**Wave 15 前后对比（上/左：参考；中：Wave 14；下/右：Wave 15）**：

![cmp15-night-sky](docs/fidelity/media/screenshots/cmp15-night-sky.jpg)

![cmp15-night-aerial](docs/fidelity/media/screenshots/cmp15-night-aerial.jpg)

![cmp15-aerial-forest](docs/fidelity/media/screenshots/cmp15-aerial-forest.jpg)

![cmp15-palms-hill](docs/fidelity/media/screenshots/cmp15-palms-hill.jpg)

![cmp15-night-joe](docs/fidelity/media/screenshots/cmp15-night-joe.jpg)

![cmp15-night-arch](docs/fidelity/media/screenshots/cmp15-night-arch.jpg)

![cmp15-beach-band](docs/fidelity/media/screenshots/cmp15-beach-band.jpg)

![fullscreen](docs/fidelity/media/screenshots/15-fullscreen.jpg)

## 视频

- [船尾迹 + 追尾相机（6 s，1280×720，60 fps）](docs/fidelity/media/boat_wake_6s.mp4)
- [栈道→沙滩步行（5 s，1280×720，60 fps）](docs/fidelity/media/beach_walk_5s.mp4)

> 视频由 `TW_SEQ` 逐帧序列（`tools/shot.ps1`）在 Wave 14 最终 exe 上录制（Wave 15 未重录）、ffmpeg 编码；画面为默认 `renderScale 0.8 + TAA + FFT/3 + OMP passive + vsync off`。

﻿## 对拍与验收（M0–M2）

参考静帧来自上游 Tidewater 的真实 WebGPU 抓帧（23 个参考机位 + 夜景/水下，`tools/ref_capture/`），复刻端用确定性 `--shot`（固定 `dt=1/60`、warm-up 120 帧、capture frame 120、`T0=0.26`）在 **2560×1267** 下逐像素对拍（RMSE / SSIM / 均值差 / 直方图 L1）。

**20 个验收机位（最终 exe 17:47:31，Wave 15，详见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §20）**：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **17.91 / 0.8048** | pier | **27.11 / 0.5098** |
| village | **29.90 / 0.4770** | aerial | **26.40 / 0.4412** |
| palms | **30.78 / 0.6557** | sunGlitter | 36.97 / 0.4674 |
| tLowSun | 27.56 / 0.5591 | sunFlare | 53.20 / 0.8266 |
| waterline | 45.69 / 0.6273 | swashAbove | **30.45 / 0.5461** |
| swashFilm | 14.26 / 0.7931 | sunset | 12.00 / 0.8372 |
| sunsetWest | 31.30 / 0.7120 | boatHelm | **28.36 / 0.5329** |
| boatFish | 58.52 / 0.3703 | under | 35.60 / 0.5124 |
| night-beach | **34.19 / 0.6611** | night-pier | **36.45 / 0.5087** |
| night-village | **13.03 / 0.8481** | night-aerial | **9.03 / 0.8738** |

- **Wave 15（最终 exe 17:47:31；已同步王锐上游 master `f524d9a0`；相对同步后基线）**：**0 项超阈值回归** —— **night-village 13.76/0.6493→13.03/0.8481（−0.73/+0.199）**、**night-aerial 14.00/0.5423→9.03/0.8738（−4.98/+0.332）**、night-beach 34.40→34.19/0.6611、night-pier 36.67→36.45/0.5087：根因是夜雾 `twFog` 错把 `skyIrradiance*night` 的蓝填充加进空气透视（参考 `AirHaze.js:361-366` 只用 sky LUT + moonSky），改为 `twSkyDome` 并对 twilight 门控（`twNight=0/0.0455` 原式恒等，白天/日落不变）→ 夜空/山脊 SSIM 0.40→0.90；**aerial 26.91→26.40/0.4412**（高日光冠层橄榄暖调 `(0.946,0.78,1.15)` + far 暗部 + carpet 0.8→0.9，低日光/夜间门控回原色）、village 30.01→29.90/0.4770、palms 30.88→30.78/0.6557、swashAbove 30.60→30.45/0.5461；**beach 18.21→17.91/0.8048**（白带沿滩 `bandTone` + 凹段 ×0.66 + 最终 ×0.60；左水带压暗 `leftBay` 因伤 pier 回退）、pier 27.35→27.11/0.5098、swashFilm 14.26、waterline 45.69、sunsetWest 31.30/0.7120、boatHelm 28.36、boatFish 58.52；tLowSun 27.32→27.56/0.5591、sunset 11.76→12.00/0.8372（均容差内）。**交互**：walker GL OOM 根因=PebbleField 动态 VBO → client-array + `count=0`/`dirty()`（0 条 OOM，修前 246 条/22 条；走动中卵石场不再消失）；`tidewater_settings.ini` 持久化（6 节 29 键、0.8s 防抖、面板保存/恢复默认、`--shot` 不读不写、env/CLI 优先）；F1 全中文；`TW_PANELACT` 多动作；面板 10 页/167 控件。
- **Wave 14（最终 exe 16:17:52；相对 Wave 13）**：**9 机位明显改善、0 项 SSIM 超阈值回归、0 项 RMSE 超阈值回归** —— beach 19.12→**18.21/0.8054**（−0.91/+0.0018；白带加厚+沿滩强弱、浅水反射压暗、保留太阳眩光）、pier 28.16→**27.35/0.5092**（−0.82）、village 31.03→**30.14/0.4745**（−0.89/+0.0056）、palms 31.83→**30.88/0.6553**（−0.95）、swashAbove 31.82→**30.60/0.5444**（−1.22/+0.0043）、swashFilm 14.82→**14.25/0.7931**（−0.57）、boatHelm 30.05→**28.38/0.5328**（−1.67）、boatFish 60.08→**58.49/0.3703**（−1.58）、night-village 14.59→**13.76/0.6493**（−0.83；SSIM −0.0011：夜空/山脊/云占 54% 误差，非村落；非天空区 SSIM 0.7698）；aerial 26.97→26.91/0.4380（SSIM +0.0080）、tLowSun 27.71→**27.32/0.5592**（+0.0052）、sunGlitter 37.12→**36.92/0.4671**（−0.20/+0.0060；lead sun-glint gate 修掉 +0.94 回归）、night-beach 34.78→34.40/0.6508、night-pier 36.78→36.67/0.4756、waterline 45.84→45.69、sunset 12.07→11.76、sunsetWest 31.26→31.18/0.7124、sunFlare/under 不变、night-aerial 13.91→14.00/0.5423（−0.0004 容差内）。
- **37/37 系统断言 PASS**：fish 62 群/1996 尾 + `fish_check` 逐字节 PASS、audio 35/35 事件 + 16 voices + 9 loops、birds 33、rocks 366、debris **748**、pebbles 278、props 14（**101,064 v / 65,053 tris**；Wave 15 Joe 摊 +192 tris）、village maps 14/14、**veg 65,383 株（palm 233 / young 268 / canopy 18,343；树影代理默认关，`TW_CANOPYPROXY=1` 可开）**、colliders 120/74、shadow cascades 4096/2048/2048²、hill shadow、**local lights 105（81 窗 + 6 船 + 18 灯）**、TAA 链、Reef 1,944,815 verts、Ocean rings 791 等。
- **功能闭环**：board（walk→deck→helm→chase→leave→**step ashore→walk**→board；E 0.3s 防连按、step-ashore 0.6s 宽限）、drive（1.9–2.1 m/s、jump overboard→swim、splash、尾迹）、MKEY/LKEY/TKEY/PANELKEY、HUD/提示、F1 控制表（三列 20 行，**Wave 15 全中文**）、拍照模式、shell 启动页（中文提示+键位条）；**全屏/分辨率**：F11 / Alt+Enter 即时切换全屏↔窗口、`-Fullscreen`/`TW_FULLSCREEN=1`、面板窗口分辨率 5 档、垂直同步运行时切换；**面板** 10 页/167 控件（显示 + 操作手感 + 配置文件组：保存/恢复默认、自动写 `tidewater_settings.ini`；灵敏度/反转 X·Y/FOV/镜头平滑/油门·转向/追尾）；**设置持久化**（6 节 29 键：display/hud/feel/boat/quality/audio，exe 同目录，`TW_SETTINGS=<path>`/`0`，损坏行忽略，`-Res`/`-Fullscreen`/`TW_*` env > 文件 > 默认，`--shot`/`--bake-assets` 不读不写）。
- **确定性（Wave 15）**：960×540 默认三次运行逐字节一致 **`D0E9D947398A58F29C026AF96501CA9BE5955A974A3CC41B01238BD08553A019`**（960×480 同样三次一致 **`29347F2C8B0C5052941645E017E96EFC74CD85D83F0F4DE22FEF4EF7323A9E6E`**）（最终 exe+shader 树；`TW_RENDERWARM=0`/`TW_PERF=0` 同 hash；同 exe+同 shader 树才可比——跨 build 的 shader 同步会改像素；Wave 14 的 `C6E34049…` 仅对应旧 exe+旧内容，`799757AE…` 是 TW_RES 修复前的 2400×1240 图，作废）；设置文件存在与否不影响 `--shot`（不读不写）。A/B env 可复现不同结果；`TW_FOV=85`/`TW_MOUSESENS=2`/`TW_INVERTY=1` 按预期改变输入/取景。
- **性能（2560×1267 `--shot`，默认 vsync off；122 帧 avg / 末尾 EMA；Wave 14 最终 exe + 新 shader）**：beach 94.35/98.96、pier 93.42/101.94、village 92.01/100.66、palms 102.05/111.72、sunFlare 111.97/124.26、sunGlitter 80.71/85.25、tLowSun 71.91/76.42、waterline 92.29/101.33、swashAbove 79.64/79.50、swashFilm 111.27/122.46、sunset 93.79/99.69、sunsetWest 89.36/95.46、boatHelm 90.65/100.95、boatFish 79.99/80.71、under 98.22/111.33、night-beach 86.30/92.78、night-pier 83.23/89.05、night-village 86.47/92.93、aerial 73.10/77.19、night-aerial 64.55/68.80 → **avg 20/20 ≥60、EMA 19/20 ≥70（仅 night-aerial 68.80）**。**交互全屏 2560×1440**（默认 rs0.8 → 场景 2048×1152）：**avg 20/20 ≥60（最低 night-aerial 69.97）、EMA 20/20 ≥70（最低 night-aerial 70.91；tLowSun 79.61、aerial 82.06、sunGlitter 93.40）**；窗口 1600×900 交互 night-aerial **69.83/70.60**、tLowSun 78.58/80.56。做法：`TW_RENDERWARM=4` 把首帧 ~1 s 冷编译移到启动；**仅交互模式** prepass 半频（偶帧 shadow+NormalDepth、奇帧 SceneCopy；`TW_PERF=0` 回退；`--shot` 始终全 prepass，2560×1267/960 逐字节不变；`--shot -Res 2560x1440 TW_PERF=1` night-aerial 69.80/71.64）；树影代理默认关使 shadow pass 更轻；`TW_FFT_EVERY` 保持 3。
- 参考噪声地板约 0.7 RMSE（上游自身重抓的抖动）；逐像素不是 bit-exact 目标（WebGPU→GL）。

## 主要特性

### 渲染与后处理
- 后处理链：beauty（AO/体积光/水下/热浪/薄膜）→ 9 级 bloom → 曝光计量 → AirHaze/云透射率 → LensDroplets → LensFlare.js → MotionBlur → ACES/色调映射 → FXAA/TAA → 最终输出；`renderScale 0.8 + TAA` 默认，`TW_TAAU=1` 真 TAAU（2048 内部 + Lanczos 上采样）可选；`TW_COPYSCALE` 控制折射源分辨率（默认 0.5，对应参考 `RefractionPass scale 0.5`）；`TW_SHORE_OFF`（默认 2.7：shore 浪序相位 + breakers + water query，对齐参考 bench t=1000 的浪序）/`TW_OCEAN_OFF`（默认 0：FFT/SeaDetail）分开校准；`TW_NOBRK`/`TW_P8_FOAM`/`TW_CANOPYPROXY` A/B。
- 天空/云：参考 `SkyProClouds` 的 Perlin-Worley 64³ 云形状 + 天气场 + 3D 云 march（`tw_gen_cloud.h`）、云影、SH9 环境光、GroundBounce、512² 山影、3 级 4096/2048/2048² 级联阴影 + 4 级接触阴影 blob。
- **性能/诊断（Wave 13/14）**：`TW_RENDERWARM`（默认 4）冷启动预渲染；`TW_FRAMELOG=1` 逐帧 ms+11 段；`TW_PERF=0/1` 交互 prepass 半频（默认交互开、`--shot` 不启用）；`TW_PROF=1` 分段累计；`TW_RMGROUPS` 分组；`TW_FFT_EVERY` 默认 3。
- **显示/窗口（Wave 14）**：`window.inc`（`twWindow::toggleFullscreen/setFullscreen/setResolution/setVSync/...`）；交互内部输出固定 2560×1440（场景 rs0.8=2048×1152），窗口无边框预设 1280×720/1600×900/1920×1080/2400×1350 或全屏 2560×1440；**F11 / Alt+Enter 即时切换**（只改 Win32 窗口矩形 + present viewport，不重建 FBO/TAA/历史）；`-Fullscreen`/`TW_FULLSCREEN=1` 启动全屏；`--shot` 走旧路径保逐字节；全屏 2560×1440 交互 avg/EMA 20/20 达标。
- 低太阳/逆光曝光校准（bench EV，`TW_EV_BENCH=0` 可关）；`TW_EV` 叠加。

### 海面与水体
- FFT 海面（3 级联、每 3 帧更新）、参考吸收系数 `(0.42, 0.075, 0.035)`、`sandK=0.71`（参考等效）、in-scatter/backscatter/SSS、折射/SSR/Snell 窗/水面厚度/岸边泡沫、WakeSim 尾迹与曝气、拍岸浪脊、湿沙/潮线。
- 海床：terrain 逐像素海床（沙/海草叶纹/珊瑚碎石/礁坪/湿沙）、back-reef 海草草甸 patch（pier 前景）、366 岩石 + 768 杂物 + PebbleField。
- **海岸线（Wave 12，用户标注两框）**：`ocean.vert` 按参考 `WaterSurface.js:198-223` 用 smooth max（薄水膜贴沙、不再沉入沙下）→ 冲流湿膜 30px→110px 连续镜面 + 底缘 foam 线；shore 浪序对齐后白浪带全宽并落到参考 640–680 行；`drain` 20%→5%、rill 25→15% 去掉干沙放射纹；低太阳/夜间加 `twWetDim` 衰减湿膜镜面（`TW_SHORE_OFF/TW_OCEAN_OFF/TW_NOBRK/TW_P8_FOAM` 可 A/B）；waterline 机位特例（2cm 贴水面：两 offset 归 0 + 眼睛重放到局部水面 +6mm）。beach 水带分区 45.17→34.67、湿膜 30→110px。
- **海岸线（Wave 13/14）**：湿膜真实倒影 `wetMirrorRefl`（沿反射方向 40 m 投影采样 sea-less scene copy，一次纹理/片元 → 栈桥/桩影映入湿膜；`wFar 0.55`）、白带核心增白 + 下缘收紧 + 外带 `aer` 门控、湿膜 caustic 减亮 + 冷色压暗；`bandGrazing/wetGrazing 0.30–0.42` 保护俯视机位。**Wave 14**：浅水 surf 反射定向压暗（`surfReflW` depth 1.8–17 m ×(0.50,0.58,0.64)，**太阳眩光方向保留** `(1-sunGlint)`，水带 560–580 行 RMSE 44.0→36.5）；白带加厚 `wwBand 0.16/0.37/0.52` + 沿滩浪组强弱 `bandAlong`（左中 ×1.3、右 ×0.62；带 rows 648–676 RMSE 32.2→26.5，430–900 亮度 191→217–222 vs ref 217–220）。**beach 19.61→19.12→18.21/0.8054**（Wave14 −0.91/+0.0018）；pier 28.16→27.35、swashAbove 31.82→**30.60/0.5444**、swashFilm 14.82→14.25、waterline 45.69、sunsetWest 31.18/0.7124、sunGlitter 36.92/0.4671。

### 地形/沙面/岩石/杂物
- 程序化地形/山体/沙滩（`tw_gen_terrain.h`）、沙纹法线/湿沙/潮线、366 岩石（stack/shore/talus/outcrop/bay-end/seabed）、768 杂物（浮木/椰子/壳/海草/礁石）、PebbleField、Props 14 个扫描道具、湿岩、鲸鱼 slick。

### 植被
- 棕榈 231 + 幼棕榈 292（17 行非均匀树干环 + 9 边、基部根瘤/叶鞘、每株 6 颗椰果、14 叶 + alpha-cutout 阴影 + 远 LOD 70 tiles；叶隙抗锯齿修正让 95 片羽状小叶在评审距离可见）、蕨 44,551、阔叶热带植物（芭蕉/龟背竹/海芋/蝎尾蕉/鹤望兰）、canopy 18,343 株/5 变体 + **8 叶团小椭球/株阴影代理（647,040 tris，仅 shadow pass；`TW_CANOPYPROXY=0`）+ 远冠 80–180 m +10% 填充**；山坡从「黑斑+软团块」变「树干+分叶树冠+林下斑驳阴影」。**Wave 13 布局级重烘**：按参考 `App.js` 真实调用链导出 `hasVillage=true` scatter（32 footprints + 70 boardwalk 段 + 15 pad flatten → **65,383 株**，与参考 JS bake 记录/mask 逐字节一致；C++ 回退 `gen/tw_gen_veg.h` 内置同一布局，干净 checkout 自动复现）；palm **233** / young **268** / canopy **18,343**。**Wave 14 山坡修复**：`twVegData::cover()` 依赖的 veg land block 从未写入（参考 bake 只写 grass block）→ `forestW/bareW` 恒 0、canopy carpet/林内岩/林下地板是死代码（山坡=裸土+灰岩）；按参考 `Terrain.js` `jungleW/rockW` 重算 `forestW/rockForest`（h/slope/gully/macro/micro，不动几何/掩码/沙/水/村），补回密林 carpet+暖调、林内岩噪声破碎、林缘 floorCol；**树影代理默认关**（carpet 生效后整岛代理会把 150–300 m 树冠+山坡一起压暗；`TW_CANOPYPROXY=1` 可开）；冠层暖调 `×vec3(1.14,0.94,1.14)`（参考林偏棕橄榄）；impostor 256px 实测反而伤指标（参考即 128px）→ 保留 128；`TW_CARPET` 保留。**village 31.58→31.03→30.14/0.4745、palms 32.81→31.83→30.88/0.6553、aerial 26.97→26.91/0.4380（SSIM +0.0080）、tLowSun 27.71→27.32/0.5592、swashAbove 31.82→30.60/0.5444**；山坡从裸土灰岩变连续密林+林下暗部。

### 村落与建筑
- 7 chunks / 127,185 verts / 75,073 tris / 14 张 PBR 贴图（`bake_village_maps.mjs` 用参考的 WGSL TextureBaker 烘焙）；**VDA1 vdata trailer 让 107,121 个顶点用上参考的真实 WOOD/HARD 调色板数据**；屋顶檐口锈带/肋法线、逐板漆面色差/clapboard 缝、玻璃/窗帘、Joe's Fish 摊横板墙/深色木；**Wave 12 深化**：檐/廊顶局部遮蔽（门廊 0.42→0.32）、奶油墙提亮（0.71→0.76）、水箱圆柱特判、招牌零梯度采样（0.66→0.81）、Joe 摊 counter 0.21→0.134、**补回参考广场**（茅草市场摊 462 tris/1 draw、彩漆长椅×2、灯柱、木桶×2、围栏；+~3.1k tris）；碰撞 120 boxes / 74 cylinders。**Wave 13 夜间/细节**：补回 boardwalk 3 盏路灯体 + 暖光池（`local_lights.inc` +6 行 → 105 源）、灯笼玻璃夜自发光（`wood.frag` mat 3）、夜 C 门廊铁皮顶 zenith env spec ×0.26（棚带 19,31,51→8,11,20；ref 5,6,9）、C 奶油墙 0.36→0.47、Joe 摊木纹/墙/棚压暗、上坡 3 pathRef 灯；night-village 16.40→**14.59**（SSIM 0.6376→**0.6504**）。**NPC（摊主人物）不做**。**Wave 14 夜景**：拱门灯帽形锥半径修正（亮楔）+ 3 节链下移 0.09 m + 光源同移、拱门桩夜 ×0.52；C+中排奶白 lap 墙夜间 albedo +55%；窗光 (1,.60,.29)×3.4；Joe 摊鱼箱四壁/底→deckK、冰床压暗、背/侧/前板密板化；**night-village 16.40→14.59→13.76/0.6493**、night-beach 34.40/0.6508、night-pier 36.67/0.4756、night-aerial 14.00/0.5423；夜间残差主要是夜空/山脊轮廓/云（占 night-village 误差 54%，非村落；StallKit 贴图未上，NPC 不做）。

### 系统与氛围
- 夜景/月相/星空/窗灯/船灯/路灯/手电（**105 局部灯** = 81 窗 + 6 船 + 18 灯，含 boardwalk 3 盏路灯）、鱼群 18 种/62 群/1996 尾（参考逐字节 bake + prepass 修复）、鸟 33（含落栖/返航/ShadowBlobs）、鲸鱼（breach/尾击/slick/换气 4 资产 7.3 MiB）、螃蟹、海龟/水母等生活层。
- 音频：35 事件 / 16 voices / 9 loops / 3 层环境（surf/wind/gulls）+ 水下闷响（Win32 `waveOut` 3 路混音，参考音频 CC0 转码）。
- App 外壳：keyart 启动页/加载条、HUD、F1 控制表（960 无截断，`H 设置面板`）、拍照模式、**全中文设置面板**（9 页中文 tab + 图标、139 控件；每页 `弹出/关闭`、每个分组 `关闭/弹出`、顶栏 `关闭`/× 收起为 232×46 迷你条 `画质设置 [弹出]`、H 键切换；560 px 宽，960/2560 无截断；`TW_PANELSHOT`/`TW_PANELACT`/`TW_PANELLIST` 可证据化）。
- 玩家：walk/sprint/crouch/jump/swim/dive、上船/掌舵/离船/跳海/上岸、船 1st/3rd 相机、尾迹、碰撞、脚本化测试（`TW_BOARD_TEST`/`TW_DRIVE_TEST`/`TW_MKEYTEST`/`TW_LKEYTEST`）；Wave 14：鼠标灵敏度 0.4–2.5×/反转 X·Y/FOV 60–90/镜头升降平滑/船油门·转向/追尾跟随（默认=现状）、E 0.3s 防连按、step-ashore 0.6s 稳定宽限、Esc 顺序（help→photo→panel→释放鼠标）、H 开面板自动释放鼠标、点击捕获；面板 10 页/167 控件（新「显示」+「操作手感」、每页滚动记忆、滑条 hover/press 反馈、960/1600×900 封顶+滚动、2560 整页无截断）；start 中文提示+键位条、F1 三列 20 行、HUD aqua pill/可开关。

### Wave 15 残余优化（2026-12-17）

- **夜空/夜雾（最大发现）**：`twFog` 错把 `skyIrradiance*night` 的蓝色夜空填充加进空气透视；参考 `AirHaze.js:361-366` 只用 sky LUT（夜 + `skyMoonSky`）。改 `twSkyDome` 并加 twilight 门控（`twNight=0`/`0.0455` 与原式逐位等价）→ **night-village 13.76/0.6493→13.03/0.8481**、**night-aerial 14.00/0.5423→9.03/0.8738**、night-beach 34.19/0.6611、night-pier 36.45/0.5087；白天/日落/云量/星月不动。余下：左上亮夜云位置（mask 平移最佳 +196 px）与远山树剪影；night-beach/pier 海天线/云带位置差。
- **山坡森林**：高日光冠层橄榄暖调 `(0.946,0.78,1.15)`（低日光/夜间门控回 `(1.14,0.94,1.14)`）+ 远冠暗部参数（`canopyImpA`）+ `g_carpetBright 0.9` → **aerial 26.91→26.40/0.4412**、village 29.90/0.4770、palms 30.78/0.6557、swashAbove 30.45/0.5461；`TW_CTINT/TW_CGAIN/TW_CLOW/TW_CHILL/TW_CIMP/TW_CSHD` 可 A/B，`TW_CANOPYPROXY=<maxm>` 选择性代理已实现但默认仍关（收益小且伤 tLowSun）；tLowSun 左山丘仍偏暗（27.56/0.5591，容差内）。aerial 密林暗部覆盖仍少（ref dark 25% vs port ~5%）。
- **海岸**：`bandTone`（foamCol 沿滩：左右 ×0.88、凹段 ×0.66、远右 ×1.02）+ `bandDip` 凹段最终乘色 ×0.60 + `bandEdge`（grazing 限定）；左水带 `leftBay` 压暗因伤 pier（30.67）**回退** → beach **17.91/0.8048**、pier 27.11/0.5098、swashAbove 30.45/0.5461、swashFilm 14.26、waterline 45.69、sunsetWest 31.30/0.7120；白带右段 1500–2100 仍 +12–23R、左水带 +22–32R、卷唇绿 tube/底缘 foam/湿膜未动。
- **村落**：Joe 背墙拆 mat 6（灯侧暖反光）/mat 7（台面、后架、鱼箱、冰床夜 ×0.34），Joe 招牌夜 ×0.10，拱门桩夜 0.52→0.14、拱门侧沙池；夜亮 lap 墙 0.55→0.95、zenith 0.26→0.16；Joe 后墙白天 76→64（≤65 达标），夜拱门桩底 184→120/90/53（ref 118/92/58），C 雨棚 RMSE 10.0→5.7、水箱 4.4→2.8、中排 13.1→12.6、右排 8.6→7.6；+192 tris（101,064 v / 65,053 t），0 新资产/0 新 draw；colliders 120/74。
- **交互/体验**：walker `OpenGL error 'out of memory'` 根因 = 相机跟随卵石场 PebbleField（唯一 DYNAMIC 数组+VBO）→ 改 client-array + 重建前 `count=0` + `dirty()`（修前 246 条 → 0 条；相机走 >1.2m 卵石场不再消失）；`tidewater_settings.ini`（exe 同目录，6 节 29 键，0.8s 防抖自动保存 + 面板保存/恢复默认，`TW_SETTINGS=<path>`/`0`，损坏容错，`--shot`/`--bake-assets` 不读不写，`-Res`/`-Fullscreen`/`TW_*` > 文件 > 默认）；F1 全中文；`TW_PANELACT` 多动作 + 自动翻页/滚动；面板 10 页/167 控件。
- **上游同步**：PR #36 已合并并重排为 `applications/game_tidewater/`；本轮基于 `f524d9a0` 重编验证：补齐 `osgdb_verse_mesh` 插件 CMake 依赖（14 个 `.obj.verse_mesh` 扫描道具，只 build app 也自动带上）、`tools/shot.ps1` 补回 `TW_RES` 透传、自动识别 OSG 3.6.5 插件与本地资产；`download_assets.py` 首次启动自动下载/转换。上游修复已继承：Linux/GCC/GLES 构建、reef zone 越界 hang、`.obj.verse_mesh`、`Global.h` 路径等。

## 快速开始

### 环境

- Windows 10/11 x64（Win32 `waveOut`、GDI+ 面板、DPI 感知、DPI 缩放为 Windows-only 实践；Linux 未验证）
- Visual Studio 2022/2026（MSVC 14.4x/14.5x，实测 VS 18 / 14.51；旧 MinGW-w64 UCRT + Ninja 也可）
- CMake ≥ 3.10、Node.js ≥ 22、ffmpeg（音频/并排图；默认探测 `C:\Program Files\nodejs\ffmpeg.exe`，`FFMPEG` 覆盖）
- OpenSceneGraph 3.6.5（本机 `build/sdk` + `osgPlugins-3.6.5`）与一个可构建桌面配置的 osgVerse 工作树
- 真 GPU（参考抓帧与移植渲染都需要；远程桌面/无 GPU 会失败）

**分支与布局（Wave 15 已同步王锐最新 master `f524d9a0`）**：PR #36 已合并，Tidewater 现在位于 `osgverse/applications/game_tidewater/`（exe `osgVerse_Game_TideWater.exe`；上游重排加了 `download_assets.py` 首次启动自动下载/转换资产，并修了 Linux/GCC/GLES 编译与 reef 越界 hang）。**gitee 分支**：`tidewater` = 完整工作树（`osgverse/` 引擎快照 + 复刻）+ 中文 README/效果图（<https://gitee.com/XiaoXiaowj/osgverse>，默认）；`tidewater-wave15` = Wave 15 的 PR 分支（基于最新 master `f524d9a0`）；**Wave 15 新 PR**：<https://gitee.com/xarray/osgverse/pulls/37>（PR #36 已合并进上游）。GitHub 仓库（仅复刻 overlay，按新布局）：<https://github.com/WmjXiaoJun/tidewater-osg>。

```powershell
# 方式 A：克隆完整工作树（含 osgVerse 引擎快照 + 复刻 + 中文 README/工具/文档/参考静帧）
git clone -b tidewater https://gitee.com/XiaoXiaowj/osgverse.git tidewater
cd tidewater
# 本机把 OSG 3.6.5 装在 build/sdk（或自备 OSG 并把下面命令的 -DOSG_ROOT 换成你的路径）；运行资产见下节

# GitHub overlay 仓库已是新布局（无 osgverse/ 前缀）：applications/game_tidewater、assets/shaders/tidewater、tools/、docs/fidelity 直接拷到 osgVerse 工作树根。
# 方式 B：把复刻部分 overlay 到已有 osgVerse 工作树（≥ f524d9a0；引擎由该工作树提供）
#   osgverse/applications/game_tidewater -> <worktree>/applications/game_tidewater
#   osgverse/assets/shaders/tidewater     -> <worktree>/assets/shaders/tidewater
#   tools/、run_tidewater.ps1             -> <worktree>/ 根目录
#   然后 tools/build.ps1 自动识别 upstream 布局（TW_BUILD_DIR 指定 build 目录；首次自动 configure 需设 OSG_ROOT），
#   或按 applications/game_tidewater/README.md 的 CMake 说明构建。
```

配置一次（见 `osgverse/applications/game_tidewater/README.md` 的 Building；`OSG_ROOT` 换成你的 OSG 安装）：

```powershell
cmake -S osgverse -B build/verse -G "Visual Studio 18 2026" -A x64 `
      -DCMAKE_INSTALL_PREFIX="$PWD/build/verse/sdk" -DOSG_ROOT="$PWD/build/sdk" `
      -DVERSE_BUILD_WITH_QT=OFF -DVERSE_BUILD_WITH_CUDA=OFF
powershell -NoProfile -ExecutionPolicy Bypass -File tools/build.ps1
# BUILD OK exe=... build\verse\bin\osgVerse_Game_TideWater.exe
```

`tools/build.ps1` 会同步 `osgverse/assets/shaders/tidewater/*` 到 `build/verse/shaders/tidewater/` 并构建 `osgVerse_Game_TideWater`；**Wave 15 起 CMake 自动依赖 `osgdb_verse_mesh` 插件**（14 个扫描道具用 `.obj.verse_mesh` 加载；只 build app 也不会再缺道具），`-SyncOnly` 只同步 shader。`tools/shot.ps1` 自动设置 `TW_RES`、`TW_ASSET_DIR` 与 `OSG_LIBRARY_PATH`（OSG 3.6.5 的 `osgPlugins-3.6.5` + exe 旁 `osgPlugins-*`）。

### 运行资产（不入库，自动下载或 Release 包）

运行资产约 **125 MiB**（音频 54 MiB、村落贴图 32.5 MiB、道具 29.1 MiB、鲸鱼 7.3 MiB、云形状 1 MiB、keyart 0.8 MiB；GitHub Release 压缩包约 76 MB）由上游 Tidewater（MIT/CC0）素材转换而来，不随仓库分发。**三种获取方式**：

1. **首次启动自动下载/转换**：上游 `applications/game_tidewater/download_assets.py` 在缺少资产时由程序自动调用（需要 Python 3 + ffmpeg；`TW_PYTHON`/`FFMPEG` 可指定路径；`TW_TIDEWATER_SOURCE` 指向本地参考 checkout 可免下载），转换到 `<exe_dir>/../tidewater`。
2. **本地完整工作树 / Release 包**：`osgverse/applications/game_tidewater/assets/` 已带转换好的资产；或从 GitHub Release 下载 `tidewater-assets-v0.1.0.zip` 解压到该目录。
3. **从上游重新生成**（需要网络与 Node）：`tools/assets/` 的转换脚本（`convert_audio.mjs`、`convert_audio_events.mjs`、`extract_cloudshape.mjs`、`make_whale_assets.mjs`、`repack_props.mjs`、`ui_keyart.mjs`、`bake_village_maps.mjs`）。

细节见 `osgverse/applications/game_tidewater/assets/MANIFEST.md` 与 `tools/README.md`；其余几何/纹理由 C++ 生成器运行时构建到 `gen_cache/`（首次启动较慢，之后走缓存）。

### 运行

```powershell
.\run_tidewater.ps1 -Res 1600x900      # 窗口 1600×900（或 -Res 1920x1080 / 2400x1350 / -Res 1280x720）
.\run_tidewater.ps1 -Fullscreen        # 无边框全屏 2560×1440（F11 / Alt+Enter 即时切换）
# 直接运行：.\build\verse\bin\osgVerse_Game_TideWater.exe
# 完整工作树：run_tidewater.ps1 自动设 TW_ASSET_DIR=osgverse\applications\game_tidewater\assets；
# 上游布局未带资产时走 <exe_dir>/../tidewater 自动下载；也可显式设 TW_ASSET_DIR。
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
RUN.md / TIDEWATER_FIDELITY_PLAN.md   运行手册与 M0–M2 fidelity 计划（与上游 app 目录同名文件一致）
docs/fidelity/                  各工作包报告、QA 验收（m2/acceptance.md §0–§20）、媒体（docs/fidelity/media/）
osgverse/applications/game_tidewater/   移植应用（tidewater_main.cpp + *.inc + gen/ 生成器 + download_assets.py + tools/*_check.cpp）
osgverse/assets/shaders/tidewater/      85 个 GLSL 文件（ocean/terrain/reef/palm/village/post/...）
osgverse/helpers/docs/fidelity/         上游 PR 同款报告（与 docs/fidelity 的 md 同步）
osgverse/                        osgVerse 引擎快照 = xarray/osgverse master f524d9a0 + 复刻
tools/                          build.ps1、shot.ps1、assets/（资产转换）、ref_capture/（参考抓帧+对比）、opensource/（GitHub 打包 / Gitee README）
```

## 开源范围

- **GitHub 开源仓库（仅复刻 overlay，新布局）**：<https://github.com/WmjXiaoJun/tidewater-osg> —— `applications/game_tidewater/`、`assets/shaders/tidewater/`、`tools/`、`docs/fidelity/`（报告+图+视频）；不含 runtime assets、osgVerse/OSG 引擎、`reference/`。
- **上游 osgVerse PR**：<https://gitee.com/xarray/osgverse/pulls/37>（Wave 15，分支 `XiaoXiaowj/osgverse:tidewater-wave15`，基于 `xarray/osgverse` master `f524d9a0`）；PR #36（Wave 14，分支 `tidewater-osg`）已由王锐合并并重排为 `applications/game_tidewater`。
- **gitee 完整工作树 + 中文 README/效果图**：<https://gitee.com/XiaoXiaowj/osgverse>（默认分支 `tidewater` = 完整工作树 + 中文 README/效果图，图片用 Gitee raw 绝对地址；`tidewater-wave15` = Wave 15 PR 分支）。
- 构建说明：`tidewater` 分支 / 本仓库按上面「快速开始」；PR 分支按 osgVerse 标准 CMake（或 `applications/game_tidewater/README.md`），`tools/build.ps1`/`shot.ps1`/`run_tidewater.ps1` 自动识别两种布局。
- 参考项目：<https://github.com/dgreenheck/tidewater>（MIT）。

## 许可与致谢

- 本复刻代码/文档：MIT（`LICENSE`）。
- 上游 [Tidewater](https://github.com/dgreenheck/tidewater)（MIT, © 2026 DRG Software Solutions LLC）：场景、算法、数据、面板、验收基准；音频（Freesound CC0）、Poly Haven CC0 扫描道具、Rocketbox 角色（MIT）、OFL/Apache 字体等见上游 `CREDITS.md`。
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse)（MIT, © 2023-2025 Wang Rui）与 [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph)（OSGPL）。
- 详见 `NOTICE.md`。

﻿﻿## 已知限制 / 路线图

- **60 fps 口径（Wave 15 最终 exe，QA 无并发负载）**：**2560×1267 `--shot`**：avg 20/20 ≥60、EMA 19/20 ≥70（仅 night-aerial 63.70/67.74）；**交互全屏 2560×1440**：avg 20/20 ≥60（最低 night-aerial 68.94）、**EMA 20/20 ≥70（最低 night-aerial 70.19；tLowSun 78.23、aerial 81.59、sunGlitter 91.09）**；1600×900 抽查见 QA §20。`TW_RENDERWARM=4`（冷启动预热）、交互 prepass 半频（`TW_PERF=0` 回退；运动时 SceneCopy/NormalDepth 晚 1 帧）、树影代理默认关；`TW_VSYNC=1` 本机约 46 avg（present-bound）。同 exe + 同 shader 树下 960 hash 才可复现；跨 build 的 shader 同步会改像素。
- **近似项**：TAAU 默认 0（`TW_TAAU=1` 可选）；GTAO 为 beauty 内手写 horizon AO；AirHaze 为屏幕空间 + 云透射率；MotionBlur 无 velocity buffer；无 3D 云体积渲染（用参考云形状/天气场 march）。
- **画面残余（Wave 15 后）**：夜空——night-village 13.03/0.8481（剩余主要是左上亮夜云位置，最佳 mask 平移 +196 px，与远山树剪影；SSIM 已从 0.6493 大幅提升）、night-beach 34.19/0.6611、night-pier 36.45/0.5087（RMSE 余量来自海天线/云带位置差 ~20–40 px）；aerial 26.40/0.4412（密林暗部覆盖 ref 25% vs port ~5%；aerial 深水 G/B 偏低）；tLowSun 27.56/0.5591（左山丘仍偏暗，容差内 +0.24）；sunset 12.00/0.8372、sunsetWest 31.30/0.7120（容差内轻微回退）；海岸——白带右段 1500–2100 仍 +12–23R、右侧卷唇/绿 tube 未做、左水带 x0–900 +22–32R（`leftBay` 因伤 pier 回退）、底缘 foam 仍稀、湿膜 40m 单次投影；Joe 灯侧墙仍 56 vs 88、冰/台面 41 vs 22、C 远窗暗墙；sunFlare +27R；canopy 远冠/impostor 偏软（参考即 128px/3 帧）；swashAbove 残差为棕榈林覆盖 ~2×（需几何/密度）；水面 600–640 暗浪面结构未改。
- **交互**：walker `GL OOM` 已修（PebbleField client-array；0 条）；`tidewater_settings.ini` 持久化已做（6 节 29 键）；F1 全中文、`TW_PANELACT` 多动作；未解：合成 PostMessage 发过 Esc 后再发按键不生效（`TW_PANEL=0` 也复现，真键盘待测）；交互全屏 rs0.8 为 2048×1152 上采样（`TW_RENDERSCALE=1` 全尺寸，帧率降）；非 16:9 桌面/多显示器未细测；非默认船手感仅 CSV A/B（油门 0.6→4.66m、转向 0.6→0.079rad、追尾 3.0→eye 0.049m、镜头平滑 2.5）。
- **M3 不做**：钓鱼循环、交易/商店、存档、背包、小地图、角色完整动画；**NPC 摊主人物不做**。
- **面板**：10 页 / 167 控件（参考 6/47），全中文 + 每页/每组弹出/关闭 + 迷你条 + 显示/手感/配置文件组；960×540/1600×900 封顶+滚动、2560×1440 整页无截断。
- 最新整包验收：`docs/fidelity/m2/acceptance.md` §20（Wave 15：**0 项 RMSE/SSIM 超阈值回归、5 机位改善、15 容差内**；37/37 断言、fish_check、board+drive、F1/面板/全屏/设置持久化/walker OOM=0），最终 exe **17:47:31 / 3,430,400 B / sha256 `0A4714CF…12496B`**；报告 `docs/fidelity/m2/{coast6,night6,forest6,village6,ux6}.md` + `acceptance.md` §20；同步上游 `f524d9a0` 说明见 §20.1。
- **平台**：Windows-only 实践（Win32 waveOut/GDI+/DPI/无边框窗口/F11）；Linux/macOS 未验证（上游已修 GCC/GLES 构建，但未实机跑）。

更细的缺口与风险（QA R1–R8）见 `docs/fidelity/m2/acceptance.md` §8/§15/§16/§18。

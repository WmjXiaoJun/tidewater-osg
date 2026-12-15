# Tidewater · osgVerse 复刻版

> 把 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，用 **C++17 + OpenSceneGraph + osgVerse** 复刻成原生桌面程序。
>
> 范围：**M0–M2**（参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互）；**不做 M3 游戏层**（钓鱼循环、交易/商店、存档、背包、小地图等）。
>
> **当前交付：Wave 14**（2026-12-15；最终 exe **16:17:52 / 3,392,512 B / sha256 `8915CAA5…953CD5E4`**；960 hash `C6E34049…6AFAF9`）；整包验收见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §19；上游 osgVerse PR：[xarray/osgverse#36](https://gitee.com/xarray/osgverse/pulls/36)；gitee 中文 README+图：<https://gitee.com/XiaoXiaowj/osgverse>（默认分支 `tidewater`）。

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## 效果图

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **村落与栈道** — 14 张烘焙贴图、7 个村落 chunk、77 栋/段建筑与门廊/屋顶/招牌；棕榈、芭蕉、龟背竹、蕨与草甸 | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **栈桥与浅滩** — 折射/SSR/Snell 窗、逐像素海床、back-reef 海草草甸、湿沙与浪花 |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **俯瞰海湾** — 地形/山体/森林/canopy 代理、海湾礁石、潮汐与水体吸收 | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **棕榈林** — 233 棵棕榈 + 268 棵幼棕榈、14 叶冠 + 远 LOD、alpha-cutout 阴影、风摆 |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **低太阳/黄金时刻** — 17.6h 基准机位、bench EV 校准、长阴影与暖光 | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **水线** — 半分辨折射源、近平面水体、泡沫/浪脊与水下/水上过渡 |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **水下** — Snell 窗、水下雾/吸收、礁石与海床、鱼群 62 群/1996 尾 | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **夜景** — 105 个局部灯（81 窗 + 6 船 + 18 灯）、栈道灯暖光池、拱门灯笼/窗光、月光、手电、夜间曝光 |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **船与尾迹** — 船体 PBR/玻璃/航灯、WakeSim 尾迹/曝气、追尾相机 | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App 外壳** — keyart 启动页（中文提示+键位条）、HUD、F1 控制表、拍照模式 |
| ![panel](docs/fidelity/media/screenshots/12-panel-cn.jpg) **中文设置面板** — 10 页/161 控件：显示（分辨率/全屏/VSync/HUD/帧率浮层）+ 操作手感（灵敏度/反转/FOV/油门·转向/追尾） | ![fs](docs/fidelity/media/screenshots/16-fullscreen-start.jpg) **全屏 2560×1440 启动页** — F11 / Alt+Enter 即时切换全屏↔窗口；99 fps 全屏游玩 |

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

![fullscreen](docs/fidelity/media/screenshots/15-fullscreen.jpg)

## 视频

- [船尾迹 + 追尾相机（6 s，1280×720，60 fps）](docs/fidelity/media/boat_wake_6s.mp4)
- [栈道→沙滩步行（5 s，1280×720，60 fps）](docs/fidelity/media/beach_walk_5s.mp4)

> 视频由 `TW_SEQ` 逐帧序列（`tools/shot.ps1`）在 Wave 14 最终 exe 上重录、ffmpeg 编码；画面为默认 `renderScale 0.8 + TAA + FFT/3 + OMP passive + vsync off`。

﻿## 对拍与验收（M0–M2）

参考静帧来自上游 Tidewater 的真实 WebGPU 抓帧（23 个参考机位 + 夜景/水下，`tools/ref_capture/`），复刻端用确定性 `--shot`（固定 `dt=1/60`、warm-up 120 帧、capture frame 120、`T0=0.26`）在 **2560×1267** 下逐像素对拍（RMSE / SSIM / 均值差 / 直方图 L1）。

**20 个验收机位（最终 exe 16:17:52，Wave 14，详见 [docs/fidelity/m2/acceptance.md](docs/fidelity/m2/acceptance.md) §19）**：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **18.21 / 0.8054** | pier | **27.35 / 0.5092** |
| village | **30.14 / 0.4745** | aerial | 26.91 / 0.4380 |
| palms | **30.88 / 0.6553** | sunGlitter | 36.92 / 0.4671 |
| tLowSun | **27.32 / 0.5592** | sunFlare | 53.20 / 0.8266 |
| waterline | 45.69 / 0.6273 | swashAbove | **30.60 / 0.5444** |
| swashFilm | **14.25 / 0.7931** | sunset | 11.76 / 0.8379 |
| sunsetWest | 31.18 / 0.7124 | boatHelm | **28.38 / 0.5328** |
| boatFish | **58.49 / 0.3703** | under | 35.60 / 0.5124 |
| night-beach | 34.40 / 0.6508 | night-pier | 36.67 / 0.4756 |
| night-village | **13.76 / 0.6493** | night-aerial | 14.00 / 0.5423 |

- **Wave 14（最终 exe 16:17:52；相对 Wave 13）**：**9 机位明显改善、0 项 SSIM 超阈值回归、0 项 RMSE 超阈值回归** —— beach 19.12→**18.21/0.8054**（−0.91/+0.0018；白带加厚+沿滩强弱、浅水反射压暗、保留太阳眩光）、pier 28.16→**27.35/0.5092**（−0.82）、village 31.03→**30.14/0.4745**（−0.89/+0.0056）、palms 31.83→**30.88/0.6553**（−0.95）、swashAbove 31.82→**30.60/0.5444**（−1.22/+0.0043）、swashFilm 14.82→**14.25/0.7931**（−0.57）、boatHelm 30.05→**28.38/0.5328**（−1.67）、boatFish 60.08→**58.49/0.3703**（−1.58）、night-village 14.59→**13.76/0.6493**（−0.83；SSIM −0.0011：夜空/山脊/云占 54% 误差，非村落；非天空区 SSIM 0.7698）；aerial 26.97→26.91/0.4380（SSIM +0.0080）、tLowSun 27.71→**27.32/0.5592**（+0.0052）、sunGlitter 37.12→**36.92/0.4671**（−0.20/+0.0060；lead sun-glint gate 修掉 +0.94 回归）、night-beach 34.78→34.40/0.6508、night-pier 36.78→36.67/0.4756、waterline 45.84→45.69、sunset 12.07→11.76、sunsetWest 31.26→31.18/0.7124、sunFlare/under 不变、night-aerial 13.91→14.00/0.5423（−0.0004 容差内）。
- **37/37 系统断言 PASS**：fish 62 群/1996 尾 + `fish_check` 逐字节 PASS、audio 35/35 事件 + 16 voices + 9 loops、birds 33、rocks 366、debris **748**、pebbles 278、props 14（64,861 tris）、village maps 14/14、**veg 65,383 株（palm 233 / young 268 / canopy 18,343；树影代理默认关，`TW_CANOPYPROXY=1` 可开）**、colliders 120/74、shadow cascades 4096/2048/2048²、hill shadow、**local lights 105（81 窗 + 6 船 + 18 灯）**、TAA 链、Reef 1,944,815 verts、Ocean rings 791 等。
- **功能闭环**：board（walk→deck→helm→chase→leave→**step ashore→walk**→board；E 0.3s 防连按、step-ashore 0.6s 宽限）、drive（1.9–2.1 m/s、jump overboard→swim、splash、尾迹）、MKEY/LKEY/TKEY/PANELKEY、HUD/提示、F1 控制表（三列 20 行）、拍照模式、shell 启动页（中文提示+键位条）；**全屏/分辨率**：F11 / Alt+Enter 即时切换全屏↔窗口、`-Fullscreen`/`TW_FULLSCREEN=1`、面板窗口分辨率 5 档、垂直同步运行时切换；**面板** 10 页/161 控件（新「显示」+「操作手感」：灵敏度/反转 X·Y/FOV/镜头平滑/油门·转向/追尾/恢复默认）。
- **确定性**：960×540 默认两次运行逐字节一致 **`C6E3404911DAEE02CA27803D2C57EDF74EFEB46F7FAEF9B91EB19A98A46AFAF9`**（Wave 14；`TW_RENDERWARM=0`/`TW_PERF=0` 同 hash；`TW_SHORE_OFF=0`/`TW_NOBRK=1`/`TW_CANOPYPROXY=1`/`TW_CARPET=0` 均可 A/B 复现不同结果）；`TW_FFT_EVERY=1/2`、`TW_VSYNC=1`、`TW_EV_BENCH=0` 不改变静帧；`TW_FOV=85`/`TW_MOUSESENS=2`/`TW_INVERTY=1` 按预期改变输入/取景。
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
- 玩家：walk/sprint/crouch/jump/swim/dive、上船/掌舵/离船/跳海/上岸、船 1st/3rd 相机、尾迹、碰撞、脚本化测试（`TW_BOARD_TEST`/`TW_DRIVE_TEST`/`TW_MKEYTEST`/`TW_LKEYTEST`）；Wave 14：鼠标灵敏度 0.4–2.5×/反转 X·Y/FOV 60–90/镜头升降平滑/船油门·转向/追尾跟随（默认=现状）、E 0.3s 防连按、step-ashore 0.6s 稳定宽限、Esc 顺序（help→photo→panel→释放鼠标）、H 开面板自动释放鼠标、点击捕获；面板 10 页/161 控件（新「显示」+「操作手感」、每页滚动记忆、滑条 hover/press 反馈、960/1600×900 封顶+滚动、2560 整页无截断）；start 中文提示+键位条、F1 三列 20 行、HUD aqua pill/可开关。

## 快速开始

### 环境

- Windows 10/11 x64（Win32 `waveOut`、GDI+ 面板、DPI 感知、DPI 缩放为 Windows-only 实践；Linux 未验证）
- Visual Studio 2022/2026（MSVC 14.4x/14.5x，实测 VS 18 / 14.51；旧 MinGW-w64 UCRT + Ninja 也可）
- CMake ≥ 3.10、Node.js ≥ 22、ffmpeg（音频/并排图；默认探测 `C:\Program Files\nodejs\ffmpeg.exe`，`FFMPEG` 覆盖）
- OpenSceneGraph 3.6.5（本机 `build/sdk` + `osgPlugins-3.6.5`）与一个可构建桌面配置的 osgVerse 工作树
- 真 GPU（参考抓帧与移植渲染都需要；远程桌面/无 GPU 会失败）

本仓库是**完整工作树布局**：`osgverse/`（osgVerse 引擎快照 + 复刻）、`tools/`、`docs/`、`refshots/`，可直接按下面命令构建；也可只把复刻部分 overlay 到自己的 osgVerse 工作树（方式 B）。**gitee 分支**：`tidewater` = 完整工作树 + 中文 README/效果图（<https://gitee.com/XiaoXiaowj/osgverse/tree/tidewater>）；`tidewater-osg` = 给王锐上游的干净 PR 分支（`xarray/osgverse` 最新 master + 仅移植，<https://gitee.com/xarray/osgverse/pulls/36>；构建按 osgVerse 标准 CMake 或该分支 `applications/tidewater_demo/README.md`）。

```powershell
# 方式 A：克隆完整工作树（含 osgVerse 引擎快照 + 复刻 + 中文 README/工具/文档/参考静帧）
git clone -b tidewater https://gitee.com/XiaoXiaowj/osgverse.git tidewater
cd tidewater
# 本机把 OSG 3.6.5 装在 build/sdk（或自备 OSG 并把下面命令的 -DOSG_ROOT 换成你的路径）；运行资产见下节

# 方式 B：把复刻部分 overlay 到已有的 osgVerse 工作树（引擎由该工作树提供）
#   osgverse/applications/tidewater_demo -> <worktree>/applications/tidewater_demo
#   osgverse/assets/shaders/tidewater     -> <worktree>/assets/shaders/tidewater
#   tools/、docs/、run_tidewater.ps1      -> <worktree>/ 根目录
#   然后 tools/build.ps1 自动识别 upstream 布局（TW_BUILD_DIR 指定 build 目录；首次自动 configure 需设 OSG_ROOT），
#   或直接按 applications/tidewater_demo/README.md 的 CMake 说明构建。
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
docs/fidelity/                  各工作包报告、QA 验收（m2/acceptance.md §0–§19）、媒体（docs/fidelity/media/）
osgverse/applications/tidewater_demo/   移植应用（tidewater_main.cpp + *.inc 含 window.inc/panel.inc + gen/ 生成器 + tools/*_check.cpp）
osgverse/assets/shaders/tidewater/      85 个 GLSL 文件（ocean/terrain/reef/palm/village/post/...）
tools/                          build.ps1、shot.ps1、assets/（资产转换）、ref_capture/（参考抓帧+对比）、opensource/（打包）
```

## 开源范围

- **GitHub 开源仓库（仅复刻部分）**：<https://github.com/WmjXiaoJun/tidewater-osg> —— 代码/着色器/工具/文档/效果图/视频；不含上游 `reference/`、运行资产、osgVerse/OSG 引擎。
- **上游 osgVerse PR（王锐）**：<https://gitee.com/xarray/osgverse/pulls/36> —— 基于 `xarray/osgverse` master 的干净分支 `XiaoXiaowj/osgverse:tidewater-osg`（仅 Tidewater 移植 + 1 行 CMake；PR 可合并）。
- **gitee 完整工作树 + 中文 README/效果图**：<https://gitee.com/XiaoXiaowj/osgverse>（默认分支 `tidewater` = 完整工作树 + 中文 README/效果图，图片用 Gitee raw 绝对地址；`tidewater-osg` 分支 = PR 干净分支，上游最新 master + 仅移植）。
- 构建说明：`tidewater` 分支 / 本仓库按上面「快速开始」；PR 分支按 osgVerse 标准 CMake（或 `applications/tidewater_demo/README.md`），`tools/build.ps1`/`shot.ps1`/`run_tidewater.ps1` 会自动识别两种布局。
- 参考项目：<https://github.com/dgreenheck/tidewater>（MIT）。

## 许可与致谢

- 本复刻代码/文档：MIT（`LICENSE`）。
- 上游 [Tidewater](https://github.com/dgreenheck/tidewater)（MIT, © 2026 DRG Software Solutions LLC）：场景、算法、数据、面板、验收基准；音频（Freesound CC0）、Poly Haven CC0 扫描道具、Rocketbox 角色（MIT）、OFL/Apache 字体等见上游 `CREDITS.md`。
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse)（MIT, © 2023-2025 Wang Rui）与 [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph)（OSGPL）。
- 详见 `NOTICE.md`。

﻿## 已知限制 / 路线图

- **60 fps 口径**：**2560×1267 `--shot`**：avg 20/20 ≥60、EMA 19/20 ≥70（仅 night-aerial 64.55/68.80；其稳态渲染+FFT ~15.7 ms/帧）；**交互全屏 2560×1440**：avg 20/20 ≥60、**EMA 20/20 ≥70**（最低 night-aerial 69.97/70.91）；1600×900 窗口 night-aerial 69.83/70.60、tLowSun 78.58/80.56。`TW_RENDERWARM=4`（冷启动预热）、交互 prepass 半频（`TW_PERF=0` 回退；运动时 SceneCopy/NormalDepth 晚 1 帧）、树影代理默认关；`TW_VSYNC=1` 本机约 46 avg（present-bound）。
- **近似项**：TAAU 默认 0（`TW_TAAU=1` 可选）；GTAO 为 beauty 内手写 horizon AO；AirHaze 为屏幕空间 + 云透射率；MotionBlur 无 velocity buffer；无 3D 云体积渲染（用参考云形状/天气场 march）。
- **画面残余**：海岸——白带右段仍偏亮（1300–2300 现 191–209 vs ref 152–176，coverage 饱和）、右侧卷唇/绿 tube 未做、水带左端 pier 下仍 +40–50R、底缘 foam 线仍偏稀、湿膜倒影仍 40 m 单次投影（近/远/遮挡不完整）；夜空/山脊轮廓/云占 night-village 误差 54%（非村落；非天空区 SSIM 0.7698）、night-village SSIM 0.6493（vs W13 0.6504，−0.0011）；aerial 密林在代理关后局部偏亮偏绿（+13..+15）、aerial 深水 G/B 偏暗（26.91/0.4380）；tLowSun 左山丘偏暗偏绿、ΔG −8.5；sunFlare +27R；Joe 后墙仍偏亮（无 NPC 遮挡，StallKit 贴图未上）、夜拱门桩底部/暗沙残差；canopy far/impostor 仍偏软（参考即 128px/3 帧）；水面 600–640 水带暗浪面结构与卷唇（需改 shore 浪剖面/几何，本轮未动）。
- **交互**：walker 路径每帧 `OpenGL error 'out of memory'` 日志（仅 walker/`TW_WALKER=1`；静态机位/`--shot` 默认 0 条；fps/画面/截图正常；`TW_GLDBG=1` 无高严重度；疑似 lifeViewer/wildlife/audio 某项 GL 资源，非窗口/面板/本轮引入，待后续排查）；设置持久化（`tidewater_settings.ini`）未做；船油门/转向/追尾/镜头平滑仅默认值验证；交互全屏 + rs0.8 为场景 2048×1152 上采样（`TW_RENDERSCALE=1` 可全尺寸，帧率下降）；非 16:9 桌面/多显示器未细测。
- **M3 不做**：钓鱼循环、交易/商店、存档、背包、小地图、角色完整动画；**NPC 摊主人物不做**。
- **面板**：10 页 / 161 控件（参考 6/47），全中文 + 每页/每组弹出/关闭 + 迷你条 + 显示/手感页；960×540/1600×900 封顶+滚动、2560×1440 整页无截断。
- 最新整包验收：`docs/fidelity/m2/acceptance.md` §19（Wave 14：9 机位改善、0 项 RMSE/SSIM 超阈值回归、37/37 断言、fish_check、board+drive、F1/面板/全屏/手感、新 env 冒烟），最终 exe **16:17:52 / 3,392,512 B / sha256 `8915CAA5…953CD5E4`**；报告 `docs/fidelity/m2/{coast5,night5,forest5,perf4,ux5}.md` + `acceptance.md` §19。
- **平台**：Windows-only 实践（Win32 waveOut/GDI+/DPI/无边框窗口/F11）；Linux/macOS 未验证。

更细的缺口与风险（QA R1–R8）见 `docs/fidelity/m2/acceptance.md` §8/§15/§16/§18。

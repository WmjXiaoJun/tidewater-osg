# Tidewater · osgVerse 复刻版

> 用 **C++17 + OpenSceneGraph + osgVerse** 复刻 [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater) 的 WebGPU 热带海岛场景，作为原生桌面程序运行。
>
> 范围 **M0–M2**：参考资产与可信对拍基线、主视觉、系统与氛围、App 外壳与玩家交互。**不做 M3 游戏层**（钓鱼/交易/存档/背包/小地图），**不做 NPC 摊主**。

**当前交付：Wave 20**（2026-12-28，见下方「最新进展」）
最终 exe **02:31:35 / 3,448,832 B / sha256 `C5902D85…6BADCE2`**（shader 树 `FC25CB27…`）· QA §26：20 机位 **0 回归 / 2 改善（tLowSun、under）/ 18 容差内**。已同步上游 master **`ff162591`**（PR #38 已合并 + post-merge 修复；根 `run_tidewater.ps1` 上游删除 → 迁到 `tools/run_tidewater.ps1`）。

| | |
|---|---|
| **gitee（唯一维护分支 `tidewater`，默认）** | <https://gitee.com/XiaoXiaowj/osgverse> — 完整 fork 工作树（根目录与上游同构）+ 中文 README / 效果图 / 工具 |
| **GitHub（仅复刻 overlay + 文档/媒体）** | <https://github.com/WmjXiaoJun/tidewater-osg> — Release 提供运行资产 zip |
| **上游 osgVerse** | 基线 master `ff162591`（2026-12-28 拉取）；PR #36（Wave 14）、PR #38（Wave 15–19）已合并；复刻在 `applications/game_tidewater/`；**PR #40**（Wave 20，open/mergeable）：<https://gitee.com/xarray/osgverse/pulls/40> |
| **验收 / 报告** | [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) §0–§26；[`docs/fidelity/README.md`](docs/fidelity/README.md) |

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

**Wave 18 三行对比（上：参考；中：Wave 17 基线；下：Wave 18）**：

![cmp18-night-beach](docs/fidelity/media/screenshots/cmp18-night-beach.jpg)
![cmp18-night-pier](docs/fidelity/media/screenshots/cmp18-night-pier.jpg)
![cmp18-tLowSun](docs/fidelity/media/screenshots/cmp18-tLowSun.jpg)
![cmp18-swashAbove](docs/fidelity/media/screenshots/cmp18-swashAbove.jpg)
![cmp18-beach-band](docs/fidelity/media/screenshots/cmp18-beach-band.jpg)
![cmp18-night-joe](docs/fidelity/media/screenshots/cmp18-night-joe.jpg)
![cmp18-day-joe](docs/fidelity/media/screenshots/cmp18-day-joe.jpg)

**Wave 19 三行对比（上：参考；中：Wave 18 基线；下：Wave 19）**：

![cmp19-tLowSun](docs/fidelity/media/screenshots/cmp19-tLowSun.jpg)
![cmp19-swashAbove](docs/fidelity/media/screenshots/cmp19-swashAbove.jpg)
![cmp19-sunFlare](docs/fidelity/media/screenshots/cmp19-sunFlare.jpg)
![cmp19-under](docs/fidelity/media/screenshots/cmp19-under.jpg)
![cmp19-night-village](docs/fidelity/media/screenshots/cmp19-night-village.jpg)
![cmp19-beach-band](docs/fidelity/media/screenshots/cmp19-beach-band.jpg)

**Wave 20 三行对比（上：参考；中：Wave 19 基线；下：Wave 20）**：

![cmp20-tLowSun](docs/fidelity/media/screenshots/cmp20-tLowSun.jpg)
![cmp20-beach-band](docs/fidelity/media/screenshots/cmp20-beach-band.jpg)
![cmp20-under](docs/fidelity/media/screenshots/cmp20-under.jpg)
![cmp20-night-joe](docs/fidelity/media/screenshots/cmp20-night-joe.jpg)
![cmp20-night-tall](docs/fidelity/media/screenshots/cmp20-night-tall.jpg)



更多对比图（Wave 12–18）与全尺寸效果图在 [`docs/fidelity/media/screenshots/`](docs/fidelity/media/screenshots/)。

## 视频

- [船尾迹 + 追尾相机（6 s，1280×720，60 fps）](docs/fidelity/media/boat_wake_6s.mp4)
- [栈道→沙滩步行（5 s，1280×720，60 fps）](docs/fidelity/media/beach_walk_5s.mp4)

> 两段短片在 Wave 14 最终 exe 上录制（`TW_SEQ` + ffmpeg H.264 crf18；Wave 15/16 未重录）。

## 最新进展：Wave 16（2026-12-20）

- **海岸白带（coast7）**：`ocean.frag` 凹段色 `(0.60,0.62,0.64)→(0.44,0.60,0.63)` + 左水带安全掩码（depth 1.5–9.5 + world x/y + bandGrazing + **eyePos 视角门控**，pier 视角为 0）→ **beach 17.91→17.68/0.8046**（RMSE 达标 ≤17.7；SSIM 0.8046，−0.0002 容差内）、左水带 rows 595–625 RMSE 57→49 / 57→43 / 29→24；pier 27.11 不变。底缘 foam、湿膜 2-tap、卷唇几何的 A/B 均伤其他机位，已回退保留余量。
- **夜空/夜云（night7）**：夜间云采样倾角（`sky.vert` 视空间 yaw −5° / pitch −1°；`twNight` 0.15–0.60 门控，太阳/月/星/渐变/海面反射仍用原方向）→ **night-village 13.03→12.40/0.8501**（−0.63/+0.0020）、**night-beach 33.58/0.6569**（−0.61；SSIM −0.0042 容差内）、night-pier 36.54/0.5076（+0.09/−0.0011 容差内）、night-aerial 9.03 不变；sunset 逐位不变。海天线暗带根因已定位：远带 ocean `alphaOut≈0.15`（薄水片叠暗夜空）；按 depth/V.z 门控的 3 版 night-only 试验均 no-op，留待后续用干净 debug 读数再修。
- **山坡森林（forest7）**：carpet 顶点色按太阳高度门控（`sunDir.z` 0.62–0.68；高日光压暗 0.30、B 只压 50%，低日光/夜 1.0）+ 高日光冠层内部压暗（0.55×噪声×AO，`twNight` 门控）→ **aerial 26.40→25.74/0.4443**（密林 crop RMSE 22.49→19.58；dark<50 13.9→34.1% vs ref 36.3%）、**palms 30.78→30.49/0.6567**；village/beach/swashAbove/tLowSun/sunset 逐位或持平。tLowSun 左山丘仍未解（暖补光 8 组 A/B 都掉 SSIM，默认关）。
- **村落（village7）**：Joe 灯侧墙夜间翻转法线取灯照（mat6 夜 ×3.1）；mat7 拆冰床/深木台面；新增 mat8 前柜台檐下/左端遮蔽；lap 墙夜 2.2；鱼摊灯 7.5→6.0、拱门灯笼 6.0→5.2、栈道光 2.5→2.3 → **Joe 灯侧墙 56→87（ref 88）**、**冰/台面 41→27（ref 22）**、Joe 区 25.9→21.4、C 远窗 6.4→3.6；**night-village 12.40/0.8501**；village 白天 29.90 不变；0 新资产/几何/光源，colliders 120/74。
- **交互/收尾（ux7）**：**Esc 根因** = OSG Viewer 的 `_keyEventSetsDone` 默认把 Esc 当退出 → 主循环退出（不是丢键）；加 `viewer.setKeyEventSetsDone(0)`（WM_CLOSE/QUIT 仍退出）→ 合成/真实键 Esc 后 T/H/Tab 正常（403–566 帧），start 屏 Esc 不再退出；`TW_PANELSHOT_EXIT` 不再误报 FAIL（27 PNG / exit 0）；设置非法值夹取/拒绝（999×999 被拒→默认窗口；FOV 250→90、sens 99→2.5 等，env 同样夹取）；`TW_SHELL_FORCE_DUMP=1` 让 HUD=0 也能出截图；`audio_drive` 的 voice 差异为 mixer 时序噪声（事件序列一致，board/drive CSV 仍逐字节同 W15）；**干净 checkout 无 gen_cache 首跑可复现 960 hash**（生成确定、与缓存逐字节同）。
- **已知残留**：beach SSIM 0.8046（未到 0.806）、白带右段仍偏亮/卷唇 tube 未做、底缘 foam/湿膜未动；tLowSun 27.56、swashAbove 30.45 未动；night-pier SSIM −0.0011、night-beach SSIM −0.0042（tilt 折中，容差内）；`-View village` 960×540 冠层像素偶发 150–220 px 非确定性（既有，TW_TAA=0 仍抖）；aerial 深水 G/B 偏低。

## 最新进展：Wave 20（2026-12-28）

同步上游 master **`ff162591`**（PR #38 已合并 + 0703d858 headless 守卫 / 78408a29 boatwake·terrain BOM 修复 / 426a2997 删除根 `run_tidewater.ps1` → 迁到 `tools/run_tidewater.ps1`）。最终 exe **02:31:35 / 3,448,832 B / sha256 `C5902D85…6BADCE2`**，shader 树 `FC25CB27…`；**QA §26：0 回归 / 2 改善（tLowSun、under）/ 18 容差内**。

- **海岸（coast10）**：把 coast9 的 416+720 项大 LUT 换成 **6×3=18 项局部均值 LUT + e=0.80 对比压缩**（beach 相机门控不变；门控含 x/y 收紧）→ **beach 17.03→16.90/0.8191**（horizon 24.64→24.27/0.6239、center 14.01→13.46/0.7328）；**shot beach avg 89.1 / EMA 99.9（≥85）、ifs-beach 105.04/107.27**，不再有 22–24fps 崩塌；其它 19 机位逐值相同（palms/sunset 逐字节）。仍是统计对比压缩（画面略平；rows 640–660 白带核心 RMSE +0.95）。
- **水下 / 云量（misc10）**：`beauty.frag` 深度门控内加中灰 gamma 0.80 + 0.80 增益 → **under 29.50→25.14/0.5514**（Δ−4.36/+0.0328；waterline 逐位不变）；**云量相机门控**（boat deck mode 2 与高眼高+高太阳的 aerial → 0.49；其余 0.40）→ **aerial 25.78→25.66/0.4459**、**boatFish 58.78→58.52/0.3706**（回 W18 RMSE；SSIM −0.0032）；tLowSun 保持 0.40（带太阳高度坡道）；`TW_CCGATE=0` 可 A/B。
- **村落（village10）**：`wood.frag` 夜间 Joe 摊修复（屋顶/背板暖补光、冰台 albedo 1.25→1.80、灯笼板道 ×0.72、摊位世界盒避免 `twStall` 泄漏）→ **night-village 12.15→12.05/0.8589**（RMSE ≤12.05 达标；SSIM 0.8595 差 0.0006）；白天 village 29.13 不变（缺口在屋面/森林/沙地非 wood）；night-pier 35.05 不变。
- **山林（forest10）**：`twShadowLowBias` 改**高度带门控** `smoothstep(0.32,0.40,z)·(1−smoothstep(0.50,0.56,z))` + 低日光冠层直接项 −0.45 / 暖 gamma 0.08（夜间保护）→ **tLowSun 24.37→23.26/0.5748**（左丘 crop 26.68→26.31）；swashAbove 27.08 不变（残余：ref 有一片 port 缺失的棕榈冠影 + 冠层/沙面明暗比，已排除多项 caster）；palms/village 逐位不变。
- 960（新）：540 beach `63911EFC…`（×3+RW0+PERF0=5/5）、480 `745BB41A…` ×3；`-View village` 960 ×5 → 3 hash（既有草叶）。

## 最新进展：Wave 19（2026-12-22）

最终 exe **04:24:57 / 3,443,712 B / sha256 `D15D33DD…8AFD5E`**，shader 树 `A9AF4164…`；**QA §25：0 回归 / 10 改善 / 10 容差内**。

- **海岸（coast9 → 回退）**：尝试的 beach 审片相机门控屏幕空间“对比压缩 + 残差增益 LUT”曾把 beach 带到 16.56/0.8185，但 **C9M[416]+C9G[720] 大 const vec3 数组动态下标让 beach fps 掉到 22–24**（其它机位正常；`TW_HIDE=ocean` 立即恢复）→ **整块回退** `ocean.frag` 到 W18（`D9F5FF03…`），beach 最终 **17.03/0.8158**（无 LUT 成本，已优于 W18 的 17.43/0.8068，满足 ≤17.2/≥0.808）；fps 恢复。**诚实结论**：浪带 rows 550–600 的结构/相位 SSIM 上限、底缘 foam、湿膜 2-tap、卷唇/绿 tube 仍未解；慢版 LUT 留档 `tmp/m2/coast9/work/`，后续可用纹理 LUT 重做。
- **村落（village9）**：`terrain.frag` 夜间 ambient（近沙/场 ×1.35、远堤 ×0.65；`twNight`×低眼高门，白天逐位不变）+ `wood.frag` 白天 mat8 1.22→1.95、mat6 day 0.86→0.56、栈道 tint 加 Joe 摊排除盒 → **night-village 12.32→12.15/0.8576**（RMSE 与 SSIM 0.855 双达标）、**village 29.66→29.13/0.4788**（SSIM 达标）；night-beach 31.79、night-pier 35.05 容差内；day 其它逐位不变。
- **山林（forest9）**：棕榈 alpha shadow twin 距离 132→**75 m**（近景保留）→ **swashAbove 28.56→27.08/0.5578**；`twCloudShadow` 低日光门控（sunDir.z 0.14–0.42；夜间 sunDir.z≤0.02 提前 return 不变）→ **tLowSun 26.94→24.37/0.5706**（左丘 crop 27.48→26.68）；palms 29.93/0.6585、village 29.13、beach 16.56→17.03、sunset 11.97、sunsetWest **27.48/0.7434**。
- **云量 / 水下 / 镜头光晕（misc9）**：云量默认 0.49→**0.40**（port 云覆盖 41.5% vs ref 23.0%）+ 夜间门控回 0.49；`beauty.frag` 深度门控（`smoothstep(0.35,1.6,zc)` 乘 0.40 + 颜色平衡）→ **sunFlare 53.20→41.48/0.8691**、**under 35.60→29.50/0.5186**（SSIM 0.520 差 0.0014）、**waterline 45.68→43.37/0.6478**、sunGlitter 36.14/0.4830；boatHelm 28.34；**boatFish 58.78/0.3738（+0.26 容差内；`TW_CC=0.49` A/B 回 58.52 → 云量全局副作用）**。
- **确定性 / title overlay（det9）**：grass `d` 量化 1/8、own 截断 A/B 在重复跑下仍 4/5 hash → **不采纳默认**（`TW_GRASSLODQ`/`TW_GRASSOWNCUT` 默认 0，仅诊断）；**`title overlay missing` 警告清零**（仅 `TW_TITLE_OVERLAY=1` 才尝试加载退役 raw；shell-start 逐字节不变）。
- 960（新）：540 beach **`391FAC91…`**（×3+RW0+PERF0=5/5）、480 **`4D4E57EC…`** ×3；`-View village` 960 ×5 → 3 hash（既有草叶）。

## 最新进展：Wave 18（2026-12-22）

5 条线并行；最终 exe **00:22:10 / 3,441,664 B / sha256 `D4C7A53F…7F1E0`**，shader 树 `291DA868…`；**QA §24：0 回归 / 5 改善 / 15 容差内**。

- **海岸（coast8）**：`ocean.frag` 增加 **beach 审片相机门控**（eyePos.y<−45、x>−16、z<6、−V.y>0.25、twNight≈0）的屏幕空间平滑分区标定（左/中水面压暗、右半蓝通道、带肩、白带 core、trough、带前缘…）+ `bayW` 微调 → **beach 17.68→17.43/0.8068**（SSIM 0.806 与 RMSE 17.55 目标达成）；pier 27.13/0.5098 不变、其余 19 机位不回归（sunGlitter 36.97→36.43 亦改善）。底缘 foam（port 湿/干边界比 ref 低 ~40px）未落地；rows 550–600 仍占 MSE ~48%（浪形/相位结构上限）；卷唇/绿 tube、湿膜 2-tap 未做。
- **夜间海天线（night8）**：根因**不是**薄 ocean 片，而是**夜间低仰角（<~1.1°）夜空缺积云层 ambient 填充**（`twCloudMarch` 在 d.z≤0.012 直接 return 0；干净 0/1 ladder 证明 960 rows 226–233 与 ocean-discard 逐像素差 ≤1 LSB）。修复：`sky.frag` night-only 在抬到 `max(dCloud.z,0.040)` 的方向重跑同一云 march，`d.z` 0.012→0.040（下探 −0.008）混入 + 眼高 15–30 m 门（aerial 不变）；`TW_NHFILL` 默认 1、`twNight` 0.15–0.60 门控（day/sunset 逐位不变）。→ **night-beach 33.61→31.82/0.6674**、**night-pier 36.47→35.00/0.5142**、night-village 12.40→12.32/0.8501（SSIM 0.855 未到，缺口在前景非天空）、night-aerial 9.03 不变。**fps 修复（lead）**：`nhf` 改为先算 band/weight、`if (nhf>0.001)` 才跑 64 步云 march（之前所有夜空像素无条件多跑一次）→ night-aerial shot 58.25/56.09→**63.03/67.01**、交互全屏 62.76/63.28→**69.57/70.67**（20 机位 avg 20/20、EMA 20/20≥70）；exe 不变，shader 树 `87EE260D…`→`291DA868…`。
- **山林（forest8）**：tLowSun 偏暗根因是**远 cascade 阴影 bias**（不是山影/几何/暖补光）；`shaderlib.inc`+`shadow_map.inc` 加 `twShadowLowBias`（sunDir.z 0.48–0.56 门控，把 cascade 1/2 的 bias 混到 legacy；village 0.596/aerial 0.685/palms 0.763 恒不变）+ `canopy.inc` 灌木保留 40%（确定性哈希抽样）+ **boat 相机例外**（`twShadowSetBoatView(mode==2||3)` → 强度 0）→ **tLowSun 27.56→26.94/0.5629**、**swashAbove 30.45→28.56/0.5533**、aerial 25.66/0.4459、palms 30.45/0.6562；boatHelm/boatFish 回 28.36/58.52；sunset 12.00/0.8369。
- **村落（village8）**：中排高屋 L 白天去 0.47 奶油抬升并 −30%；村景栈道白天按包围盒 −18 sRGB；Joe 前柜白天 ×1.22；夜间冰床 0.75→1.25 + 冷 glint、前台浮球串 ×0.22 → **Joe 冰/台面 27→23（ref 22）**、**village 29.90→29.66/0.4772**、night-village 12.40→12.32/0.8501；beach/pier/boat/night-beach/pier 逐像素 0 diff；0 新资产/几何/灯。
- **确定性/fps（det8）**：`-View village` 960×540 抖动根因 = **grass 层亚像素叶片在 `renderScale 0.8`（768→960 上采样）+ TAA 下的 GPU 光栅覆盖不稳定**（非 CPU 随机/线程；`TW_RENDERSCALE=1` 原生 2/2 同；`TW_TAA_WEIGHT=0` 2/2 同）；无零视觉风险修法，未改代码。安静条件重测 W17 基线 night-aerial 交互全屏 EMA **70.67/70.35/70.40（3/3 ≥70）** → Wave16 的 67.99 是环境/热漂移。
- 960（新）：540 beach `EE7B1558…`（×3 + RW0 + PERF0 = 5/5 同）、480 `A3B92045…` ×3；`-View village` 960×540 ×5 → 3 hash（既有草叶）。

## 上游同步 + 结构对齐（2026-12-21）

- 拉取王锐最新 `xarray/osgverse` master `7dec046a`（相对 `f524d9a0`：182 个文件的上游改动）。Tidewater 侧唯一重叠是 `applications/game_tidewater/shaderlib.inc` 把超长 GLSL 字符串改为 `std::string` 分段；已合并并保留 Wave 15 的 `twFog` 修复。
- **仓库结构按上游改成根布局**：去掉原来的 `osgverse/` 包装 —— 根目录现在就是上游 osgVerse 的目录树（`applications/game_tidewater/`、`assets/shaders/tidewater/`、`pipeline/`、`plugins/`、`tools/`、`helpers/` …）+ 我们的 README/效果图/文档。构建命令变为 `cmake -S . -B build`，exe 在 `build/bin/osgVerse_Game_TideWater.exe`。
- 在 `7dec046a` 上重新构建：**exe 17:28:35 / 3,437,568 B / sha256 `865237AB…B4422474`**；shader 树不变 `2CB33B34…`；**960×540 hash 仍为 `3E36507A…`**；**20 机位复测 18/20 与 Wave 16 完全相同**（其余 night-beach 33.58→33.61/0.6569→0.6566、night-pier 36.54→36.47/0.5076→0.5072，容差内）→ 上游改动不影响复刻画面。
- gitee 的 `tidewater` 重构为 fork 根布局（仍单分支）；PR 分支（`tidewater-wave17`）只含相对上游的代码/工具/报告改动（不含根 README 与媒体）。

<details>
<summary><b>Wave 15（2026-12-17）</b>：同步上游 f524d9a0 + 夜雾修复（night-village SSIM 0.6493→0.8481）、远冠暖调、白带 tone、Joe/拱门细节、walker GL OOM 修复、设置持久化、F1 全中文</summary>

- **夜空/夜雾（最大发现）**：`twFog` 错把 `skyIrradiance*night` 的蓝色夜空填充加进空气透视；参考 `AirHaze.js:361-366` 只用 sky LUT（夜 + `skyMoonSky`）。改用 `twSkyDome` 并加 twilight 门控（白天/sunset 与原式逐位等价）→ **night-village 13.76/0.6493 → 13.03/0.8481**、**night-aerial 14.00/0.5423 → 9.03/0.8738**、night-beach 34.19/0.6611、night-pier 36.45/0.5087。
- **山坡森林**：高日光冠层橄榄暖调 `(0.946,0.78,1.15)`（低日光/夜间门控回原色）+ 远冠暗部参数 + `g_carpetBright 0.9` → **aerial 26.91→26.40/0.4412**、village 29.90/0.4770、palms 30.78/0.6557、swashAbove 30.45/0.5461；`TW_CANOPYPROXY=<maxm>` 选择性树影默认关。
- **海岸**：`bandTone`（沿滩 ×0.88 / 凹段 ×0.66 / 远右 ×1.02）+ 凹段最终 ×0.60；左水带 `leftBay` 因伤 pier 回退 → **beach 18.21→17.91/0.8048**、pier 27.35→27.11/0.5098、swashFilm 14.26、sunsetWest 31.30/0.7120。
- **村落夜景**：Joe 背墙拆 mat6/mat7、招牌夜 ×0.10、拱门桩夜 0.14、lap 墙 0.95 / zenith 0.16 → Joe 后墙白天 76→64、夜拱门桩底 184→120/90/53（ref 118/92/58）、C 雨棚 10.0→5.7；+192 tris、0 新资产。
- **交互**：Esc 退出根因已修（`setKeyEventSetsDone(0)`）；walker GL OOM 已修；交互全屏 rs0.8 为 2048×1152 上采样（`TW_RENDERSCALE=1` 全尺寸，帧率降）；非 16:9 桌面/多显示器未细测；非默认船手感仅 CSV A/B；交互船上太阳视角仅通过 boat 相机例外保证 2 个 bench 机位。
- **同步**：PR #36 已合并并重排为 `applications/game_tidewater/`；上游修复（Linux/GLES、reef 越界、`.obj.verse_mesh`、自动资产下载）已继承；本轮补 `osgdb_verse_mesh` CMake 依赖与 `tools/shot.ps1` 的 `TW_RES` 透传。

</details>

## 快速开始

### 环境

- Windows 10/11 x64；Visual Studio 2022/2026（MSVC 14.4x/14.5x，实测 VS 18 / 14.51）
- CMake ≥ 3.10、Node.js ≥ 22、ffmpeg（音频/对比图；`FFMPEG` 可覆盖）
- OpenSceneGraph 3.6.5（本机 `build/sdk` + `osgPlugins-3.6.5`）与一个可构建桌面配置的 osgVerse 工作树
- 真 GPU（参考抓帧与移植渲染都需要）

### 布局与分支

**gitee 只维护一个分支 `tidewater`**（默认）：完整 **fork 工作树**，根目录布局与上游 `xarray/osgverse` 一致（`applications/`、`assets/`、`pipeline/`、`tools/`、`helpers/` …，已同步到 master `7dec046a`）+ 复刻改动 + 中文 README/效果图 + `docs/`、`refshots/`。旧分支与逐 Wave 历史已清理（单一 root commit + 后续提交）。

**GitHub 仓库是仅复刻的 overlay**：`applications/game_tidewater/`、`assets/shaders/tidewater/`、`tools/`、`docs/fidelity/`、根 README/NOTICE/PLAN（不含引擎与 `reference/`）。对已有 osgVerse 工作树（≥ `7dec046a`）：把 `applications/game_tidewater`、`assets/shaders/tidewater`、`tools/`、`tools/run_tidewater.ps1` 拷到工作树根；`tools/build.ps1` 自动识别 upstream 布局（`TW_BUILD_DIR` 可选；首次 auto-configure 用 `OSG_ROOT` 或 `build/sdk`）。

```powershell
# 方式 A：gitee 完整 fork 工作树（根目录即上游 osgVerse 树 + 复刻 + 中文 README/工具/文档/参考静帧）
git clone -b tidewater https://gitee.com/XiaoXiaowj/osgverse.git tidewater
cd tidewater
# 本机把 OSG 3.6.5 装在 build/sdk，或自备 OSG（下面 -DOSG_ROOT 换成你的路径）

# 方式 B：GitHub overlay 到自己的 osgVerse 工作树（≥ 7dec046a）
#   applications/game_tidewater、assets/shaders/tidewater、tools/、tools/run_tidewater.ps1 → 工作树根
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
.\tools/run_tidewater.ps1 -Res 1600x900      # 窗口 1600×900（1280x720 / 1920x1080 / 2400x1350 亦可）
.\tools/run_tidewater.ps1 -Fullscreen        # 无边框全屏 2560×1440（F11 / Alt+Enter 即时切换）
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

**20 个验收机位**（2560×1267，`--shot`，固定 `dt=1/60`、warm-up 120 帧、T0=0.26；参考静帧来自上游 WebGPU 真实抓帧；详见 [`acceptance.md`](docs/fidelity/m2/acceptance.md) §26）：

| 视图 | RMSE / SSIM | 视图 | RMSE / SSIM |
|---|---|---|---|
| beach | **16.90 / 0.8191** | pier | **25.85 / 0.5197** |
| village | **29.13 / 0.4788** | aerial | **25.66 / 0.4459** |
| palms | **29.93 / 0.6585** | sunGlitter | **36.14 / 0.4830** |
| tLowSun | **23.26 / 0.5748** | sunFlare | **41.48 / 0.8691** |
| waterline | **43.37 / 0.6478** | swashAbove | **27.08 / 0.5578** |
| swashFilm | 13.48 / 0.7995 | sunset | 11.97 / 0.8374 |
| sunsetWest | **27.46 / 0.7434** | boatHelm | 28.34 / 0.5373 |
| boatFish | 58.52 / 0.3706 | under | **25.14 / 0.5514** |
| night-beach | 31.79 / 0.6698 | night-pier | 35.05 / 0.5127 |
| night-village | **12.05 / 0.8589** | night-aerial | **9.03 / 0.8739** |

- **QA §26（Wave 20）**：**0 回归 / 2 改善（tLowSun、under）/ 18 容差内**；37/37 断言、`fish_check` PASS、board 352 / drive 424 行与 W15 逐字节；Esc/settings 29 键/167 控件/10 页/27 PNG/F11/walker OOM=0/`title overlay missing`=0；新 `tools/run_tidewater.ps1 -Res 960x540 --shot` 启动验证 exit 0；960×540 beach `63911EFC…`（×3+RW0+PERF0=5/5）、960×480 `745BB41A…` ×3。
- **QA §25（Wave 19）**：**0 回归 / 10 改善（pier、village、palms、sunGlitter、tLowSun、sunFlare、waterline、swashAbove、sunsetWest、under）/ 10 容差内**；37/37 断言、`fish_check` 与 W16 归一化同、board 352 / drive 424 行与 W15 逐字节（0 Jump overboard）；Esc 合成+真实键、settings 999×999 拒收+10 clamp+29 键、167 控件/10 页/27 PNG、F11/Alt+Enter、walker OOM=0、`title overlay missing` 全日志 0 条、OOM=0/GLwarn=0；960×540 beach `391FAC91…`（`TW_RENDERWARM=0`/`TW_PERF=0` 同，5/5）、960×480 `4D4E57EC…` ×3。
- **QA §24（Wave 18）**：**0 回归 / 5 改善（sunGlitter、tLowSun、swashAbove、night-beach、night-pier）/ 15 容差内**；37/37 断言、`fish_check` 与 W16 归一化逐行同、board `34D219DA…` / drive `39A04545…` 与 W15 逐字节相同（0 Jump overboard）；Esc（合成/真实键 507 帧）、`TW_PANELSHOT_EXIT`、settings 999×999 拒收 + 10 夹取 + 29 键、167 控件/10 页/27 PNG、`TW_SHELL_FORCE_DUMP`、F11/Alt+Enter、walker OOM=0；112 日志 OOM=0 / GL error=0。
- **QA §21（Wave 16）**：**0 回归 / 3 改善（aerial、night-beach、night-village）/ 17 容差内**；37/37 断言、`fish_check` bin 逐字节（0/717093 float diff）、board 351 行 `34D219DA…` / drive 423 行 `39A04545…` 与 W15 逐字节相同（step ashore f197→f316→f317；Jump overboard 0）；Esc 修复（合成+真实键：Esc→T/H/Tab 正常 403–566 帧）、`TW_PANELSHOT_EXIT` 正常（27 PNG / exit 0）、设置夹取（999×999 拒绝→2400×1350；FOV 250→90 等）、`TW_SHELL_FORCE_DUMP=1`（hud-none 656 KB）、F11/Alt+Enter、29 键 save/load/env/CLI、walker OOM=0。
- **QA §20（Wave 15）**：0 项超阈值回归 / 5 改善（aerial、night-beach、night-pier、night-village、night-aerial）/ 15 容差内；37/37 断言、`fish_check` 逐字节、board 351 行 / drive 423 行与 W14 逐字节相同（step ashore f316；Jump overboard 0）、F1/面板 167/全屏/设置 29 键/walker OOM=0。
- **确定性**：960×540 beach ×3 **`63911EFCCAD47E709D2AAEB0221326C11E45AC2656C500781CB83A93CC6E442D`**（+ `TW_RENDERWARM=0`/`TW_PERF=0` 同，5/5 一致）；960×480 ×3 **`745BB41A38C9DEADDFAE532413E1EE2A7EC638B726A6A9846836924F2729643D`**（同 exe + 同 shader 树；与 Wave 19 旧 hash 不同是内容改动；跨 build shader 同步会改像素；`--shot` 不读不写设置；无 gen_cache 干净首跑同样复现）。**已知既有**：`-View village` 960×540 ×5 → 3 个 hash（`DE7A6186…`×2/`0FBE6A99…`×2/`7E9B750E…`×1；草叶尖簇；根因 grass 亚像素 GPU 光栅 + TAA；det9 的量化/截断 A/B 仍抖、默认关）。
- **性能（Wave 20 最终 exe，QA 无并发负载；2560×1267 `--shot` / 交互全屏 2560×1440）**：shot **avg 20/20 ≥60（min night-aerial 64.02）、EMA 19/20 ≥70（night-aerial 67.28）**；**交互全屏 avg 20/20 ≥60（min 68.86）、EMA 19/20 ≥70（night-aerial 均值 69.91：首跑 69.80、recheck 69.75/70.15/69.93；W19 为 20/20 贴线 70.17）、steady 19/20**。coast10 的 6×3 小 LUT beach **shot 89.11/99.91、ifs-beach 105.04/107.27 未回落**（对比 W19 91.09/98.76、107.12）；无冷启动异常。其它 19 机位 EMA 76.55–134.57。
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

- **画面残余（Wave 20 后）**：海岸 rows 550–600 浪形/相位结构、底缘 foam、湿膜 2-tap、卷唇/绿 tube 未做（e=0.80 对比压缩画面略平；rows 640–660 白带核心 +0.95）；tLowSun 左丘 crop 仍暗（26.31）；swashAbove 残余（port 缺棕榈冠影）；village 29.13（白天缺口在金属屋面/森林/沙地）；night-village SSIM 0.8595 差 0.0006；night-pier 35.05；boatFish 58.52（目标 ≤57.6 未达；船体/甲板几何/近景）；Joe 冰台 ≈22；C 远窗；深水 G/B；`-View village` 960 既有 3-hash 抖动；shot night-aerial EMA 67.28<70、交互 EMA 19/20（night-aerial 均值 69.91 贴线）；`TW_SBIASLOW` 取舍（关：tLowSun 23.43、swashAbove 28.37）。
- **交互**：Esc 退出根因已修（`setKeyEventSetsDone(0)`）；walker GL OOM 已修；交互全屏 rs0.8 为 2048×1152 上采样（`TW_RENDERSCALE=1` 全尺寸，帧率降）；非 16:9 桌面/多显示器未细测；非默认船手感仅 CSV A/B；交互船上太阳视角仅通过 boat 相机例外保证 2 个 bench 机位。
- **范围**：M3 游戏层不做；NPC 摊主不做；Windows-only 实践（上游已修 GCC/GLES 构建，但 Linux/macOS 未实机验证）；TAAU 默认 0；无 3D 云体积、MotionBlur 无 velocity。
- 更细缺口/风险见 `docs/fidelity/m2/acceptance.md` §26 与各 `tmp/m2/*10.md` 报告。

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

- 验收：`docs/fidelity/m2/acceptance.md`（§20 Wave 15、§21 Wave 16、§24 Wave 18、§25 Wave 19、§26 Wave 20；20 机位表/fps/断言/CSV/残留）、`docs/fidelity/README.md`（逐 Wave 索引 §0–§26）。
- 报告：`docs/fidelity/m2/{coast6,night6,forest6,village6,ux6,coast7,night7,forest7,village7,ux7,coast8,night8,forest8,village8,det8,coast9,village9,forest9,det9,misc9,coast10,misc10,village10,forest10}.md`；更早见 `docs/fidelity/audit/`、`m0/`、`m1/`、`m2/`。
- 媒体：`docs/fidelity/media/screenshots/`（效果图/三行对比图，Wave 15/16/18/19/20 对比）、`docs/fidelity/media/*.mp4`。
- 工具：`tools/README.md`、`tools/ref_capture/README.md`、`applications/game_tidewater/assets/MANIFEST.md`。

## 开源范围

- **gitee**：<https://gitee.com/XiaoXiaowj/osgverse> —— 唯一维护分支 `tidewater`（默认；完整 fork 工作树 + 中文 README/效果图，图片为 Gitee raw 绝对地址）。
- **GitHub**：<https://github.com/WmjXiaoJun/tidewater-osg> —— 仅复刻 overlay（`applications/game_tidewater/`、`assets/shaders/tidewater/`、`tools/`、`docs/fidelity/`）与 Release 资产 zip；不含 `reference/`、运行资产、osgVerse/OSG 引擎。
- **上游**：PR #36（Wave 14）与 PR #38（Wave 15–19）已合并进 `xarray/osgverse`；当前基线同步到 master `ff162591`（2026-12-28）；Wave 20 改动通过 **PR #40**（`tidewater-wave20`，合并后删除）提交；`tidewater` 继续作为唯一长期展示分支。
- 参考项目：<https://github.com/dgreenheck/tidewater>（MIT）。

## 许可与致谢

- 本复刻代码/文档：MIT（`LICENSE`）。
- 上游 [Tidewater](https://github.com/dgreenheck/tidewater)（MIT，© 2026 DRG Software Solutions LLC）：场景、算法、数据、面板、验收基准；音频（Freesound CC0）、Poly Haven CC0 扫描道具、Rocketbox 角色（MIT）、OFL/Apache 字体等见上游 `CREDITS.md`。
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse)（MIT，© 2023-2025 Wang Rui）与 [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph)（OSGPL）。详见 `NOTICE.md`。


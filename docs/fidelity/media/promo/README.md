# Tidewater 宣传片（promo）

用 Wave 16 最终 exe 的**实时渲染画面**逐帧录制并剪辑而成的 64.4 s 宣传片，展示这个用 **C++17 + OpenSceneGraph + osgVerse** 复刻的实时海岛与海洋沙盒。

[![poster](poster.jpg)](tidewater_promo_1080p60.mp4)

## 成片

| 文件 | 规格 |
|---|---|
| [`tidewater_promo_1080p60.mp4`](tidewater_promo_1080p60.mp4) | 64.4 s · 1920×1080 · 60 fps · H.264 High yuv420p（~8.8 Mbps，faststart）· AAC 立体声 48 kHz 192k · 约 72 MB |

- 画面来源：最终交付 exe `build/verse/bin/osgVerse_Game_TideWater.exe`（3,435,008 B @ 2026-12-20 15:35:35，Wave 16）以 `--shot` + `TW_SEQ`（dt=1/60 固定步长）导出的 BMP 序列帧，以及 1920×1080 的 shell 截图；**没有任何预渲染视频或离线烘焙动画**。
- 音轨：由游戏自带音频资产（`osgverse/applications/game_tidewater/assets/audio/`）按段落混音合成，无外部音乐素材。
- 剪辑：分段调色 / Ken-Burns 推拉 + 交叉淡入（`xfade`）+ 中文字幕条 / 面板与 OSG C++ 技术卡 / 片尾卡。

### 时间线

| 起点 | 段落 | 时长 | 素材 | 字幕 / 叠加层 |
|---:|---|---:|---|---|
| 0.0 s | intro | 6.0 s | `ui/start.png`（启动页） · 微推 | 片头标语：用 C++17 + OpenSceneGraph + osgVerse 原生实时渲染 |
| 5.4 s | beach | 5.6 s | `clips/01_beach_walk.mp4` | 01 第一人称漫步 |
| 10.5 s | aerial | 5.0 s | `clips/02_aerial_bay.mp4` | 02 俯瞰海湾（C++ 实时生成的地形与礁盘） |
| 15.0 s | boat | 7.2 s | `clips/03_boat_wake.mp4` | 03 驾船出海（WakeSim 尾迹 / 曝气 / 水花） |
| 21.7 s | dive | 2.6 s | `clips/04_dive_underwater.mp4`（前 2.6 s） | 04 跃入浅海（栈桥下水面分割 → 下潜） |
| 23.9 s | under | 4.0 s | `clips/05_reef_wide.mp4`（提亮调色） | 05 珊瑚礁与鱼群 |
| 27.4 s | tlowsun | 2.8 s | `clips/11_tlow_sun.mp4` | 06 黄金时刻 |
| 29.7 s | sunset | 5.0 s | `clips/07_sunset_beach.mp4` | 07 落日沙滩 |
| 34.1 s | night | 5.3 s | `clips/08_night_village.mp4` | 08 夜色村落 |
| 38.9 s | village | 2.8 s | `clips/09_village_day.mp4` | 09 村落与栈道 |
| 41.3 s | palms | 2.6 s | `clips/10_palms.mp4` | 10 海岸棕榈林 |
| 43.5 s | f1 | 3.6 s | `ui/f1_controls.png` | 11 全中文控制表 |
| 46.6 s | panel | 5.0 s | `clips/02_aerial_bay.mp4`（虚化） + `ui/panel_ocean.png` `ui/panel_sim.png` | 实时设置面板 |
| 51.1 s | hud | 3.0 s | `ui/hud.png` | 12 HUD 与拍照模式 |
| 53.6 s | tech | 4.8 s | `clips/08_night_village.mp4`（虚化） | **OSG C++ 原生实现**：C++17 / OSG 3.6.5 / osgVerse / GLSL 四张技术卡 |
| 57.9 s | outro | 6.5 s | 落日底图（`07_sunset_beach.mp4` 虚化压暗）+ 片尾卡 | TIDEWATER · 18 种鱼 / 127,185 村落顶点 / 105 盏灯火 / 65,383 株植被 · 实时渲染实录 |

相邻段落以 0.4–0.6 s 交叉淡入衔接（起点已扣除重叠时长）。

## 原始素材

### 效果片段（`clips/`，1920×1080 @ 60 fps，H.264 crf16 yuv420p）

由 `osgVerse_Game_TideWater.exe --shot <prefix>.bmp` 配合环境变量录制（`TW_SEQ` 帧数 × 1/60 s），再用 ffmpeg 编码。复现时在 `--shot` 前加同样的环境变量、把 `<prefix>` 换成任意临时路径，然后：

```bash
ffmpeg -framerate 60 -i <prefix>.bmp_%d.bmp -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -movflags +faststart out.mp4
```

| 文件 | 时长 | 录制参数（`;` 分隔的 `TW_*` 环境变量） | 内容 |
|---|---:|---|---|
| `01_beach_walk.mp4` | 5.7 s | `TW_WALKER=1;TW_POSE=-30,-56,2.0,3.1416,-0.03;TW_KEYS=w:0-440;TW_SEQ=340;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 第一人称从沙滩走向潮线，浪花漫过脚边 |
| `02_aerial_bay.mp4` | 5.0 s | `TW_DBGVIEW=aerial;TW_SEQ=300;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 俯瞰海湾、礁盘与栈桥 |
| `03_boat_wake.mp4` | 8.0 s | `TW_BOAT_PATH=sea;TW_BOAT_SKIP=6;TW_BOATCAM=17,12,6;TW_SEQ=480;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 追尾镜头随船出海，WakeSim 尾迹 / 曝气 / 水花 |
| `04_dive_underwater.mp4` | 4.3 s | `TW_WALKER=1;TW_POSE=-53.6,-39,0.5,3.1416,-0.2;TW_KEYS=w:0-700,shift:0-700,c:390-480,space:510-590;TW_SEQ=260;TW_SEQ_EVERY=1;TW_SEQ_START=366` | 栈桥下水面分割视角 → 下潜 |
| `05_reef_wide.mp4` | 4.0 s | `TW_SHOT=reef;TW_SEQ=240;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 礁盘水下广角（鱼群 / 焦散 / 光束粒子） |
| `06_underwater_coral.mp4` | 4.0 s | `TW_DBGVIEW=underwater;TW_SEQ=240;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 备用：近礁石 + Snell 窗（成片未用） |
| `07_sunset_beach.mp4` | 5.0 s | `TW_DBGVIEW=sunsetWest;TW_SEQ=300;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 落日沙滩与体积云 |
| `08_night_village.mp4` | 5.3 s | `TW_WALKER=1;TW_POSE=-53.6,-77,2.83,0,-0.03;TW_TOD=21.3;TW_KEYS=w:0-400;TW_SEQ=320;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 夜色下沿栈道走向灯火村落 |
| `09_village_day.mp4` | 4.0 s | `TW_DBGVIEW=village;TW_SEQ=240;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 白天村落与栈道 |
| `10_palms.mp4` | 4.0 s | `TW_DBGVIEW=palms;TW_SEQ=240;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 海岸棕榈林 |
| `11_tlow_sun.mp4` | 5.0 s | `TW_DBGVIEW=tLowSun;TW_SEQ=300;TW_SEQ_EVERY=1;TW_SEQ_START=120` | 17.6 时低太阳海湾全景（黄金时刻） |

### UI 截图（`ui/`，1920×1080 PNG）

| 文件 | 录制参数 | 内容 |
|---|---|---|
| `start.png` | `TW_SHELL_SHOT=1;TW_START=1;TW_SHELL_LOG=1;TW_DBGVIEW=beach` | 中文 keyart 启动页 |
| `f1_controls.png` | `TW_SHELL_SHOT=1;TW_F1=1` | 全中文 F1 控制表 |
| `hud.png` | `TW_SHELL_SHOT=1;TW_HUD=1;TW_WALKER=1` | 游戏内 HUD（帧率 / 时刻 / 模式 / 键位条） |
| `photo.png` | `TW_SHELL_SHOT=1;TW_PHOTO=1` | 拍照模式（备用，成片未用） |
| `panel_ocean.png` / `panel_sim.png` / `panel_camera.png` | `TW_PANELSHOT=<prefix>;TW_PANELSHOT_EXIT=1;TW_SHELL=0` | 设置面板离屏 dump（海洋 / 模拟 / 相机页） |

## 重新生成

后期管线在 `tools/promo/`（Python 3 + Pillow + numpy + ffmpeg，不需要运行游戏）：

```bash
python tools/promo/make_overlays.py   # 字幕条 / 片头标语 / 面板卡 / OSG C++ 技术卡 / 片尾卡 → tmp/promo/build/overlays/
python tools/promo/make_audio.py      # 按时间线混音 → tmp/promo/build/soundtrack.wav
python tools/promo/build_promo.py     # 逐段调色 / 推拉 / 叠加 → xfade 拼接 + 混流 → 本目录成片
```

- `tools/promo/timeline.py` 是唯一时间线来源：段落时长、交叉淡入、调色、Ken-Burns、字幕字典都在这里；`make_audio.py` 的音效事件锚定到段落起点，改时长会自动跟随。
- 中间产物在 `tmp/promo/build/`（不入库）；`build_promo.py --only=<段名,...>` 可只重建成片中的某几段，`--force-segs` 强制重建全部。
- 片中的规模数字来自仓库文档与代码统计：69 个 C++ 源文件 / 66,506 行（`osgverse/applications/game_tidewater/` 下 `.cpp/.inc/.h` 行数，不含 `assets/`）、18 种鱼 / 62 群 / 1,996 尾、7 个村落 chunk / 127,185 顶点 / 14 张烘焙 PBR 贴图、105 盏局部灯火、233 棵棕榈 + 268 棵幼棕榈 / 全岛 65,383 株植被（见 `docs/fidelity/README.md` §19–§21 与 `assets/MANIFEST.md`）。

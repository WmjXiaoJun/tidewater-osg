# Tidewater · osgVerse Port

> A native desktop re-creation of [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater)'s WebGPU tropical island, written in **C++17 + OpenSceneGraph + osgVerse**.
>
> Scope **M0–M2**: reference assets and a trustworthy parity baseline, the main visuals, systems/atmosphere, app shell and player interaction. **M3 game layer is out of scope** (fishing loop, trading, save, inventory, minimap); the **NPC vendor is not implemented**.

**Current delivery: Wave 16** (2026-12-20, see "Latest" below) · final exe **15:35:35 / 3,435,008 B / sha256 `1CA9F6FB…90A4F64B`** · QA §21: **0 regressions / 3 improved (aerial, night-beach, night-village) / 17 within tolerance** across 20 cameras. **Synced to upstream master `7dec046a` on 2026-12-21** (new exe `17:28:35 / 3,437,568 B / 865237AB…`; 20-camera re-run identical within tolerance).

| | |
|---|---|
| **gitee (single maintained branch `tidewater`, default)** | <https://gitee.com/XiaoXiaowj/osgverse> — full fork worktree (same root layout as upstream) + Chinese README / gallery / promo / tools |
| **GitHub (port overlay + docs/media only)** | <https://github.com/WmjXiaoJun/tidewater-osg> — runtime asset zip in Releases |
| **Upstream osgVerse** | base master `7dec046a` (fetched 2026-12-21); PR #36 (Wave 14) merged; port at `applications/game_tidewater/`, new PR for Wave 16/17 |
| **Acceptance / reports** | [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) §0–§21; [`docs/fidelity/README.md`](docs/fidelity/README.md) |

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## Gallery

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **Village & boardwalk** — 14 baked PBR maps, 7 chunks, porches/roofs/signs; palms, banana, monstera, ferns, meadows | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **Pier & shallows** — refraction/SSR/Snell window, per-pixel seabed, back-reef seagrass, wet sand & surf |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **Bay from above** — terrain/headland, canopy carpet, bay reef, tides & water absorption | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **Palm grove** — 233 palms + 268 young palms, 14 fronds + far LOD, alpha-cutout shadows, wind |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **Low sun / golden hour** — 17.6 h bench camera, bench EV calibration, long shadows | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **Waterline** — half-res refraction source, near-plane water, foam/crest transitions |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **Underwater** — Snell window, underwater haze/absorption, reef & seabed, 62 fish groups / 1996 fish | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **Night** — 105 local lights, boardwalk pools, arch lantern/windows, moon, flashlight, night exposure |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **Boat & wake** — PBR hull/glass/nav lights, WakeSim wake/aeration, chase camera | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App shell** — keyart start (Chinese hints + key strip), HUD, fully Chinese F1 sheet, photo mode |
| ![panel](docs/fidelity/media/screenshots/12-panel-cn.jpg) **Chinese settings panel** — 10 pages / 167 controls: Display, Feel, Config (save/reset, `tidewater_settings.ini`) | ![fs](docs/fidelity/media/screenshots/16-fullscreen-start.jpg) **Fullscreen 2560×1440 start** — F11 / Alt+Enter instant toggle; ~99 fps fullscreen play |

**Selected comparisons (top/left reference; bottom/right current)**:

![cmp-beach](docs/fidelity/media/screenshots/cmp-beach.jpg)
![cmp-village](docs/fidelity/media/screenshots/cmp-village.jpg)
![cmp-tlow-sun](docs/fidelity/media/screenshots/cmp-tlow-sun.jpg)

**Wave 15 triplets (top reference / middle Wave 14 / bottom Wave 15)**:

![cmp15-night-sky](docs/fidelity/media/screenshots/cmp15-night-sky.jpg)
![cmp15-aerial-forest](docs/fidelity/media/screenshots/cmp15-aerial-forest.jpg)
![cmp15-night-joe](docs/fidelity/media/screenshots/cmp15-night-joe.jpg)

**Wave 16 triplets (top reference / middle Wave 15 / bottom Wave 16)**:

![cmp16-night-sky](docs/fidelity/media/screenshots/cmp16-night-sky.jpg)
![cmp16-night-joe](docs/fidelity/media/screenshots/cmp16-night-joe.jpg)
![cmp16-aerial-forest](docs/fidelity/media/screenshots/cmp16-aerial-forest.jpg)
![cmp16-palms-hill](docs/fidelity/media/screenshots/cmp16-palms-hill.jpg)
![cmp16-beach-band](docs/fidelity/media/screenshots/cmp16-beach-band.jpg)
![cmp16-night-beach](docs/fidelity/media/screenshots/cmp16-night-beach.jpg)

All full-size stills and Wave 12–16 comparisons: [`docs/fidelity/media/screenshots/`](docs/fidelity/media/screenshots/).

## Videos

- [Boat wake + chase camera (6 s, 1280×720, 60 fps)](docs/fidelity/media/boat_wake_6s.mp4)
- [Boardwalk → beach walk (5 s, 1280×720, 60 fps)](docs/fidelity/media/beach_walk_5s.mp4)

> Clips were recorded on the Wave 14 final exe (`TW_SEQ` + ffmpeg H.264 crf18; not re-recorded for Wave 15/16).

## Latest: Wave 16 (2026-12-20)

- **Coast (coast7)**: `ocean.frag` dip colour `(0.60,0.62,0.64)→(0.44,0.60,0.63)` + a safe left-water mask (depth 1.5–9.5 + world x/y + bandGrazing + **eyePos gate**; zero for the pier view) → **beach 17.91→17.68/0.8046** (RMSE target ≤17.7 met; SSIM −0.0002 within tolerance), left-band rows 595–625 RMSE 57→49 / 57→43 / 29→24; pier unchanged 27.11. Bottom foam, 2-tap wet mirror and curl geometry A/Bs hurt other cameras and were reverted.
- **Night sky/cloud (night7)**: night-only cloud sampling tilt (`sky.vert` view-space yaw −5° / pitch −1°; `twNight` 0.15–0.60 gate; sun/moon/stars/gradient/ocean reflection unchanged) → **night-village 13.03→12.40/0.8501** (−0.63/+0.0020), **night-beach 33.58/0.6569** (−0.61; SSIM −0.0042 within tolerance), night-pier 36.54/0.5076 (+0.09/−0.0011 within tolerance), night-aerial 9.03 unchanged; sunset bit-identical. Horizon dark band root cause located: distant ocean `alphaOut≈0.15` (thin sheet over dark sky); 3 night-only depth/V.z-gated ocean trials were no-ops, left for a clean debug read next time.
- **Forest (forest7)**: carpet vertex colour gated by sun elevation (`sunDir.z` 0.62–0.68; high-sun darkening 0.30, B only 50%; low-sun/night 1.0) + high-sun canopy interior darkening (0.55×noise×AO, `twNight` gated) → **aerial 26.40→25.74/0.4443** (dense crop RMSE 22.49→19.58; dark<50 13.9→34.1% vs ref 36.3%), **palms 30.78→30.49/0.6567**; village/beach/swashAbove/tLowSun/sunset identical or flat. tLowSun left hill still unsolved (8 warm-fill A/Bs all lost SSIM; default off).
- **Village (village7)**: Joe lamp-side wall flips its normal at night to catch the stall light (mat6 night ×3.1); mat7 split into ice bed / dark timber counter; new mat8 front counter with eave/left-end occlusion; lap wall night 2.2; stall light 7.5→6.0, arch lantern 6.0→5.2, path light 2.5→2.3 → **Joe wall 56→87 (ref 88)**, **ice/counter 41→27 (ref 22)**, Joe area 25.9→21.4, C far window 6.4→3.6; **night-village 12.40/0.8501**; day village 29.90 unchanged; no new assets/geometry/lights; colliders 120/74.
- **Interaction wrap-up (ux7)**: **Esc root cause** = OSG Viewer's `_keyEventSetsDone` defaults to Esc → main loop exits (not a lost key); `viewer.setKeyEventSetsDone(0)` (WM_CLOSE/QUIT still exit) → synthetic and real-key Esc followed by T/H/Tab works (403–566 frames); start screen Esc no longer exits; `TW_PANELSHOT_EXIT` no longer reports FAIL (27 PNGs, exit 0); settings clamp/reject invalid values (999×999 rejected → default window; FOV 250→90, sens 99→2.5, env too); `TW_SHELL_FORCE_DUMP=1` gives HUD=0 a screenshot; `audio_drive` voice differences are mixer timing noise (event sequence identical; board/drive CSVs still byte-identical to W15); **a clean checkout with no gen_cache reproduces the 960 hash** (generation is deterministic and byte-identical to the shipped cache).
- **Known residues**: beach SSIM 0.8046 (target 0.806 not reached); white-band right still bright, curl/tube not built, bottom foam/wet mirror untouched; tLowSun 27.56 and swashAbove 30.45 unchanged; night-pier SSIM −0.0011, night-beach SSIM −0.0042 (tilt trade-off, within tolerance); `-View village` 960×540 canopy pixels jitter by 150–220 px occasionally (pre-existing; still jitters with `TW_TAA=0`); aerial deep-water G/B low.

## Upstream sync + layout alignment (2026-12-21)

- Pulled the latest `xarray/osgverse` master `7dec046a` (182 files of upstream changes since `f524d9a0`). The only overlap on the Tidewater side was `applications/game_tidewater/shaderlib.inc`, where the very long GLSL string is now split into `std::string` chunks; merged it while keeping the Wave 15 `twFog` fix.
- **Repository layout now matches upstream at the root**: the old `osgverse/` wrapper is gone — the root is the upstream osgVerse tree (`applications/game_tidewater/`, `assets/shaders/tidewater/`, `pipeline/`, `plugins/`, `tools/`, `helpers/` …) plus our README/gallery/promo/docs. Build with `cmake -S . -B build`; the exe is `build/bin/osgVerse_Game_TideWater.exe`.
- Rebuilt on `7dec046a`: **exe 17:28:35 / 3,437,568 B / sha256 `865237AB…B4422474`**; shader tree unchanged `2CB33B34…`; **960×540 hash still `3E36507A…`**; **20-camera re-run: 18/20 identical to Wave 16**, the rest night-beach 33.58→33.61/0.6569→0.6566 and night-pier 36.54→36.47/0.5076→0.5072 (within tolerance) → upstream changes do not affect the port's visuals.
- gitee `tidewater` is now the fork root layout (still a single branch); the PR branch (`tidewater-wave17`) contains only the code/tools/report delta against upstream (no root README, media or promo).
- Also added the **showcase video** `docs/fidelity/media/promo/tidewater_promo_1080p60.mp4` (64.4 s / 1080p60 / stereo) and `tools/promo/`; see Videos above and `docs/fidelity/README.md` §22.

<details>
<summary><b>Wave 15 (2026-12-17)</b>: synced to upstream f524d9a0; night-haze fix (night-village SSIM 0.6493→0.8481), canopy tone, coast band tone, Joe/arch details, walker GL OOM fix, settings persistence, Chinese F1</summary>

- **Night haze**: `twFog` wrongly added the blue `skyIrradiance*night` fill; reference `AirHaze.js:361-366` uses only the sky LUT (+ `skyMoonSky`). `twSkyDome` + twilight gate (day/sunset identical) → **night-village 13.76/0.6493 → 13.03/0.8481**, **night-aerial 14.00/0.5423 → 9.03/0.8738**, night-beach 34.19/0.6611, night-pier 36.45/0.5087.
- **Forest**: high-sun olive canopy tint `(0.946,0.78,1.15)` (gated at low sun/night), far-canopy knobs, `g_carpetBright 0.9` → aerial 26.40/0.4412, village 29.90/0.4770, palms 30.78/0.6557, swashAbove 30.45/0.5461.
- **Coast**: `bandTone` (sides ×0.88 / dip ×0.66 / far right ×1.02) + dip final ×0.60; `leftBay` reverted (it regressed pier) → beach 17.91/0.8048, pier 27.11/0.5098, sunsetWest 31.30/0.7120.
- **Village**: Joe wall mat6/mat7 split, sign night ×0.10, arch posts night 0.14, lap wall 0.95 / zenith 0.16 → Joe back wall 76→64 (day), arch post base 184→120/90/53 (ref 118/92/58); +192 tris, no new assets.
- **Interaction**: walker GL OOM root cause = PebbleField dynamic VBO → client arrays + `count=0` + `dirty()` (246→0); `tidewater_settings.ini` (6 sections / 29 keys, 0.8 s debounce, panel Save/Reset, `--shot` never reads/writes); fully Chinese F1; panel 10 pages / 167 controls.
- **Sync**: PR #36 merged and reorganized as `applications/game_tidewater/`; inherited Linux/GLES/reef/`.obj.verse_mesh`/auto-download fixes; added the `osgdb_verse_mesh` CMake dependency and restored `TW_RES` forwarding in `tools/shot.ps1`.

</details>

## Quick start

### Requirements

- Windows 10/11 x64; Visual Studio 2022/2026 (MSVC 14.4x/14.5x; validated with VS 18 / 14.51)
- CMake ≥ 3.10, Node.js ≥ 22, ffmpeg (`FFMPEG` override)
- OpenSceneGraph 3.6.5 (`build/sdk` + `osgPlugins-3.6.5` here) and a desktop-buildable osgVerse worktree
- A real GPU (both reference capture and the port need one)

### Layout & branches

**gitee keeps ONE branch, `tidewater`** (default): the full **fork worktree**, root layout identical to upstream `xarray/osgverse` (`applications/`, `assets/`, `pipeline/`, `tools/`, `helpers/` …, synced to master `7dec046a`) + the port + Chinese README/gallery/promo + `docs/`, `refshots/`. Old branches and per-Wave history were cleaned up (single root commit + follow-ups).

**The GitHub repo is the port-only overlay**: `applications/game_tidewater/`, `assets/shaders/tidewater/`, `tools/`, `docs/fidelity/`, root README/NOTICE/PLAN (no engine or `reference/`). To overlay onto an osgVerse worktree (≥ `7dec046a`), copy `applications/game_tidewater`, `assets/shaders/tidewater`, `tools/`, `run_tidewater.ps1` to the worktree root; `tools/build.ps1` auto-detects the upstream layout (`TW_BUILD_DIR` optional; set `OSG_ROOT` or provide `build/sdk` for the first auto-configure).

```powershell
# A: gitee full fork worktree (upstream osgVerse tree at root + port + Chinese README/tools/docs/reference stills)
git clone -b tidewater https://gitee.com/XiaoXiaowj/osgverse.git tidewater
cd tidewater
# install OSG 3.6.5 at build/sdk, or point -DOSG_ROOT below at your own OSG

# B: GitHub overlay onto your own osgVerse worktree (>= 7dec046a)
#   applications/game_tidewater, assets/shaders/tidewater, tools/, run_tidewater.ps1 -> worktree root
```

### Build

```powershell
cmake -S . -B build -G "Visual Studio 18 2026" -A x64 `
      -DCMAKE_INSTALL_PREFIX="$PWD/build/sdk-install" -DOSG_ROOT="$PWD/build/sdk" `
      -DVERSE_BUILD_WITH_QT=OFF -DVERSE_BUILD_WITH_CUDA=OFF
powershell -NoProfile -ExecutionPolicy Bypass -File tools/build.ps1
# BUILD OK exe=... build\bin\osgVerse_Game_TideWater.exe
```

`tools/build.ps1` syncs `assets/shaders/tidewater/*` into `build/shaders/tidewater/` and builds `osgVerse_Game_TideWater` (`build/bin/`); CMake automatically depends on the `osgdb_verse_mesh` plugin (14 scanned props load via `.obj.verse_mesh`), so building the app alone no longer leaves the props unloaded. `-SyncOnly` syncs shaders only. `tools/shot.ps1` sets `TW_RES` / `TW_ASSET_DIR` / `OSG_LIBRARY_PATH` (OSG 3.6.5 plugins + `<exe>/osgPlugins-*`). Details: `applications/game_tidewater/README.md`, [`tools/README.md`](tools/README.md).

### Runtime assets (not committed)

~**125 MiB** (audio 54, village maps 32.5, props 29.1, whale 7.3, cloud shape 1, keyart 0.8 MiB; GitHub Release zip ≈ 76 MB). Three ways:

1. **First-launch auto download/convert**: `applications/game_tidewater/download_assets.py` is invoked when assets are missing (Python 3 + ffmpeg; `TW_PYTHON`/`FFMPEG`; `TW_TIDEWATER_SOURCE` points at a local reference checkout to skip download), writing to `<exe_dir>/../tidewater`.
2. **Full worktree / Release zip**: already present under `applications/game_tidewater/assets/`; or grab `tidewater-assets-v0.1.0.zip` from GitHub Releases and extract there.
3. **Regenerate**: `tools/assets/*.mjs` (`convert_audio.mjs`, `convert_audio_events.mjs`, `extract_cloudshape.mjs`, `make_whale_assets.mjs`, `repack_props.mjs`, `ui_keyart.mjs`, `bake_village_maps.mjs`). See `applications/game_tidewater/assets/MANIFEST.md`; other geometry/textures are generated at runtime into `gen_cache/`.

### Run

```powershell
.\run_tidewater.ps1 -Res 1600x900      # windowed 1600×900 (1280x720 / 1920x1080 / 2400x1350 too)
.\run_tidewater.ps1 -Fullscreen        # borderless fullscreen 2560×1440 (F11 / Alt+Enter instant toggle)
# direct: .\build\bin\osgVerse_Game_TideWater.exe
```

A full worktree sets `TW_ASSET_DIR=applications\game_tidewater\assets` automatically; an upstream-layout tree without assets auto-downloads to `<exe_dir>/../tidewater`; override with `TW_ASSET_DIR`. Interactive output is fixed at 2560×1440 (scene 2048×1152 at rs0.8).

### Controls

| Key | Action | Key | Action |
|---|---|---|---|
| `W A S D` | Move | `Mouse` | Look (click to capture) |
| `Shift` | Sprint / boat boost | `Space` | Jump / ascend |
| `C` | Crouch / dive | `F` | Free camera |
| `E` | Interact (board / helm / step ashore) | `V` | Boat camera (1st/3rd) |
| `L` | Flashlight | `T` | Pause time |
| `M` | Mute | `+/-` / `0` | Time flow / reset |
| `H` | Settings panel (Chinese, 10 pages / 167 controls) | `P` | Photo mode (hide UI) |
| `F1` / `?` | Controls sheet (fully Chinese) | `Esc` | Close panel/sheet → release mouse |
| `F11` / `Alt+Enter` | Fullscreen ↔ window instantly | `Tab` / `Shift+Tab` | Panel pages |

### Stills / comparison / acceptance

```powershell
# deterministic still (2560×1267)
powershell -NoProfile -ExecutionPolicy Bypass -File tools/shot.ps1 -Out tmp/review/beach -Res 2560x1267 -View beach
# compare against the reference still (RMSE / SSIM / mean delta / histogram L1)
node tools/ref_capture/compare.mjs --view beach --ref tmp/refstills/ref-beach.bgra --port tmp/review/beach.bmp_0.bmp
# built-in QA evidence: docs/fidelity/m2/acceptance.md (20 cameras / fps / assertions / CSVs / residuals)
```

## Verification & performance

**20 acceptance cameras** (2560×1267, `--shot`, fixed `dt=1/60`, 120-frame warm-up, T0=0.26; references are real WebGPU captures from the upstream app; see [`acceptance.md`](docs/fidelity/m2/acceptance.md) §21):

| View | RMSE / SSIM | View | RMSE / SSIM |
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

- **QA §21 (Wave 16)**: **0 regressions / 3 improved (aerial, night-beach, night-village) / 17 within tolerance**; 37/37 assertions; `fish_check` bin byte-identical (0/717093 float diff); board 351 rows `34D219DA…` / drive 423 rows `39A04545…` byte-identical to W15 (step ashore f197→f316→f317; Jump overboard 0); Esc fix (synthetic + real keys: Esc→T/H/Tab work for 403–566 frames); `TW_PANELSHOT_EXIT` OK (27 PNGs / exit 0); settings clamp (999×999 rejected → 2400×1350; FOV 250→90 etc.); `TW_SHELL_FORCE_DUMP=1` (hud-none 656 KB); F11/Alt+Enter; 29-key save/load/env/CLI; walker OOM=0.
- **QA §20 (Wave 15)**: 0 over-threshold regressions / 5 improved (aerial, night-beach, night-pier, night-village, night-aerial) / 15 within tolerance; 37/37 assertions; `fish_check` byte-identical; board 351 rows / drive 423 rows byte-identical to Wave 14 (step ashore f316; Jump overboard 0); F1/panel 167/fullscreen/settings 29-key/walker OOM=0.
- **Determinism**: 960×540 beach ×3 **`3E36507AEC61B6DE6AE08B45D40566A590C811184B33FABF9D1C5E93F64CE650`** (`TW_RENDERWARM=0`/`TW_PERF=0` same, 5/5 identical); 960×480 ×3 **`7E527917FC569E34DCA70A2FDE5863F62EFDBA0191B6BE18BCB1EE384E226AF0`** (same exe + shader tree; differs from W15 `D0E9D947…`/`29347F2C…` due to content changes; a concurrent shader re-sync changes pixels; `--shot` never reads/writes settings; a clean checkout with no gen_cache reproduces the same hash). **Known pre-existing**: `-View village` 960×540 ×5 yields 4 hashes (`0FD14AA3…`/`C3A65C9A…`/`84DD76FA…`/`D51A0D05…`, canopy region 4–258 px / max 58; still with `TW_TAA=0`) — not introduced by Wave 16 (§21.2).
- **fps (Wave 16 final exe, QA alone; 2560×1267 `--shot` / interactive fullscreen 2560×1440, 122-frame avg & tail EMA)**: shot **avg 20/20 ≥60 (min night-aerial 62.62), EMA 19/20 ≥70 (night-aerial 65.75; W15 63.70/67.74)**; **interactive fullscreen avg 20/20 ≥60 (min 66.93), EMA 19/20 ≥70 (night-aerial 67.99, steady 67.66; W15 EMA 20/20 min 70.19 not held)**. Retests (same exe/shader, QA alone): night-aerial 56.50/48.53, 57.38/55.49; tLowSun 63.03/63.80, 61.62/63.56; night-village 86.63/75.88 — large same-exe variance, boatHelm rose, shot only −1–2% vs W15, idle GPU 25% / 163 W → likely environment/thermal drift, not Wave 16 cost evidence (§21.3). 1600×900 spot: night-aerial 95.68/101.14, tLowSun 67.38/72.52. Methods: `TW_RENDERWARM=4`, interactive-only prepass half-frequency (`TW_PERF=0` fallback; `--shot` full prepass), canopy proxy off, `TW_FFT_EVERY=3`.
- Reference noise floor ≈0.7 RMSE; WebGPU→GL bit-exactness is not a goal. Thresholds: regression = ΔRMSE > +0.5 or ΔSSIM < −0.01; improvement = ΔRMSE < −0.5 or ΔSSIM > +0.01.

## Highlights

- **Rendering & post**: beauty (AO, shafts, underwater, heat haze, thin film) → 9-level bloom → exposure meter → AirHaze/cloud transmittance → LensDroplets → LensFlare → MotionBlur → ACES → FXAA/TAA; default `renderScale 0.8 + TAA`; opt-in true TAAU (`TW_TAAU=1`); 64³ Perlin-Worley clouds + weather field + 3D march, SH9 ambient, 512² hill shadow, 3 cascades (4096/2048/2048²) + contact blobs.
- **Display**: `window.inc`; F11 / Alt+Enter instant fullscreen↔window; borderless presets 1280×720 / 1600×900 / 1920×1080 / 2400×1350 / fullscreen 2560×1440; 5 resolution presets + VSync in the panel; `-Fullscreen` / `TW_FULLSCREEN=1`.
- **Ocean & coast**: FFT ocean (3 cascades, every 3rd frame), reference absorption `(0.42,0.075,0.035)`, `sandK=0.71`, in-scatter/backscatter/SSS, refraction/SSR/Snell window, WakeSim wake, breakers, wet sand/tide line; `wetMirrorRefl` (40 m projection); white band `wwBand` + `bandAlong` + `bandTone` + dip `bandDip`; shallow-surf reflection dimming `surfReflW` gated to keep the sun-glitter path `(1-sunGlint)`.
- **Terrain & vegetation**: procedural terrain/headland/beach; 366 rocks, 748 debris, PebbleField, 14 scanned props; **65,383 plants** (palms 233 / young 268 / canopy 18,343; byte-identical to the reference scatter); recomputed `forestW/rockForest` restores the hillside canopy carpet & inner rock; 128 px / 3-frame impostor; canopy shadow proxy off by default (`TW_CANOPYPROXY=<maxm>` optional).
- **Village**: 7 chunks / 127,185 verts / 75,073 tris, 14 PBR maps; VDA1 vertex data, eave rust, per-plank paint variation, glass/curtains, Joe's Fish stall, Marta's shop, boardwalk/pier, plaza (market stall/benches/lamp/barrels/fence); 105 local lights; layered night fixes (arch lantern/posts/windows/Joe back wall/ice/sign).
- **Systems & audio**: 18 fish species / 62 groups / 1996 fish (`fish_check` byte-identical), 33 birds, whale (breach/tail/slick/blow), crabs/sea turtles/jellyfish; 35 audio events / 16 voices / 9 loops / 3 ambience layers (Win32 waveOut mix) + underwater muffling.
- **Player & shell**: walk/sprint/crouch/jump/swim/dive, board/helm/leave/jump-off/step-ashore, boat 1st/3rd camera, wake, colliders; E 0.3 s anti-repeat, step-ashore 0.6 s grace, Esc order, H releases mouse, click-to-capture; Chinese keyart start, HUD, fully Chinese F1, photo mode, **Chinese panel 10 pages / 167 controls** (Display/Feel/Config); feel: sensitivity 0.4–2.5×, invert X/Y, FOV 60–90, camera smoothing, throttle/steering/chase.
- **Settings persistence**: `tidewater_settings.ini` (next to the exe; 6 sections / 29 keys; 0.8 s debounce + panel Save/Reset; `TW_SETTINGS=<path>`/`0`; `--shot`/`--bake-assets` never read/write; `-Res`/`-Fullscreen`/`TW_*` > file > default; corrupt tolerant).

## Known limitations / follow-ups

- **Visual residuals (after Wave 16)**: coast — white-band right still bright (1500–1800 ≈+14R, 1800–2100 +26R), curl/green tube not built, bottom foam sparse, wet mirror still a 40 m single projection; tLowSun left hill dark (27.56); swashAbove 30.45 (palm/understory coverage ≈2×); aerial 25.74/0.4443 (deep-water G/B low; dark canopy now close to ref); night-village SSIM 0.8501 (0.86 not reached; cloud position/ridge); night-beach 33.58/0.6569, night-pier 36.54/0.5076 (horizon band: distant ocean alpha≈0.15; RMSE ~0.0–0.1 from old targets); Joe ice/counter 27 vs 22, C far window slightly dark; sunFlare +27R. **`-View village` 960×540 canopy pixels occasionally jitter by 150–220 px (pre-existing, not Wave 16; still with `TW_TAA=0`)**.
- **Interaction**: walker GL OOM fixed; synthetic PostMessage after Esc (ux7 handling / see §21); interactive fullscreen renders 2048×1152 and upscales (`TW_RENDERSCALE=1` native, lower fps); non-16:9 desktops / multi-monitor not tested; non-default boat feel only CSV A/B.
- **Scope**: M3 and the NPC vendor are not implemented; Windows-only in practice (upstream fixed GCC/GLES builds, no Linux/macOS runtime validation); TAAU opt-in; no 3D cloud volume; MotionBlur without velocity.
- Finer gaps/risks: `docs/fidelity/m2/acceptance.md` §21 and the `tmp/m2/*7.md` reports.

## Repository layout

```
README.md / README.en.md          Chinese / English overview (this file)
LICENSE / NOTICE.md               MIT + credits / third-party notices
RUN.md / TIDEWATER_FIDELITY_PLAN.md   runbook and M0–M2 fidelity plan
docs/fidelity/                    audit/work-package reports, QA acceptance (m2/acceptance.md §0–§21), media/
applications/game_tidewater/        the port (tidewater_main.cpp + *.inc + gen/ + download_assets.py + tools/*_check.cpp)
assets/shaders/tidewater/          85 GLSL files
helpers/docs/fidelity/             upstream-PR report copies (md synced with docs/fidelity)
(everything else at root)        upstream xarray/osgverse master 7dec046a (applications/, assets/, pipeline/, plugins/, tools/, helpers/ ...) + the port
tools/                            build.ps1 / shot.ps1 / assets / ref_capture / opensource
refshots/                         reference stills (JPEG baseline)
```

## Docs & evidence

- Acceptance: `docs/fidelity/m2/acceptance.md` (§20 Wave 15, §21 Wave 16; 20-camera tables/fps/assertions/CSVs/residuals), `docs/fidelity/README.md` (per-Wave index §0–§21).
- Reports: `docs/fidelity/m2/{coast6,night6,forest6,village6,ux6,coast7,night7,forest7,village7,ux7}.md`; earlier in `docs/fidelity/{audit,m0,m1,m2}/`.
- Media: `docs/fidelity/media/screenshots/` (stills and Wave 15/16 triplets), `docs/fidelity/media/*.mp4`.
- Tools: `tools/README.md`, `tools/ref_capture/README.md`, `applications/game_tidewater/assets/MANIFEST.md`.

## Open-source scope

- **gitee**: <https://gitee.com/XiaoXiaowj/osgverse> — the only maintained branch `tidewater` (default; full fork worktree + Chinese README/gallery/promo, images as absolute Gitee raw URLs).
- **GitHub**: <https://github.com/WmjXiaoJun/tidewater-osg> — port-only overlay (`applications/game_tidewater/`, `assets/shaders/tidewater/`, `tools/`, `docs/fidelity/`, promo) + asset zip in Releases; no `reference/`, runtime assets, or osgVerse/OSG engine.
- **Upstream**: PR #36 merged into `xarray/osgverse` (Wave 14); current base synced to latest master `7dec046a` (2026-12-21); Wave 15/16 changes are submitted via a temporary PR branch (deleted once merged/closed); `tidewater` stays the single long-lived showcase branch.
- Reference project: <https://github.com/dgreenheck/tidewater> (MIT).

## License & credits

- This port/docs: MIT (`LICENSE`).
- Upstream [Tidewater](https://github.com/dgreenheck/tidewater) (MIT, © 2026 DRG Software Solutions LLC): scene, algorithms, data, panel, acceptance references; audio (Freesound CC0), Poly Haven CC0 scanned props, Rocketbox characters (MIT), OFL/Apache fonts — see upstream `CREDITS.md`.
- [osgVerse](https://gitee.com/XiaoXiaowj/osgverse) (MIT, © 2023-2025 Wang Rui) and [OpenSceneGraph](https://github.com/openscenegraph/OpenSceneGraph) (OSGPL). See `NOTICE.md`.

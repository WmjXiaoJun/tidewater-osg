# Tidewater · osgVerse Port

> A native desktop re-creation of [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater)'s WebGPU tropical island, written in **C++17 + OpenSceneGraph + osgVerse**.
>
> Scope: **M0–M2** — reference assets and a trustworthy parity baseline, the main visuals, systems/atmosphere, app shell and player interaction. **M3 game layer is out of scope** (fishing loop, trading/shop, save, inventory, minimap).
>
> **Current delivery: Wave 13** (2026-12-15; final exe **14:18:32 / 3,374,080 B / sha256 `BEC31592…970F07E`**); acceptance [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) §18; upstream osgVerse PR: [xarray/osgverse#36](https://gitee.com/xarray/osgverse/pulls/36).

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## Gallery

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **Village & boardwalk** | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **Pier & shallows** |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **Bay from above** | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **Palm grove** |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **Low sun / golden hour** | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **Waterline** |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **Underwater** | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **Night / local lights** |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **Boat & wake** | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App shell / F1 controls** |

Side-by-side comparisons (left: reference / right: port): `cmp-beach.jpg`, `cmp-village.jpg`, `cmp-tlow-sun.jpg`. Wave 13 before/after triplets (top/left reference, middle Wave 12, bottom/right Wave 13): `cmp-beach-shore.jpg`, `cmp-palms-scatter.jpg`, `cmp-village-hill.jpg`, `cmp-aerial-forest.jpg`.

## Videos

- [Boat wake + chase camera (6 s, 1280×720, 60 fps)](docs/fidelity/media/boat_wake_6s.mp4)
- [Boardwalk → beach walk (5 s, 1280×720, 60 fps)](docs/fidelity/media/beach_walk_5s.mp4)

## Verification

20 reference cameras at 2560×1267, deterministic `--shot` (fixed dt 1/60, 120-frame warm-up, capture frame 120, T0 0.26), metrics via `tools/ref_capture/compare.mjs`:

| View | RMSE / SSIM | View | RMSE / SSIM |
|---|---|---|---|
| beach | 19.12 / 0.8036 | pier | **28.16 / 0.5064** |
| village | **31.03 / 0.4689** | aerial | **26.97 / 0.4299** |
| palms | **31.83 / 0.6529** | sunGlitter | 37.12 / 0.4611 |
| tLowSun | **27.71 / 0.5540** | sunFlare | 53.20 / 0.8266 |
| waterline | 45.84 / 0.6278 | swashAbove | 31.82 / 0.5401 |
| swashFilm | 14.82 / 0.7923 | sunset | 12.07 / 0.8381 |
| sunsetWest | **31.26 / 0.7113** | boatHelm | **30.05 / 0.5271** |
| boatFish | 60.08 / 0.3649 | under | 35.60 / 0.5124 |
| night-beach | 34.78 / 0.6463 | night-pier | 36.78 / 0.4684 |
| night-village | **14.59 / 0.6504** | night-aerial | 13.91 / 0.5427 |

- **Wave 13 (final exe 14:18:32; vs Wave 12)**: 7 views clearly improved, **0 SSIM over-threshold regressions** — night-village 16.40→**14.59** (0.6376→**0.6504**), palms 32.81→**31.83** (0.6476→**0.6529**), sunsetWest 32.12→**31.26** (SSIM 0.7041→**0.7113**, the Wave 12 over-threshold item is resolved), pier 28.92→**28.16**, aerial 27.68→**26.97** (0.4196→**0.4299**), village 31.58→**31.03** (0.4484→**0.4689**), beach 19.61→**19.12** (SSIM 0.8066→0.8036, −0.003 within ±0.005; the wet film now mirrors the pier/posts and the white band is thicker/choppier); swashFilm 14.82, boatHelm 30.05, boatFish 60.08, night-beach 34.78, night-pier 36.78, night-aerial 13.91, tLowSun 27.71, sunGlitter 37.12, sunset 12.07/0.8381, waterline 45.84, under 35.60, sunFlare 53.20 hold/improve. **Only tradeoff**: swashAbove 31.17→31.82 (RMSE +0.65; SSIM 0.5414→0.5401 −0.0013, within tolerance) — backshore tree positions after re-baking the reference `hasVillage=true` scatter (the gains at village/palms/aerial/pier/night-village dominate; vs Wave 8 still 34.54→31.82). 37/37 system assertions pass (fish 62 groups / 1996, `fish_check` byte-identical, audio 35/35 + 16 voices + 9 loops, birds 33, rocks 366, debris **748**, pebbles 278, props 14, village maps 14/14, **veg 65,383 (palm 233 / young 268 / canopy 18,343 + 647,040-tri proxy)**, colliders 120/74, shadow cascades 4096/2048/2048², **local lights 105 (81 windows + 6 boat + 18 lamps)**, reef 1,944,815 verts, ocean rings 791 ...).
- Player loop: board (walk → deck → helm → chase → leave → **step ashore → walk** → board; `TW_BOARD_TEST` full chain — Wave 13 fixed the ashore probe with a deck-local proximity term in `findAshore`), drive (1.9–2.1 m/s, jump overboard → swim, splash, wake), MKEY/LKEY/TKEY/PANELKEY, HUD/prompts, F1 sheet, photo mode and shell start all pass.
- Determinism: 960×540 default ×2 = **`E9520CE6…3BF71`** (`TW_RENDERWARM=0` same hash; `TW_SHORE_OFF=0`/`TW_OCEAN_OFF=2.7`/`TW_NOBRK=1`/`TW_CANOPYPROXY=0` A/B produce different results as expected); 2560 capture `TW_RENDERWARM=0/4` byte-identical on 17/20 views, the rest ≤8 LSB within tolerance; fallback switches verified (`TW_TAA=0`, `TW_RENDERSCALE=1`, `TW_TAAU=1`, `TW_BLOOMLEVELS=7`, `TW_EV_BENCH=0`, `TW_FFT_EVERY=1/2`, `TW_VSYNC=1`, `TW_COPYSCALE=1`).
- Performance (2560, vsync off, 122-frame avg / tail EMA; Wave 13 final exe): **20/20 views avg≥60, EMA 19/20 ≥70** (only night-aerial 63.69/67.64) — beach 89.56/99.33, pier 91.96/99.69, village 91.44/99.94, palms 98.47/107.24, sunFlare 93.35/100.87, waterline 88.48/95.72, swashFilm 99.15/107.45, sunset 90.43/97.61, sunsetWest 86.04/93.81, boatHelm 88.27/95.50, under 93.16/103.15, night-beach 82.79/87.26, night-pier 82.28/88.44, night-village 82.19/91.95, sunGlitter 78.18/79.18, swashAbove 79.13/78.71, boatFish 75.45/80.75, tLowSun 70.54/73.53, aerial 72.25/77.06, night-aerial 63.69/67.64. **Root cause + fix**: the avg-vs-EMA gap was the frame-0 cold start (beach 1023 ms, of which osg-render 979 ms = first-use GL program compile/link + texture/VBO upload; tLowSun 637 ms); `TW_RENDERWARM` (default 4, `=0` old path) runs 4 real render traversals in the frame-0 state before timing starts without advancing any sim, moving the cold compile into start-up (interactive first frame no longer hitches ~1 s; wall time unchanged); the 122-frame metric is unchanged. Same-exe A/B old→new: beach 64.4→91.9, aerial 53.3→70.4, tLowSun 52.9→70.2, night-aerial 49.0→63.3; `TW_FFT_EVERY` stays 3 (=4 no gain); `TW_FRAMELOG=1` per-frame diagnostics; `TW_VSYNC=1` ~46 avg present-bound on the test host.
- Full matrix, fps tables, assertions and residual risks: [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) (§0–§18). Reports: `docs/fidelity/m2/{forest4,village5,shore4,perf3}.md`.

## Highlights

- **Rendering & post**: beauty (AO, shafts, underwater, heat haze, thin film) → 9-level bloom → exposure meter → AirHaze/cloud transmittance → LensDroplets → LensFlare.js → MotionBlur → ACES/grade → FXAA/TAA; default `renderScale 0.8 + TAA`; opt-in true TAAU (`TW_TAAU=1`); half-res refraction source (`TW_COPYSCALE=0.5`, matching reference `RefractionPass scale 0.5`); SkyProClouds-equivalent 64³ Perlin-Worley clouds + weather field, SH9 ambient, ground bounce, 512² hill shadow, 3 cascades (4096/2048/2048²) + contact blobs.
- **Ocean & water**: FFT ocean (3 cascades, every 3rd frame), reference absorption `(0.42, 0.075, 0.035)`, `sandK=0.71` (reference-equivalent), in-scatter/backscatter/SSS, refraction/SSR/Snell window/thickness/shore foam, WakeSim wake & aeration, breakers, wet sand; per-pixel seabed on terrain, back-reef seagrass meadow, 366 rocks + 748 debris + PebbleField. Wave 13 coastline: `wetMirrorRefl` projects 40 m along the reflected ray into the scene copy (one texture fetch) so the pier/posts mirror in the wet film (`wFar 0.55`), white-band core fill `wwBand 0.34` + tighter lower edge + outer-band `aer` gate, wet-film caustic trim + cool dim; `bandGrazing/wetGrazing 0.30–0.42` keep top-down views unchanged; beach 19.61→**19.12** (−0.50 RMSE; SSIM −0.003 within tolerance), sunsetWest SSIM 0.7041→**0.7113**.
- **Vegetation**: 233 palms + 268 young palms (17-row non-uniform trunk rings + 9 sides, root lumps, 6 coconuts each, 14 fronds with fixed feather-gap AA, alpha-cutout shadow twin, far LOD 75 tiles), 44,548 ferns, broadleaf tropicals (banana 188 / monstera 1693 / elephant ear 24 / heliconia 70 / strelitiza 16), 18,343 canopy plants / 5 variants + **8-lobe per-crown shadow proxy (647,040 tris, shadow pass only; `TW_CANOPYPROXY=0`)** + far-canopy +10% fill. **Wave 13 layout-level re-bake**: exported the reference `hasVillage=true` scatter through the real `App.js` chain (32 footprints + 70 boardwalk segments + 15 pad flattens → **65,383 plants**, record/mask byte-identical to the reference JS bake; the C++ fallback `gen/tw_gen_veg.h` embeds the same layout so a clean checkout reproduces it); palms 32.81→**31.83**, village 31.58→**31.03**, aerial 27.68→**26.97**, tLowSun 27.87→27.71, pier→28.16; swashAbove +0.65 RMSE is the backshore tree-position tradeoff. No NPC added.
- **Village & buildings**: 7 chunks / 127,185 verts / 75,073 tris, 14 PBR maps baked with the reference WGSL TextureBaker; VDA1 vdata feeds reference WOOD/HARD palette data for 107,121 vertices; roof eave rust band + rib normals, per-plank paint variation, glass/curtains, dark horizontal-plank Joe's stall; Wave 12: eave/porch local occlusion (porch 0.42→0.32), cream wall 0.71→0.76, cylinder water tank handling, zero-gradient sign sampling (0.66→0.81), stall counter 0.21→0.134, and the reference plaza restored (thatched market stall 462 tris/1 draw, two benches, lamp post, barrels, fence; +~3.1k tris); houses with porches, railings, steps, roofs, chimneys, windows/doors/shutters/trim, signs and paint, Joe's Fish stand, Marta's shop, boardwalk and pier (Wave 11 detail pass); **Wave 13 night/detail**: 3 boardwalk path-light bodies + warm pools (`local_lights.inc` +6 → 105 sources), emissive lantern glass (`wood.frag` mat 3), night zenith env-spec damp on the C porch tin roof (band 19,31,51→8,11,20; ref 5,6,9), C cream wall 0.36→0.47, Joe stall wood/walls/roof darkened + `twStall` grain/knots/weathering, 3 upslope pathRef lamps; night-village 16.40→**14.59** (0.6376→**0.6504**); 120 box + 74 cylinder colliders.
- **Coastline (Wave 12)**: `ocean.vert` uses the reference smooth-max swash sheet (WaterSurface.js:198-223) so the film rides the sand instead of sinking at the trough → 30px→110px continuous mirror + edge foam; shore wave order aligned (`TW_SHORE_OFF` 2.7) so the white breaker band spans the full width at the reference rows; dry-sand radial streaks removed (drain 20%→5%, rill 25→15%); low-sun/night wet-mirror damping `twWetDim`; waterline review camera special case (+6mm eye offset). Beach band RMSE 45.17→34.67.
- **Systems**: 105 local lights (81 windows + 6 boat + 18 lamps, incl. 3 boardwalk path lights), moon/stars/flashlight, 18 fish species / 62 groups / 1996 individuals (byte-identical bake + prepass fix), 33 birds, whale (breach/tail/slick/blow), crabs, sea life; 35 audio events / 16 voices / 9 loops / 3 ambience layers (Win32 waveOut mixer over CC0 audio); app shell (keyart start, HUD, F1 sheet, photo mode, **Chinese settings panel** with per-section pop-out/close and a minimized pill); player walk/swim/crouch/jump/board/helm/ashore, boat camera 1st/3rd, wake, colliders, scripted tests.

## Quick start

Prerequisites: Windows 10/11 x64, VS 2022/2026 (MSVC 14.4x/14.5x), CMake ≥3.10, Node ≥22, ffmpeg, OpenSceneGraph 3.6.5, a desktop-buildable osgVerse tree, a real GPU. See `osgverse/applications/tidewater_demo/README.md` → Building.

This GitHub repo is the **port overlay** (replica part). Full buildable tree (with osgVerse engine): gitee branch `tidewater-osg` (<https://gitee.com/XiaoXiaowj/osgverse/tree/tidewater-osg>). To overlay: copy `osgverse/applications/tidewater_demo` and `osgverse/assets/shaders/tidewater` into an osgVerse worktree (`tools/` and `docs/` at the worktree root).

Runtime assets (~125 MiB: audio, whale, props, village maps, cloud shape, keyart) are **not** committed (derived from the upstream MIT/CC0 assets). Either download `tidewater-assets-v0.1.0.zip` from the GitHub Releases page and extract into `osgverse/applications/tidewater_demo/assets/`, or regenerate from the upstream clone:

```powershell
git clone https://github.com/dgreenheck/tidewater reference
cd reference; npm install; cd ..
node tools/assets/convert_audio.mjs
node tools/assets/convert_audio_events.mjs
node tools/assets/extract_cloudshape.mjs
node tools/assets/make_whale_assets.mjs
node tools/assets/repack_props.mjs
node tools/assets/ui_keyart.mjs
node tools/assets/bake_village_maps.mjs
```

Build: configure once (app README) then `powershell -NoProfile -ExecutionPolicy Bypass -File tools/build.ps1`; run `build/verse/bin/osgVerse_Tidewater.exe` with `TW_ASSET_DIR=.` set to the assets directory. Controls: `WASD` move, `Mouse` look, `Shift` sprint/boost, `Space` jump/up, `C` crouch/dive, `F` free camera, `E` interact, `V` boat camera, `L` flashlight, `T` pause time, `M` mute, `+/-`/`0` time flow, `H` settings panel, `P` photo mode, `F1` controls, `Esc` close/release.

## Open-source scope & license

- GitHub repo (port only): <https://github.com/WmjXiaoJun/tidewater-osg> — code/shaders/tools/docs/screenshots/videos; no upstream `reference/`, no runtime assets, no osgVerse/OSG engine.
- **Upstream osgVerse PR (Wang Rui)**: <https://gitee.com/xarray/osgverse/pulls/36> — clean branch `XiaoXiaowj/osgverse:tidewater-osg` on top of `xarray/osgverse` master (259 port files + 1 CMake line; mergeable). The gitee `tidewater-osg` branch is this PR branch (latest upstream master + port; the app only uses OSG + `osgVerse::globalInitialize`/`pipeline/Global.h`, identical upstream).
- MIT license (`LICENSE`); upstream Tidewater MIT © 2026 DRG Software Solutions LLC; osgVerse MIT © 2023-2025 Wang Rui; OpenSceneGraph OSGPL. See `NOTICE.md`.

## Known limitations

- 60 fps: **20/20 views avg≥60, EMA 19/20 ≥70** (only night-aerial 63.69/67.64; its steady cost is render + FFT upload ≈15 ms/frame); the old avg gap was the frame-0 ~1 s cold compile, now moved to start-up by `TW_RENDERWARM` (default 4; `=0` old path); `TW_VSYNC=1` ~46 avg present-bound on the test host.
- Approximations: TAAU opt-in (default 0), GTAO = hand-written horizon AO in beauty, AirHaze is screen-space + cloud transmittance, MotionBlur without velocity buffer, no 3D cloud volume.
- Residuals: waterline is a split view (above-water reference, 45.84/0.6278); aerial deep-water G/B low (26.97/0.4299); tLowSun ΔG −8.5; sunFlare +27R; **swashAbove layout-level RMSE +0.65 / SSIM −0.0013** (reference-accurate scatter backshore trees; within tolerance, still better than Wave 8); water band rows 600–640 still +35–50R (port shore wave is narrow at 648–690; profile/phase change not attempted), wet film slightly bright, bottom foam line thin, white-band peak 215 vs ref 198–204; Joe stall back wall still bright (84 vs 54; StallKit atlas possible), canopy impostor/far canopy still soft; NPC vendor not implemented; hillside scatter is now the reference layout (65,383 plants / C++ fallback byte-aligned).
- M3 game layer not implemented; Windows-only in practice.
- Settings panel is still 9 pages / 139 controls (reference 6 / 47) but fully Chinese with per-page and per-folder pop-out/close and a minimized pill; latest acceptance: `docs/fidelity/m2/acceptance.md` §18, final exe **14:18:32 / 3,374,080 B / sha256 `BEC31592…970F07E`**; reports `docs/fidelity/m2/{forest4,village5,shore4,perf3}.md`; demo clips re-recorded on the Wave 13 exe.

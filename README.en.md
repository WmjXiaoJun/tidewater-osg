# Tidewater · osgVerse Port

> A native desktop re-creation of [dgreenheck/tidewater](https://github.com/dgreenheck/tidewater)'s WebGPU tropical island, written in **C++17 + OpenSceneGraph + osgVerse**.
>
> Scope: **M0–M2** — reference assets and a trustworthy parity baseline, the main visuals, systems/atmosphere, app shell and player interaction. **M3 game layer is out of scope** (fishing loop, trading/shop, save, inventory, minimap).

![beach](docs/fidelity/media/screenshots/01-beach.jpg)

## Gallery

| | |
|---|---|
| ![village](docs/fidelity/media/screenshots/02-village.jpg) **Village & boardwalk** | ![pier](docs/fidelity/media/screenshots/03-pier.jpg) **Pier & shallows** |
| ![aerial](docs/fidelity/media/screenshots/04-aerial.jpg) **Bay from above** | ![palms](docs/fidelity/media/screenshots/05-palms.jpg) **Palm grove** |
| ![tlow](docs/fidelity/media/screenshots/06-tlow-sun.jpg) **Low sun / golden hour** | ![waterline](docs/fidelity/media/screenshots/07-waterline.jpg) **Waterline** |
| ![under](docs/fidelity/media/screenshots/08-underwater.jpg) **Underwater** | ![night](docs/fidelity/media/screenshots/09-night-village.jpg) **Night / local lights** |
| ![boat](docs/fidelity/media/screenshots/11-boat-wake.jpg) **Boat & wake** | ![f1](docs/fidelity/media/screenshots/13-f1-controls.jpg) **App shell / F1 controls** |

Side-by-side comparisons (left: reference / right: port): `docs/fidelity/media/screenshots/cmp-beach.jpg`, `cmp-village.jpg`, `cmp-tlow-sun.jpg`.

## Videos

- [Boat wake + chase camera (6 s, 1280×720, 60 fps)](docs/fidelity/media/boat_wake_6s.mp4)
- [Boardwalk → beach walk (5 s, 1280×720, 60 fps)](docs/fidelity/media/beach_walk_5s.mp4)

## Verification

20 reference cameras at 2560×1267, deterministic `--shot` (fixed dt 1/60, 120-frame warm-up, capture frame 120, T0 0.26), metrics via `tools/ref_capture/compare.mjs`:

| View | RMSE / SSIM | View | RMSE / SSIM |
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

- Wave 12 (final): 11/20 views clearly improved vs Wave 11 — beach 22.43→**19.61**, swashAbove 34.20→**31.17**, swashFilm 17.50→**15.09**, boatFish 62.62→**60.24**, boatHelm 31.87→**30.31**, night-beach 36.79→**35.12**, village 32.77→**31.58**, aerial 28.80→**27.68**, tLowSun 28.83→**27.87**, palms 33.58→**32.81**, waterline 46.30→**45.87/0.6279**; 20/20 within tolerance; small SSIM drift at low sun/night: sunsetWest −0.0098, night-pier −0.0097, sunset −0.0006, night-aerial −0.0008 (wet-film mirror damped via `twWetDim`; sunsetWest RMSE 31.62). 37/37 system assertions pass (fish 62 groups / 1996, `fish_check` byte-identical, audio 35/35 + 16 voices + 9 loops, birds 33, rocks 366, debris 768, pebbles 278, props 14, village maps 14/14, colliders 120/74, shadow cascades 4096/2048/2048², local lights 102, reef 1,944,815 verts, ocean rings 791 ...).
- Player loop (walk → board → helm → chase → jump → swim → ashore), boat drive, MKEY/LKEY/TKEY/PANELKEY, HUD/prompts, F1 sheet, photo mode and shell start all pass.
- Determinism: 960×540 default hash is reproducible; fallback switches verified (`TW_TAA=0`, `TW_RENDERSCALE=1`, `TW_TAAU=1`, `TW_BLOOMLEVELS=7`, `TW_EV_BENCH=0`, `TW_FFT_EVERY=1/2`, `TW_VSYNC=1`, `TW_COPYSCALE=1`).
- Performance (2560, vsync off, 122-frame avg / tail EMA; Wave 12 final exe): beach 63.6/95.2, pier 62.7/96.8, village 62.0/97.9, palms 65.4/105.3, sunFlare 58.6/110.3, boatHelm 62.7/99.8, under 60.1/100.5, night-beach 58.9/91.1; heavy aerial 53.1/74.0, tLowSun 52.6/75.3, night-aerial 49.1/67.9. Single-run matrix avg≥60 9/20 (warm re-test 11–12/20); **20/20 views hold ≥67.9 fps steady EMA**; `TW_VSYNC=1` is present-bound at ~46 avg on the test host.
- Full matrix, fps tables, assertions and residual risks: [`docs/fidelity/m2/acceptance.md`](docs/fidelity/m2/acceptance.md) (§0–§16).

## Highlights

- **Rendering & post**: beauty (AO, shafts, underwater, heat haze, thin film) → 9-level bloom → exposure meter → AirHaze/cloud transmittance → LensDroplets → LensFlare.js → MotionBlur → ACES/grade → FXAA/TAA; default `renderScale 0.8 + TAA`; opt-in true TAAU (`TW_TAAU=1`); half-res refraction source (`TW_COPYSCALE=0.5`, matching reference `RefractionPass scale 0.5`); SkyProClouds-equivalent 64³ Perlin-Worley clouds + weather field, SH9 ambient, ground bounce, 512² hill shadow, 3 cascades (4096/2048/2048²) + contact blobs.
- **Ocean & water**: FFT ocean (3 cascades, every 3rd frame), reference absorption `(0.42, 0.075, 0.035)`, `sandK=0.71` (reference-equivalent), in-scatter/backscatter/SSS, refraction/SSR/Snell window/thickness/shore foam, WakeSim wake & aeration, breakers, wet sand; per-pixel seabed on terrain, back-reef seagrass meadow, 366 rocks + 768 debris + PebbleField.
- **Vegetation**: 231 palms + 292 young palms (17-row non-uniform trunk rings + 9 sides, root lumps, 6 coconuts each, 14 fronds with fixed feather-gap AA, alpha-cutout shadow twin, far LOD 70 tiles), 44,551 ferns, broadleaf tropicals (banana/monstera/elephant ear/heliconia/strelitzia), 18,331 canopy plants / 5 variants + **8-lobe per-crown shadow proxy (646,808 tris, shadow pass only; `TW_CANOPYPROXY=0`)** + far-canopy +10% fill; hillside went from black blobs to trunks/lobed crowns/dappled understory.
- **Village & buildings**: 7 chunks / 127,185 verts / 75,073 tris, 14 PBR maps baked with the reference WGSL TextureBaker; VDA1 vdata feeds reference WOOD/HARD palette data for 107,121 vertices; roof eave rust band + rib normals, per-plank paint variation, glass/curtains, dark horizontal-plank Joe's stall; Wave 12: eave/porch local occlusion (porch 0.42→0.32), cream wall 0.71→0.76, cylinder water tank handling, zero-gradient sign sampling (0.66→0.81), stall counter 0.21→0.134, and the reference plaza restored (thatched market stall 462 tris/1 draw, two benches, lamp post, barrels, fence; +~3.1k tris); houses with porches, railings, steps, roofs, chimneys, windows/doors/shutters/trim, signs and paint, Joe's Fish stand, Marta's shop, boardwalk and pier (Wave 11 detail pass); 120 box + 74 cylinder colliders.
- **Coastline (Wave 12)**: `ocean.vert` uses the reference smooth-max swash sheet (WaterSurface.js:198-223) so the film rides the sand instead of sinking at the trough → 30px→110px continuous mirror + edge foam; shore wave order aligned (`TW_SHORE_OFF` 2.7) so the white breaker band spans the full width at the reference rows; dry-sand radial streaks removed (drain 20%→5%, rill 25→15%); low-sun/night wet-mirror damping `twWetDim`; waterline review camera special case (+6mm eye offset). Beach band RMSE 45.17→34.67.
- **Systems**: 102 local lights (81 windows + 6 boat + 15 lamps), moon/stars/flashlight, 18 fish species / 62 groups / 1996 individuals (byte-identical bake + prepass fix), 33 birds, whale (breach/tail/slick/blow), crabs, sea life; 35 audio events / 16 voices / 9 loops / 3 ambience layers (Win32 waveOut mixer over CC0 audio); app shell (keyart start, HUD, F1 sheet, photo mode, **Chinese settings panel** with per-section pop-out/close and a minimized pill); player walk/swim/crouch/jump/board/helm/ashore, boat camera 1st/3rd, wake, colliders, scripted tests.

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
- MIT license (`LICENSE`); upstream Tidewater MIT © 2026 DRG Software Solutions LLC; osgVerse MIT © 2023-2025 Wang Rui; OpenSceneGraph OSGPL. See `NOTICE.md`.

## Known limitations

- 60 fps: 20/20 views ≥68 fps steady EMA, but warm-up-inclusive avg <60 on heavy views (night-aerial/tLowSun/aerial etc.); `TW_VSYNC=1` ~46 avg on the test host.
- Approximations: TAAU opt-in (default 0), GTAO = hand-written horizon AO in beauty, AirHaze is screen-space + cloud transmittance, MotionBlur without velocity buffer, no 3D cloud volume.
- Residuals: waterline is a split view (reference is above-water); aerial deep-water G/B low; tLowSun ΔG −8.4; sunFlare +27R.
- M3 game layer not implemented; Windows-only in practice.
- Wave 12 residuals: sunsetWest SSIM −0.0098 / night-pier −0.0097 (within tolerance, wet film slightly bright at low sun/night); water band rows 630–650 still +20–30R brighter than reference, wet film +10R, pier-post SSR reflection weak, bottom foam line thin; hillside scatter layout still differs (reference `hasVillage=true` rebake not done).
- Settings panel is still 9 pages / 139 controls (reference 6 / 47) but fully Chinese with per-page and per-folder pop-out/close and a minimized pill; latest acceptance: `docs/fidelity/m2/acceptance.md` §17 (+§17.1), final exe 08:38:55 / 3,362,304 B / sha256 `55F3C828…1303110`.

# Shared timeline + asset paths for the Tidewater promo video pipeline.
#   tools/promo/make_overlays.py  -> tmp/promo/build/overlays/*.png
#   tools/promo/make_audio.py     -> tmp/promo/build/soundtrack.wav
#   tools/promo/build_promo.py    -> docs/fidelity/media/promo/tidewater_promo_1080p60.mp4
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PROMO = os.path.join(ROOT, "docs", "fidelity", "media", "promo")
CLIPS = os.path.join(PROMO, "clips")
UI = os.path.join(PROMO, "ui")
BUILD = os.path.join(ROOT, "tmp", "promo", "build")
OVERLAYS = os.path.join(BUILD, "overlays")
AUDIO_SRC = os.path.join(ROOT, "osgverse", "applications", "game_tidewater", "assets", "audio")
FFMPEG = os.environ.get("FFMPEG", r"C:\Program Files\nodejs\ffmpeg.exe")

FPS = 60
W, H = 1920, 1080

# Captions: name -> (kicker number, kicker label, Chinese title, one-line description)
CAPTIONS = {
    "beach":   ("01", "FIRST-PERSON WALK",   "第一人称漫步", "沿着沙滩走向潮线，看浪花一层层漫过脚边"),
    "aerial":  ("02", "AERIAL VIEW",         "俯瞰海湾",     "C++ 实时生成的地形与礁盘，栈桥尽头就是整片碧海"),
    "boat":    ("03", "BOAT & WAKE",         "驾船出海",     "实时 WakeSim 尾迹、曝气与水花，追尾镜头随船而行"),
    "dive":    ("04", "SWIM & DIVE",         "跃入浅海",     "从栈桥下涉水出发，一头扎进清澈见底的浅海"),
    "under":   ("05", "UNDERWATER REEF",     "珊瑚礁与鱼群", "18 种鱼 · 62 群 · 1,996 尾，Snell 窗、焦散与水下吸收"),
    "tlowsun": ("06", "GOLDEN HOUR",         "黄金时刻",     "17.6 时的斜阳洒满海湾，山影与云影缓缓移动"),
    "sunset":  ("07", "SUNSET BEACH",        "落日沙滩",     "动态天空与体积云，把最后一缕光留在湿沙上"),
    "night":   ("08", "NIGHT VILLAGE",       "夜色村落",     "105 盏局部灯火亮起，窗光、路灯与月光一起收尾"),
    "village": ("09", "VILLAGE & BOARDWALK", "村落与栈道",   "7 个 chunk · 127,185 顶点 · 14 张烘焙 PBR 贴图"),
    "palms":   ("10", "PALM GROVE",          "海岸棕榈林",   "233 棵棕榈、268 棵幼棕榈，全岛 65,383 株植被随风摇曳"),
    "f1":      ("11", "CONTROLS",            "全中文控制表", "WASD / 鼠标 / E / V / P / H / F11 …… 按 F1 随时查看"),
    "hud":     ("12", "HUD & PHOTO MODE",    "HUD 与拍照模式", "帧率、时刻、模式与键位提示；按 P 隐藏界面，只留风景"),
    "tech":    ("13", "BUILT WITH OSG & C++", "OSG C++ 原生实现", "OpenSceneGraph 场景图 + osgVerse 渲染框架，全部逻辑与着色器均为 C++17"),
}

# Timeline.  Each entry:
#   name, src (path relative to CLIPS or UI or absolute), dur seconds, trans = crossfade to NEXT (0 = hard cut)
#   grade: ffmpeg filter snippet applied to the base picture; move: (z0, z1, px0, py0, px1, py1) Ken-Burns
#   caption: key in CAPTIONS (or None); still: still-image input; overlay: full-frame RGBA overlay name
SEGMENTS = [
    dict(name="intro",   src=os.path.join(UI, "start.png"), still=True, dur=6.0, trans=0.6,
         move=(1.00, 1.055, 0.5, 0.5, 0.5, 0.62), overlay="intro_tag.png", fade_in=0.9),
    dict(name="beach",   src=os.path.join(CLIPS, "01_beach_walk.mp4"), dur=5.6, trans=0.5,
         grade="eq=contrast=1.04:saturation=1.08:brightness=0.004", caption="beach"),
    dict(name="aerial",  src=os.path.join(CLIPS, "02_aerial_bay.mp4"), dur=5.0, trans=0.5,
         grade="eq=contrast=1.05:saturation=1.10", move=(1.02, 1.10, 0.50, 0.50, 0.47, 0.50), caption="aerial"),
    dict(name="boat",    src=os.path.join(CLIPS, "03_boat_wake.mp4"), dur=7.2, trans=0.5,
         grade="eq=contrast=1.04:saturation=1.06:brightness=0.004", caption="boat"),
    dict(name="dive",    src=os.path.join(CLIPS, "04_dive_underwater.mp4"), dur=2.6, trans=0.4,
         grade="eq=contrast=1.04:saturation=1.08:gamma=1.05:brightness=0.01", caption="dive"),
    dict(name="under",   src=os.path.join(CLIPS, "05_reef_wide.mp4"), dur=4.0, trans=0.5,
         grade="eq=gamma=1.40:contrast=1.08:saturation=1.15:brightness=0.05",
         move=(1.09, 1.00, 0.50, 0.50, 0.50, 0.50), caption="under"),
    dict(name="tlowsun", src=os.path.join(CLIPS, "11_tlow_sun.mp4"), dur=2.8, trans=0.5,
         grade="eq=contrast=1.05:saturation=1.08:brightness=0.008",
         move=(1.06, 1.00, 0.50, 0.50, 0.50, 0.50), caption="tlowsun"),
    dict(name="sunset",  src=os.path.join(CLIPS, "07_sunset_beach.mp4"), dur=5.0, trans=0.6,
         grade="eq=contrast=1.05:saturation=1.10:brightness=0.012",
         move=(1.00, 1.07, 0.50, 0.50, 0.54, 0.50), caption="sunset"),
    dict(name="night",   src=os.path.join(CLIPS, "08_night_village.mp4"), dur=5.3, trans=0.5,
         grade="eq=gamma=1.22:brightness=0.022:contrast=1.03:saturation=1.05", caption="night"),
    dict(name="village", src=os.path.join(CLIPS, "09_village_day.mp4"), dur=2.8, trans=0.4,
         grade="eq=contrast=1.04:saturation=1.08", move=(1.00, 1.06, 0.50, 0.50, 0.50, 0.50), caption="village"),
    dict(name="palms",   src=os.path.join(CLIPS, "10_palms.mp4"), dur=2.6, trans=0.4,
         grade="eq=contrast=1.04:saturation=1.08", move=(1.06, 1.00, 0.50, 0.50, 0.50, 0.50), caption="palms"),
    dict(name="f1",      src=os.path.join(UI, "f1_controls.png"), still=True, dur=3.6, trans=0.5,
         move=(1.00, 1.035, 0.5, 0.5, 0.5, 0.5), caption="f1"),
    dict(name="panel",   src=os.path.join(CLIPS, "02_aerial_bay.mp4"), dur=5.0, trans=0.5,
         grade="gblur=sigma=14,eq=gamma=0.80:brightness=-0.06:saturation=0.85", overlay="panel_overlay.png"),
    dict(name="hud",     src=os.path.join(UI, "hud.png"), still=True, dur=3.0, trans=0.5,
         move=(1.00, 1.04, 0.5, 0.5, 0.5, 0.5), caption="hud"),
    dict(name="tech",    src=os.path.join(CLIPS, "08_night_village.mp4"), dur=4.8, trans=0.5,
         grade="gblur=sigma=20,eq=gamma=1.30:brightness=0.04:saturation=0.92", overlay="tech_overlay.png"),
    dict(name="outro",   src=os.path.join(OVERLAYS, "outro_base.png"), still=True, dur=6.5, trans=0.0,
         move=(1.06, 1.00, 0.5, 0.5, 0.5, 0.5), overlay="outro_overlay.png", fade_out=1.2),
]


def timeline():
    """Return list of (segment, start_on_output_timeline, crossfade_to_next)."""
    out = []
    t = 0.0
    for i, s in enumerate(SEGMENTS):
        out.append((s, t))
        nxt = s.get("trans", 0.0)
        t += s["dur"] - (nxt if i < len(SEGMENTS) - 1 else 0.0)
    total = out[-1][1] + SEGMENTS[-1]["dur"]
    return out, total

# Generates all RGBA / RGB overlay artwork for the Tidewater promo video with Pillow.
#   python tools/promo/make_overlays.py
# Outputs to tmp/promo/build/overlays/:
#   cap_<key>.png      lower-third caption bar for every caption in timeline.CAPTIONS
#   intro_tag.png      tagline card overlaid on the start screen
#   panel_overlay.png  settings-panel showcase over a blurred aerial plate
#   outro_base.png     darkened, blurred sunset plate (opaque)
#   outro_overlay.png  closing title + feature stats
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import CAPTIONS, CLIPS, FFMPEG, H, OVERLAYS, W  # noqa: E402

LATIN = r"C:\Windows\Fonts\bahnschrift.ttf"
CN_REG = r"C:\Windows\Fonts\msyh.ttc"
CN_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
CN_LIGHT = r"C:\Windows\Fonts\msyhl.ttc"

TEAL = (47, 214, 196)
WHITE = (244, 248, 250)
MUTED = (176, 194, 206)
DIM = (128, 148, 162)
NAVY = (5, 11, 18)

_font_cache = {}


def latin(size, weight="SemiBold", width="Normal"):
    key = (size, weight, width)
    if key not in _font_cache:
        f = ImageFont.truetype(LATIN, size)
        name = weight if width == "Normal" else f"{weight} {width}"
        f.set_variation_by_name(name)
        _font_cache[key] = f
    return _font_cache[key]


def cn(size, weight="regular"):
    key = (size, weight)
    if key not in _font_cache:
        path = {"regular": CN_REG, "bold": CN_BOLD, "light": CN_LIGHT}[weight]
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def tracked_width(text, font, tracking=0.0):
    return sum(font.getlength(ch) for ch in text) + tracking * max(0, len(text) - 1)


def draw_tracked(draw, x, y, text, font, fill, tracking=0.0):
    """Draw text with per-character tracking; x is the left edge, y the top."""
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill)
        cx += font.getlength(ch) + tracking
    return cx


def soft_shadow(canvas, draw_fn, blur=10, offset=(0, 5), opacity=170):
    """Render draw_fn(draw) onto a blurred black layer, composite under, return canvas."""
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    draw_fn(d, (0, 0, 0, opacity))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    shifted = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shifted.paste(sh, offset)
    return Image.alpha_composite(canvas, shifted)


def rounded_rect_mask(size, radius):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255)
    return m


def paste_card(canvas, card, xy, radius=12, shadow_blur=26, shadow_offset=(0, 18), shadow_alpha=190,
               border=(47, 214, 196, 64)):
    """Paste an RGBA card with rounded corners, drop shadow and a thin border."""
    x, y = xy
    w, h = card.size
    mask = rounded_rect_mask((w, h), radius)
    # shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", (w, h), (0, 0, 0, shadow_alpha)), (x + shadow_offset[0], y + shadow_offset[1]), mask)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow_blur))
    canvas = Image.alpha_composite(canvas, sh)
    # card
    layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    layer.paste(card, (x, y), mask)
    canvas = Image.alpha_composite(canvas, layer)
    # border
    bd = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(bd).rounded_rectangle([x, y, x + w - 1, y + h - 1], radius=radius, outline=border, width=1)
    return Image.alpha_composite(canvas, bd)


# ----------------------------------------------------------------------------------------
# Lower-third caption bar
# ----------------------------------------------------------------------------------------
def make_caption(key):
    num, kicker, title, desc = CAPTIONS[key]
    # bottom scrim: transparent -> deep navy
    ys = np.arange(H, dtype=np.float32)
    a = np.clip((ys - 620.0) / (H - 620.0), 0.0, 1.0) ** 1.7 * 214.0
    scrim = np.zeros((H, W, 4), np.uint8)
    scrim[..., 0], scrim[..., 1], scrim[..., 2] = 6, 12, 20
    scrim[..., 3] = np.repeat(a[:, None], W, axis=1).astype(np.uint8)
    img = Image.fromarray(scrim, "RGBA")

    f_num = latin(27, "Bold")
    f_lab = latin(26, "SemiBold")
    f_tit = cn(60, "bold")
    f_des = cn(28, "regular")

    X = 96
    y_kick = 880
    num_w = tracked_width(num, f_num, 2.0)
    label_x = X + 30 + num_w + 14 + 12

    def text_layer(d, col=None):
        draw_tracked(d, X + 30, y_kick, num, f_num, col or TEAL, 2.0)
        d.text((X + 30 + num_w + 14, y_kick - 1), "/", font=latin(26, "Regular"), fill=col or DIM)
        draw_tracked(d, label_x, y_kick, kicker, f_lab, col or MUTED, 3.2)
        d.text((X + 28, 908), title, font=f_tit, fill=col or WHITE)
        d.text((X + 30, 1000), desc, font=f_des, fill=col or (212, 225, 234))

    img = soft_shadow(img, text_layer, blur=8, offset=(0, 4), opacity=185)
    text_layer(ImageDraw.Draw(img))

    # accent bar
    bar = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(bar).rounded_rectangle([X, y_kick + 4, X + 5, 1034], radius=2, fill=TEAL + (255,))
    img = Image.alpha_composite(img, bar)
    img.save(os.path.join(OVERLAYS, f"cap_{key}.png"), optimize=True)
    return img


# ----------------------------------------------------------------------------------------
# Intro tagline card
# ----------------------------------------------------------------------------------------
def make_intro_tag():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    kicker = "REAL-TIME OCEAN & ISLAND SANDBOX"
    sub = "用 C++17 + OpenSceneGraph + osgVerse 原生实时渲染"
    f_k = latin(24, "SemiBold")
    f_s = cn(30, "regular")
    kw = tracked_width(kicker, f_k, 5.2)
    sw = f_s.getlength(sub)
    cw = max(kw, sw) + 92
    cx0 = (W - cw) / 2
    y0 = 908
    h = 106
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([cx0, y0, cx0 + cw, y0 + h], radius=18, fill=(7, 15, 24, 138))
    ImageDraw.Draw(card).rounded_rectangle([cx0, y0, cx0 + cw, y0 + h], radius=18, outline=(47, 214, 196, 70), width=1)
    img = Image.alpha_composite(img, card)

    cxk = (W - kw) / 2
    cxs = (W - sw) / 2
    draw_tracked(ImageDraw.Draw(img), cxk, y0 + 20, kicker, f_k, TEAL + (255,), 5.2)
    ImageDraw.Draw(img).text((cxs, y0 + 54), sub, font=f_s, fill=WHITE + (255,))
    img.save(os.path.join(OVERLAYS, "intro_tag.png"), optimize=True)
    return img


# ----------------------------------------------------------------------------------------
# Settings panel showcase
# ----------------------------------------------------------------------------------------
def load_panel(name, target_h):
    p = Image.open(os.path.join(os.path.dirname(CLIPS), "ui", name)).convert("RGBA")
    if p.height != target_h:
        w = round(p.width * target_h / p.height)
        p = p.resize((w, target_h), Image.LANCZOS)
    return p


def add_text_shadow(canvas, txt, blur=7, offset=(0, 3), opacity=0.78):
    """Composite an RGBA text layer over canvas with a blurred black shadow derived from its alpha."""
    a = txt.split()[3].filter(ImageFilter.GaussianBlur(blur))
    a = a.point(lambda v: int(v * opacity))
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    sh.putalpha(a)
    shifted = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shifted.paste(sh, offset)
    return Image.alpha_composite(Image.alpha_composite(canvas, shifted), txt)


def make_panel_overlay():
    # top / bottom scrims keep the header and labels legible over any blurred plate
    ys = np.arange(H, dtype=np.float32)
    top = np.clip((330.0 - ys) / 330.0, 0.0, 1.0) ** 1.15 * 218.0
    bot = np.clip((ys - 810.0) / (H - 810.0), 0.0, 1.0) ** 1.4 * 200.0
    alpha = np.clip(top + bot, 0, 224)
    scrim = np.zeros((H, W, 4), np.uint8)
    scrim[..., 0], scrim[..., 1], scrim[..., 2] = 6, 12, 20
    scrim[..., 3] = np.repeat(alpha[:, None], W, axis=1).astype(np.uint8)
    img = Image.fromarray(scrim, "RGBA")

    # header text stored separately so a soft shadow can be added on top of the scrim
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    X = 96
    draw_tracked(hd, X + 2, 56, "LIVE TUNING", latin(24, "SemiBold"), TEAL + (255,), 4.6)
    hd.text((X - 2, 86), "实时设置面板", font=cn(56, "bold"), fill=WHITE + (255,))
    hd.text((X + 2, 168), "画质、模拟、相机与音频参数集中管理，拖动滑块当场生效", font=cn(27, "regular"),
            fill=(224, 235, 242, 255))
    img = add_text_shadow(img, head, blur=8, offset=(0, 3), opacity=0.72)

    card_h = 700
    card_y = 232
    left = load_panel("panel_ocean.png", card_h)
    right = load_panel("panel_sim.png", card_h)
    gap = 132
    total = left.width + gap + right.width
    lx = (W - total) // 2
    rx = lx + left.width + gap
    img = paste_card(img, left, (lx, card_y))
    img = paste_card(img, right, (rx, card_y))

    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(txt)
    f_lab = cn(25, "regular")

    def label(cx, text, tag):
        f_tag = latin(20, "SemiBold")
        tw = tracked_width(tag, f_tag, 2.4)
        w = f_lab.getlength(text)
        x0 = cx - (w + 14 + tw) / 2
        d.rounded_rectangle([x0, 966, x0 + 5, 990], radius=2, fill=TEAL + (255,))
        d.text((x0 + 16, 960), text, font=f_lab, fill=(228, 238, 244, 255))
        draw_tracked(d, x0 + 16 + w + 14, 967, tag, f_tag, (150, 170, 184, 255), 2.4)

    label(lx + left.width / 2, "海洋 · 海浪 / 水体", "OCEAN")
    label(rx + right.width / 2, "模拟 · 时间 / 生物 / 场景对象", "SIMULATION")

    hint = "Tab / Shift+Tab 切换页面 · H 隐藏或弹出 · 每个分组可单独关闭"
    hw = f_lab.getlength(hint)
    d.text(((W - hw) / 2, 1018), hint, font=f_lab, fill=(196, 210, 221, 255))
    img = add_text_shadow(img, txt, blur=6, offset=(0, 2), opacity=0.8)
    img.save(os.path.join(OVERLAYS, "panel_overlay.png"), optimize=True)
    return img



# ----------------------------------------------------------------------------------------
# OSG / C++ tech card
# ----------------------------------------------------------------------------------------
def make_tech_overlay():
    ys = np.arange(H, dtype=np.float32)
    top = np.clip((300.0 - ys) / 300.0, 0.0, 1.0) ** 1.15 * 224.0
    bot = np.clip((ys - 760.0) / (H - 760.0), 0.0, 1.0) ** 1.3 * 200.0
    alpha = np.clip(top + bot, 0, 228)
    scrim = np.zeros((H, W, 4), np.uint8)
    scrim[..., 0], scrim[..., 1], scrim[..., 2] = 6, 12, 20
    scrim[..., 3] = np.repeat(alpha[:, None], W, axis=1).astype(np.uint8)
    img = Image.fromarray(scrim, "RGBA")

    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    X = 96
    draw_tracked(hd, X + 2, 54, "BUILT WITH OSG & C++", latin(24, "SemiBold"), TEAL + (255,), 4.6)
    hd.text((X - 2, 84), "OSG C++ 原生实现", font=cn(58, "bold"), fill=WHITE + (255,))
    hd.text((X + 2, 169), "不套用现成游戏引擎：基于 OpenSceneGraph 与 osgVerse 的 C++17 原生实时程序",
            font=cn(27, "regular"), fill=(224, 236, 243, 255))
    img = add_text_shadow(img, head, blur=8, offset=(0, 3), opacity=0.72)

    cards = [
        ("C++17", "LANGUAGE", "纯 C++ 原生实现", "69 个源文件 · 66,506 行代码，没有脚本层"),
        ("OSG 3.6.5", "SCENE GRAPH", "OpenSceneGraph", "场景图、几何体与渲染状态由 OSG 管理"),
        ("osgVerse", "FRAMEWORK", "渲染管线与着色器库", "GBuffer、阴影、后处理与全部 GLSL 着色器"),
        ("GLSL", "SHADERS", "着色器内嵌于 C++", "FFT 海浪 · 体积云 · 焦散与水下吸收实时计算"),
    ]
    cw, ch = 848, 190
    gap_x, gap_y = 32, 24
    x0 = (W - (cw * 2 + gap_x)) // 2
    y0 = 268

    card_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card_layer)
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(txt)
    f_tag = latin(46, "Bold")
    f_small = latin(18, "SemiBold")
    f_title = cn(29, "bold")
    f_desc = cn(24, "regular")
    for i, (tag, small, title, desc) in enumerate(cards):
        cx = x0 + (i % 2) * (cw + gap_x)
        cy = y0 + (i // 2) * (ch + gap_y)
        cd.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=16, fill=(9, 18, 28, 206),
                             outline=(47, 214, 196, 70), width=1)
        cd.rounded_rectangle([cx, cy + 28, cx + 5, cy + ch - 28], radius=2, fill=TEAL + (255,))
        # left tag block
        lx = cx + 38
        td.text((lx, cy + 50), tag, font=f_tag, fill=TEAL + (255,))
        draw_tracked(td, lx + 2, cy + 118, small, f_small, (146, 166, 180, 255), 2.8)
        # divider
        cd.line([cx + 300, cy + 36, cx + 300, cy + ch - 36], fill=(255, 255, 255, 38), width=1)
        # right text
        td.text((cx + 334, cy + 44), title, font=f_title, fill=WHITE + (255,))
        td.text((cx + 334, cy + 98), desc, font=f_desc, fill=(204, 220, 230, 255))

    img = Image.alpha_composite(img, card_layer)
    img = add_text_shadow(img, txt, blur=6, offset=(0, 2), opacity=0.72)

    foot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(foot)
    line = "所有画面均由该 C++ / OSG 程序实时渲染并逐帧录制 · 无预渲染视频或离线烘焙动画"
    f_foot = cn(28, "regular")
    fd.text(((W - f_foot.getlength(line)) / 2, 704), line, font=f_foot, fill=(226, 236, 243, 255))
    img = add_text_shadow(img, foot, blur=6, offset=(0, 2), opacity=0.8)
    img.save(os.path.join(OVERLAYS, "tech_overlay.png"), optimize=True)
    return img


# ----------------------------------------------------------------------------------------
# Outro plate + overlay
# ----------------------------------------------------------------------------------------
def vignette(arr, strength=0.55, power=2.2):
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx - w / 2) / (w / 2)
    ny = (yy - h / 2) / (h / 2)
    r = np.sqrt(nx * nx + ny * ny) / 1.4142
    return 1.0 - strength * np.clip(r, 0, 1) ** power


def make_outro_base():
    raw = os.path.join(OVERLAYS, "_outro_raw.png")
    src = os.path.join(CLIPS, "07_sunset_beach.mp4")
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-ss", "2.5", "-i", src, "-frames:v", "1",
                    "-vf", "gblur=sigma=26,eq=gamma=0.74:brightness=-0.10:saturation=0.80", raw], check=True)
    plate = Image.open(raw).convert("RGB").resize((W, H), Image.LANCZOS)
    arr = np.asarray(plate).astype(np.float32)

    # deep navy tint + vertical gradient (darker top and bottom, glow kept around the horizon)
    ys = np.linspace(0, 1, H, dtype=np.float32)
    v = 0.42 + 0.34 * np.exp(-((ys - 0.56) / 0.20) ** 2)
    arr = arr * v[:, None, None] + np.array(NAVY, np.float32)[None, None, :] * (1.0 - v)[:, None, None] * 0.85
    arr *= vignette(arr)[..., None]
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    Image.fromarray(arr, "RGB").save(os.path.join(OVERLAYS, "outro_base.png"), optimize=True)

    # tiny warm glow overlay baked as base too
    out = Image.open(os.path.join(OVERLAYS, "outro_base.png")).convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W / 2 - 620, 470, W / 2 + 620, 760], fill=(255, 168, 96, 46))
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    out = Image.alpha_composite(out, glow).convert("RGB")
    out.save(os.path.join(OVERLAYS, "outro_base.png"), optimize=True)
    os.remove(raw)


def make_outro_overlay():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    kicker = "A REAL-TIME ISLAND & OCEAN SANDBOX"
    f_k = latin(28, "SemiBold")
    kw = tracked_width(kicker, f_k, 7.0)
    draw_tracked(d, (W - kw) / 2, 236, kicker, f_k, TEAL + (255,), 7.0)

    f_t = latin(132, "Bold")
    title = "TIDEWATER"
    tw = tracked_width(title, f_t, 26.0)
    title_layer = lambda dr, col: draw_tracked(dr, (W - tw) / 2, 296, title, f_t, col, 26.0)
    img = soft_shadow(img, title_layer, blur=18, offset=(0, 8), opacity=200)
    title_layer(ImageDraw.Draw(img), WHITE + (255,))

    d = ImageDraw.Draw(img)
    d.rounded_rectangle([W / 2 - 86, 492, W / 2 + 86, 496], radius=2, fill=TEAL + (235,))
    sub = "用 C++17 + OpenSceneGraph + osgVerse 复刻的实时海洋与海岛"
    f_s = cn(35, "regular")
    d.text(((W - f_s.getlength(sub)) / 2, 520), sub, font=f_s, fill=(236, 243, 247, 255))

    stats = [
        ("18", "种鱼 · 62 群 · 1,996 尾"),
        ("127,185", "村落顶点 · 14 张烘焙 PBR 贴图"),
        ("105", "盏局部灯火 · 实时昼夜循环"),
        ("65,383", "株植被 · 233 棵棕榈"),
    ]
    f_big = latin(62, "Bold")
    f_small = cn(24, "regular")
    col_w = 360
    gap = 44
    total = col_w * len(stats) + gap * (len(stats) - 1)
    x0 = (W - total) / 2
    y_stat = 640

    stat_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stat_layer)
    for i, (big, small) in enumerate(stats):
        cx = x0 + i * (col_w + gap) + col_w / 2
        bw = tracked_width(big, f_big, 1.5)
        draw_tracked(sd, cx - bw / 2, y_stat, big, f_big, TEAL + (255,), 1.5)
        sw = f_small.getlength(small)
        sd.text((cx - sw / 2, y_stat + 82), small, font=f_small, fill=(206, 220, 229, 255))
        if i:
            lx = x0 + i * (col_w + gap) - gap / 2
            sd.line([lx, y_stat + 14, lx, y_stat + 104], fill=(255, 255, 255, 46), width=1)
    img = Image.alpha_composite(img, stat_layer)

    d = ImageDraw.Draw(img)
    f_note = cn(26, "regular")
    note = "所有画面均由 C++17 + OSG 程序实时渲染录制 · 1920×1080 @ 60 fps"
    d.text(((W - f_note.getlength(note)) / 2, 838), note, font=f_note, fill=(190, 206, 217, 255))

    f_foot = latin(20, "Regular")
    f_foot_cn = cn(21, "regular")
    left = "UPSTREAM PROTOTYPE  dgreenheck/tidewater"
    right = "osgVerse 复刻版技术演示 · 本片为实时画面实录"
    lw = tracked_width(left, f_foot, 2.6)
    rw = f_foot_cn.getlength(right)
    gap = 28
    x0 = (W - (lw + gap * 4 + rw)) / 2
    y_foot = 966
    draw_tracked(d, x0, y_foot + 2, left, f_foot, DIM + (255,), 2.6)
    dx = x0 + lw + gap * 2
    d.ellipse([dx, y_foot + 8, dx + 5, y_foot + 13], fill=TEAL + (220,))
    d.text((dx + gap * 2 - 4, y_foot), right, font=f_foot_cn, fill=DIM + (255,))

    img.save(os.path.join(OVERLAYS, "outro_overlay.png"), optimize=True)
    return img


def preview(img, name, bg=(24, 34, 46, 255)):
    """Save an opaque JPEG preview of an overlay over a neutral dark background."""
    base = Image.new("RGBA", img.size, bg)
    flat = Image.alpha_composite(base, img).convert("RGB")
    flat.save(os.path.join(OVERLAYS, "_prev_" + name + ".jpg"), quality=88)


def main():
    os.makedirs(OVERLAYS, exist_ok=True)
    for key in CAPTIONS:
        img = make_caption(key)
        preview(img, "cap_" + key)
    preview(make_intro_tag(), "intro_tag")
    preview(make_panel_overlay(), "panel_overlay", (40, 70, 92, 255))
    preview(make_tech_overlay(), "tech_overlay", (40, 70, 92, 255))
    make_outro_base()
    img = make_outro_overlay()
    base = Image.open(os.path.join(OVERLAYS, "outro_base.png")).convert("RGBA")
    Image.alpha_composite(base, img).convert("RGB").save(os.path.join(OVERLAYS, "_prev_outro.jpg"), quality=88)
    print("overlays written to", OVERLAYS)
    for fn in sorted(os.listdir(OVERLAYS)):
        if fn.endswith(".png"):
            im = Image.open(os.path.join(OVERLAYS, fn))
            print(f"  {fn:24s} {im.size} {im.mode}")


if __name__ == "__main__":
    main()

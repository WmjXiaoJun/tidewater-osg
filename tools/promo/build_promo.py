# Assembles the Tidewater promo video from tools/promo/timeline.py.
#   1. renders each segment (grade, Ken-Burns move, overlay card, fades) to tmp/promo/build/segs/<name>.mp4
#   2. crossfades all segments together with ffmpeg xfade and muxes tmp/promo/build/soundtrack.wav
# Output: docs/fidelity/media/promo/tidewater_promo_1080p60.mp4
#   python tools/promo/build_promo.py [--force-segs] [--only seg1,seg2] [--final-only]
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import BUILD, CAPTIONS, FFMPEG, FPS, H, OVERLAYS, PROMO, SEGMENTS, W, timeline  # noqa: E402

SEGDIR = os.path.join(BUILD, "segs")
OUT = os.path.join(PROMO, "tidewater_promo_1080p60.mp4")
AUDIO = os.path.join(BUILD, "soundtrack.wav")


def run(cmd, label):
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(f"[FAIL] {label}\n" + "\n".join(p.stderr.splitlines()[-25:]))
        raise SystemExit(1)
    print(f"[ok] {label} ({time.time() - t0:.1f}s)")
    return p


def overlay_times(seg):
    """Fade in/out window for the segment's overlay card."""
    dur = seg["dur"]
    name = seg["name"]
    if seg.get("overlay") == "intro_tag.png":
        return 1.0, 0.8, dur - 1.2, 0.6
    if seg.get("overlay") == "panel_overlay.png":
        return 0.5, 0.5, dur - 0.85, 0.45
    if seg.get("overlay") == "tech_overlay.png":
        return 0.45, 0.5, dur - 0.85, 0.45
    if seg.get("overlay") == "outro_overlay.png":
        return 0.7, 1.0, dur - 2.3, 1.2
    if seg.get("caption"):
        return 0.45, 0.45, dur - 0.9, 0.45
    return 0.4, 0.4, dur - 0.8, 0.4


def build_segment(seg):
    name = seg["name"]
    out = os.path.join(SEGDIR, name + ".mp4")
    src = seg["src"]
    if not os.path.isfile(src):
        print("missing source", src)
        raise SystemExit(1)
    dur = seg["dur"]
    n = int(round(dur * FPS))
    is_still = seg.get("still", False)
    move = seg.get("move")
    overlay_name = seg.get("overlay") or (f"cap_{seg['caption']}.png" if seg.get("caption") else None)
    overlay_path = os.path.join(OVERLAYS, overlay_name) if overlay_name else None
    if overlay_path and not os.path.isfile(overlay_path):
        print("missing overlay", overlay_path)
        raise SystemExit(1)

    inputs = []
    if is_still:
        inputs += ["-loop", "1", "-framerate", str(FPS), "-i", src]
    else:
        inputs += ["-i", src]
    if overlay_path:
        inputs += ["-loop", "1", "-framerate", str(FPS), "-i", overlay_path]

    chains = []
    # ---- base picture ----
    b = []
    if not is_still:
        b.append(f"[0:v]fps={FPS}")
    else:
        b.append(f"[0:v]fps={FPS}")
    b.append("format=rgb24")
    b.append(f"trim=end_frame={n}")
    b.append("setpts=PTS-STARTPTS")
    if move:
        z0, z1, px0, py0, px1, py1 = move
        b.append(f"scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase:flags=lanczos")
        b.append(f"crop={W * 2}:{H * 2}")
        p = f"(on/{max(1, n - 1)})"
        z = f"{z0}+({z1}-{z0})*{p}"
        cx = f"{px0}+({px1}-{px0})*{p}"
        cy = f"{py0}+({py1}-{py0})*{p}"
        b.append(f"zoompan=z='{z}':x='(iw-iw/zoom)*({cx})':y='(ih-ih/zoom)*({cy})':d=1:s={W}x{H}:fps={FPS}")
    else:
        b.append(f"scale={W}:{H}:flags=lanczos")
    if seg.get("grade"):
        b.append(seg["grade"])
    if seg.get("fade_in"):
        b.append(f"fade=t=in:st=0:d={seg['fade_in']}")
    if seg.get("fade_out"):
        b.append(f"fade=t=out:st={dur - seg['fade_out']:.3f}:d={seg['fade_out']}")
    b.append("setsar=1")
    chains.append(",".join(b) + "[base]")

    last = "base"
    if overlay_path:
        fi, fd_in, fo_st, fd_out = overlay_times(seg)
        chains.append(
            f"[1:v]fps={FPS},format=rgba,trim=end_frame={n},setpts=PTS-STARTPTS,"
            f"fade=t=in:st={fi}:d={fd_in}:alpha=1,fade=t=out:st={fo_st:.3f}:d={fd_out}:alpha=1[ov]")
        chains.append(f"[{last}][ov]overlay=0:0:format=auto:shortest=0[withov]")
        last = "withov"

    chains.append(f"[{last}]format=yuv420p[vout]")
    graph = ";".join(chains)

    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", graph, "-map", "[vout]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "12", "-pix_fmt", "yuv420p",
        "-r", str(FPS), "-video_track_timescale", "60000", "-frames:v", str(n), "-an", out]
    run(cmd, f"segment {name} ({n} frames)")
    return out


def build_final():
    tl, total = timeline()
    seg_files = [os.path.join(SEGDIR, s["name"] + ".mp4") for s, _ in tl]
    for f in seg_files:
        if not os.path.isfile(f):
            print("missing segment", f)
            raise SystemExit(1)
    inputs = []
    for f in seg_files:
        inputs += ["-i", f]
    inputs += ["-i", AUDIO]

    chains = []
    for i in range(len(tl)):
        chains.append(f"[{i}:v]fps={FPS},settb=AVTB,setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
    prev = "v0"
    for i in range(len(tl) - 1):
        seg = tl[i][0]
        t_next = tl[i + 1][1]
        trans = seg.get("trans", 0.5) or 0.5
        outl = f"x{i}"
        chains.append(f"[{prev}][v{i + 1}]xfade=transition=fade:duration={trans:.3f}:offset={t_next:.3f}[{outl}]")
        prev = outl
    chains.append(f"[{prev}]format=yuv420p[vfinal]")
    graph = ";".join(chains)

    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", graph,
        "-map", "[vfinal]", "-map", f"{len(seg_files)}:a",
        "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-profile:v", "high", "-level", "4.2", "-g", "120", "-bf", "2",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-t", f"{total:.3f}", "-movflags", "+faststart",
        "-metadata", "title=Tidewater - Real-time OSG C++ island & ocean sandbox",
        "-metadata", "comment=Recorded live from the C++17 / OpenSceneGraph / osgVerse build; 1920x1080 @ 60 fps",
        OUT]
    run(cmd, "final xfade + mux")
    return OUT


def main():
    args = sys.argv[1:]
    force = "--force-segs" in args
    final_only = "--final-only" in args
    only = None
    for a in args:
        if a.startswith("--only="):
            only = set(a.split("=", 1)[1].split(","))
    os.makedirs(SEGDIR, exist_ok=True)
    os.makedirs(PROMO, exist_ok=True)
    tl, total = timeline()
    print(f"timeline: {len(tl)} segments, {total:.1f}s @ {FPS} fps, {W}x{H}")
    for s, t in tl:
        print(f"  {t:6.2f}s  {s['name']:8s} {s['dur']:4.1f}s  trans={s.get('trans', 0)}")
    if not final_only:
        for s, _ in tl:
            if only and s["name"] not in only:
                continue
            out = os.path.join(SEGDIR, s["name"] + ".mp4")
            ov = os.path.join(OVERLAYS, s.get("overlay") or (f"cap_{s['caption']}.png" if s.get("caption") else "none"))
            newest_dep = max(os.path.getmtime(p) for p in [s["src"], ov] if os.path.isfile(p))
            if not force and os.path.isfile(out) and os.path.getmtime(out) >= newest_dep:
                print(f"[skip] segment {s['name']} up to date")
                continue
            build_segment(s)
    if only:
        print("partial build (--only) done, final skipped")
        return
    out = build_final()
    probe = subprocess.run([FFMPEG, "-hide_banner", "-i", out, "-f", "null", "-"], capture_output=True, text=True).stderr
    for line in probe.splitlines():
        if "Duration:" in line or "Stream #" in line:
            print(" ", line.strip())
    print("output: %s (%.1f MB)" % (out, os.path.getsize(out) / 1e6))


if __name__ == "__main__":
    main()

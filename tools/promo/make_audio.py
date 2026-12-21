# Builds the promo soundtrack (ambience + boat/underwater/evening accents, 61.8 s, 48 kHz stereo)
# from the game's own audio assets, timed against tools/promo/timeline.py.
#   python tools/promo/make_audio.py
# Output: tmp/promo/build/soundtrack.wav
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import AUDIO_SRC, BUILD, FFMPEG, timeline  # noqa: E402

OUT = os.path.join(BUILD, "soundtrack.wav")

# (start_s, dur_s, file, gain, fade_in, fade_out)
BEDS = [
    (0.0, None, "surf.wav", 0.30, 1.8, 3.0),   # None dur = whole video, looped
    (0.0, None, "wind.wav", 0.15, 2.2, 3.2),
]

# Events are anchored to segment starts (name, offset_s, dur_s, file, gain, fade_in, fade_out),
# so the mix follows the timeline automatically when a segment is retimed.
ACCENTS = [
    # intro: a slow wash under the start screen
    ("intro",   1.00, 4.8, "surf_wash.ogg", 0.26, 1.6, 1.6),
    # 01 first-person beach walk: gulls + a breaking wave
    ("beach",   0.10, 5.3, "gulls.wav", 0.30, 1.2, 1.8),
    ("beach",   0.10, 5.4, "surf_crash.ogg", 0.20, 1.0, 1.6),
    # 02 aerial: airy wind + distant gulls
    ("aerial",  0.10, 5.2, "wind.wav", 0.22, 1.2, 1.6),
    ("aerial",  0.80, 3.8, "gulls.wav", 0.18, 1.0, 1.4),
    # 03 boat & wake: engine, bow rush, hull lap
    ("boat",   -0.20, 7.4, "boat_engine.ogg", 0.50, 0.6, 1.5),
    ("boat",    0.10, 6.9, "boat_rush.ogg", 0.40, 1.0, 1.6),
    ("boat",    0.40, 6.2, "boat_lap.ogg", 0.22, 1.2, 1.8),
    ("boat",    0.00, 6.8, "wind.wav", 0.10, 1.0, 1.5),
    # 04 swim & dive: jump splash, submerge, underwater strokes, reef bed fades in
    ("dive",    0.80, 1.9, "splash.ogg", 0.55, 0.05, 0.9),
    ("dive",    1.50, 1.6, "submerge.ogg", 0.62, 0.08, 0.5),
    ("dive",    1.75, 2.2, "uw_swim.ogg", 0.42, 0.3, 0.9),
    ("dive",    2.20, 5.4, "under_reef.ogg", 0.38, 1.0, 1.2),
    # 05 reef: underwater bed + far whale song
    ("under",   0.20, 3.8, "under_reef.ogg", 0.55, 0.5, 0.9),
    ("under",   0.80, 3.2, "whale_song.ogg", 0.32, 0.9, 1.0),
    # 06 golden hour: wash, gulls, first crickets
    ("tlowsun", 0.10, 2.8, "gulls.wav", 0.22, 0.6, 0.8),
    ("tlowsun", 0.20, 2.7, "surf_wash.ogg", 0.26, 0.6, 0.8),
    ("tlowsun", 1.20, 1.9, "crickets.ogg", 0.16, 1.0, 0.6),
    # 07 sunset: swell, whale, dusk insects
    ("sunset",  0.10, 4.9, "whale_song.ogg", 0.30, 1.2, 1.4),
    ("sunset",  0.20, 4.6, "surf_crash.ogg", 0.20, 1.0, 1.2),
    ("sunset",  0.60, 4.2, "gulls.wav", 0.17, 0.8, 1.2),
    ("sunset",  1.60, 3.4, "crickets.ogg", 0.32, 1.2, 1.0),
    # 08 night village
    ("night",   0.00, 5.3, "crickets.ogg", 0.50, 0.5, 1.0),
    ("night",   0.10, 5.1, "palms.ogg", 0.28, 0.8, 1.0),
    ("night",   0.60, 4.4, "whale_song.ogg", 0.24, 1.0, 1.2),
    # 09 village by day
    ("village", 0.15, 2.9, "surf_wash.ogg", 0.30, 0.5, 0.8),
    ("village", 0.05, 2.8, "crickets.ogg", 0.30, 0.5, 0.9),
    ("village", 0.25, 2.5, "palms.ogg", 0.24, 0.5, 0.8),
    # 10 palm grove
    ("palms",   0.05, 2.7, "palms.ogg", 0.52, 0.4, 0.8),
    ("palms",   0.15, 2.5, "gulls.wav", 0.30, 0.5, 0.8),
    ("palms",   0.05, 2.6, "surf_crash.ogg", 0.18, 0.6, 0.8),
    # 11 controls table
    ("f1",      0.10, 3.4, "surf_wash.ogg", 0.28, 0.5, 0.9),
    ("f1",      0.20, 2.8, "gulls.wav", 0.22, 0.5, 0.9),
    ("f1",      0.50, 0.4, "bail_click.ogg", 0.45, 0.01, 0.15),
    ("f1",      1.20, 0.4, "bail_click.ogg", 0.35, 0.01, 0.15),
    # 12 live panel: soft wash + UI clicks
    ("panel",   0.10, 4.7, "surf_wash.ogg", 0.25, 0.5, 1.0),
    ("panel",   0.60, 0.4, "bail_click.ogg", 0.42, 0.01, 0.15),
    ("panel",   1.90, 0.4, "bail_click.ogg", 0.38, 0.01, 0.15),
    ("panel",   3.10, 0.4, "bail_click.ogg", 0.38, 0.01, 0.15),
    # 13 HUD / photo mode
    ("hud",     0.15, 3.2, "gulls.wav", 0.28, 0.5, 0.9),
    ("hud",     0.15, 3.0, "surf_wash.ogg", 0.28, 0.5, 0.9),
    ("hud",     0.30, 0.4, "bail_click.ogg", 0.40, 0.01, 0.15),
    # 14 OSG / C++ tech card: quiet wash, air, a few soft UI clicks
    ("tech",    0.10, 4.6, "surf_wash.ogg", 0.26, 0.5, 1.0),
    ("tech",    0.20, 4.3, "wind.wav", 0.12, 0.8, 1.0),
    ("tech",    0.40, 0.4, "bail_click.ogg", 0.40, 0.01, 0.15),
    ("tech",    1.60, 0.4, "bail_click.ogg", 0.34, 0.01, 0.15),
    ("tech",    2.80, 0.4, "bail_click.ogg", 0.38, 0.01, 0.15),
    # outro: swell, whale, evening air
    ("outro",   0.20, 6.1, "whale_song.ogg", 0.38, 1.2, 2.4),
    ("outro",   0.10, 6.2, "surf_crash.ogg", 0.24, 1.2, 2.4),
    ("outro",   0.50, 5.6, "gulls.wav", 0.20, 1.0, 1.8),
    ("outro",   0.70, 5.6, "palms.ogg", 0.14, 1.2, 2.0),
]

PRE = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"


def main():
    tl, total = timeline()
    starts = {seg["name"]: t for seg, t in tl}
    inputs, chains, labels = [], [], []
    n_inputs = 0

    def add_input(path, loop=False):
        nonlocal n_inputs
        args = (["-stream_loop", "-1"] if loop else []) + ["-i", os.path.join(AUDIO_SRC, path)]
        inputs.extend(args)
        idx = n_inputs
        n_inputs += 1
        return idx

    # beds: full-length loops, no delay, faded at the very end
    for (t0, dur, f, g, fi, fo) in BEDS:
        d = total + 0.2
        idx = add_input(f, loop=True)
        chains.append(f"[{idx}:a]{PRE},atrim=duration={d:.3f},asetpts=PTS-STARTPTS,volume={g},"
                      f"afade=t=in:st=0:d={fi},afade=t=out:st={total - fo:.3f}:d={fo}[a{idx}]")
        labels.append(f"[a{idx}]")

    missing = []
    for (seg_name, off, dur, f, g, fi, fo) in ACCENTS:
        t0 = starts[seg_name] + off
        if not os.path.isfile(os.path.join(AUDIO_SRC, f)):
            missing.append(f)
            continue
        idx = add_input(f)
        ms = int(round(t0 * 1000))
        chains.append(
            f"[{idx}:a]{PRE},atrim=duration={dur:.3f},asetpts=PTS-STARTPTS,volume={g},"
            f"afade=t=in:st=0:d={fi},afade=t=out:st={max(0.0, dur - fo):.3f}:d={fo},"
            f"adelay={ms}|{ms}[a{idx}]")
        labels.append(f"[a{idx}]")
    if missing:
        print("  [missing assets skipped]", ", ".join(sorted(set(missing))))

    n = len(labels)
    graph = ";".join(chains)
    graph += (f";{''.join(labels)}amix=inputs={n}:duration=longest:dropout_transition=0:normalize=0,"
              f"atrim=duration={total:.3f},highpass=f=28,"
              f"afade=t=in:st=0:d=0.35,afade=t=out:st={total - 2.8:.3f}:d=2.8,"
              f"loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.94[mix]")

    cmd = [FFMPEG, "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", graph, "-map", "[mix]", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", OUT]
    print(f"mixing {n} layers -> {OUT}")
    subprocess.run(cmd, check=True)
    probe = subprocess.run([FFMPEG, "-hide_banner", "-i", OUT, "-f", "null", "-"],
                           capture_output=True, text=True).stderr
    for line in probe.splitlines():
        if "Duration:" in line or "Audio:" in line:
            print(" ", line.strip())
    print("  size: %.2f MB" % (os.path.getsize(OUT) / 1e6))


if __name__ == "__main__":
    main()

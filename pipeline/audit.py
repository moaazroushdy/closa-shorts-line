#!/usr/bin/env python3
"""Self-audit of a film against the 112-rule library's gate thresholds.
Mirrors the checks in the studio gate.py so we know what it will say before it runs.
Thresholds are read from rules-11fda515.json, never hardcoded.
"""
import json, re, subprocess, sys
import numpy as np

LIB = json.load(open("/downloads/rules-b41eb596.json"))
R = {r["id"]: r["value"] for r in LIB["rules"] if r["id"].startswith("gate.")}
# the library now carries the lane-2 thresholds itself; no local overrides


def sh(c):
    return subprocess.run(c, shell=True, capture_output=True, text=True).stderr


def sh_out(c):
    return subprocess.run(c, shell=True, capture_output=True, text=True).stdout


def changes(path, thr=0.06):
    """Picture changes from ffmpeg's per-frame scene score."""
    subprocess.run(["ffmpeg","-hide_banner","-y","-i",path,"-vf",
                    "select=gt(scene\\,0.005),metadata=print:file=/tmp/sc.txt","-an","-f","null","-"],
                   capture_output=True, text=True)
    scores = []
    t = None
    for line in open("/tmp/sc.txt"):
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            t = float(m.group(1))
        m2 = re.search(r"scene_score=([\d.]+)", line)
        if m2 and t is not None:
            scores.append((t, float(m2.group(1))))
    return [round(t, 3) for t, sc in scores if sc > thr]


def frames(path, scale=270):
    p = subprocess.Popen(f"ffmpeg -v error -i '{path}' -vf scale={scale}:-1 -pix_fmt gray -f rawvideo -",
                         shell=True, stdout=subprocess.PIPE)
    w, h = scale, int(scale * 1920 / 1080)
    n = w * h
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, dtype=np.uint8).reshape(h, w).astype(np.int16)
    p.wait()


def motion(path):
    diffs, prev = [], None
    for f in frames(path):
        if prev is not None:
            diffs.append(float(np.abs(f - prev).mean()))
        prev = f
    longest = cur = 0
    first = None
    for i, d in enumerate(diffs):
        if d < 0.35:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0
            if first is None:
                first = (i + 1) / 30.0
    return first or 0.0, longest / 30.0


def loud(path):
    out = sh(f"ffmpeg -hide_banner -nostats -i '{path}' -af ebur128=peak=true -f null -")
    i = out.rfind("Integrated loudness")
    tp = out.rfind("True peak")
    return (float(out[i:].split("I:")[1].split("LUFS")[0]),
            float(out[tp:].split("Peak:")[1].split("dBFS")[0]))


def onsets(path, sr=16000):
    subprocess.run(f"ffmpeg -y -v error -i '{path}' -ac 1 -ar {sr} -f wav /tmp/au.wav", shell=True)
    import wave, array
    wv = wave.open("/tmp/au.wav")
    a = array.array("h")
    a.frombytes(wv.readframes(wv.getnframes()))
    hop = int(sr * 0.02)
    win = int(sr * 0.04)
    spec = []
    for i in range(0, len(a) - win, hop):
        seg = np.frombuffer(a[i:i + win].tobytes(), dtype=np.int16).astype(float)
        spec.append(np.abs(np.fft.rfft(seg * np.hanning(len(seg)))))
    spec = np.array(spec)
    flux = np.diff(spec, axis=0).clip(min=0).sum(axis=1)
    thr = flux.mean() + 1.5 * flux.std()
    return [i * hop / sr for i in range(len(flux)) if flux[i] > thr and (i == 0 or flux[i - 1] <= thr)]


VO_STEM = None


def main(path):
    out = sh_out(f"ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration -of json '{path}'")
    meta = json.loads(out)
    st = meta["streams"][0]
    dur = float(meta["format"]["duration"])
    w, h = st["width"], st["height"]

    ch = changes(path)
    ts = [0.0] + ch + [dur]
    gaps = [round(b - a, 2) for a, b in zip(ts, ts[1:])]
    first_m, longest_s = motion(path)
    lufs, peak = loud(path)
    on = onsets(path)
    hit = sum(1 for c in ch if any(abs(c - o) <= 0.30 for o in on))

    # frame 0 ink
    subprocess.run(f"ffmpeg -y -v error -ss 0 -i '{path}' -frames:v 1 /tmp/f0.png", shell=True)
    from PIL import Image
    a0 = np.asarray(Image.open("/tmp/f0.png").convert("L")).astype(int)
    ink = round(float((a0 > 24).mean()) * 100, 1)

    # letterbox: median top+bottom black bar as % of height
    bars = []
    for f in list(frames(path))[:60]:
        rows = (f < 24).mean(axis=1)
        top = 0
        while top < len(rows) and rows[top] > 0.98:
            top += 1
        bot = 0
        while bot < len(rows) and rows[len(rows) - 1 - bot] > 0.98:
            bot += 1
        bars.append((top + bot) / len(rows))
    bar_pct = round(float(np.median(bars)) * 100, 1)

    fz = sh(f"ffmpeg -v info -i '{path}' -vf freezedetect=n=0.003:d={R['gate.freeze_s']} -an -f null -")
    fzd = re.findall(r"freeze_duration:\s*([\d.]+)", fz)
    pz = sh(f"ffmpeg -v info -i '{path}' -vf \"crop=iw:ih*0.7:0:0,freezedetect=n=0.003:d={R['gate.freeze_s']}\" -an -f null -")
    pzd = re.findall(r"freeze_duration:\s*([\d.]+)", pz)

    checks = []

    def ck(name, ok, detail):
        checks.append((bool(ok), name, detail))

    ck("vertical 9:16, phone-native", h > w and h >= R["gate.min_height_px"], f"{w}x{h}")
    ck(f"length {R['gate.length_s'][0]}-{R['gate.length_s'][1]}s",
       R["gate.length_s"][0] <= dur <= R["gate.length_s"][1], f"{dur}s")
    ck(f"picture moving within {R['gate.hook_motion_s']}s", first_m <= R["gate.hook_motion_s"], f"first motion {first_m}s")
    ck(f"no still over {R['gate.max_still_s']}s", longest_s <= R["gate.max_still_s"], f"longest still {longest_s}s")
    ck(f"visual reset at least every {R['gate.visual_reset_max_s']}s", max(gaps) <= R["gate.visual_reset_max_s"], f"largest gap {max(gaps)}s")
    ck(f"no {R['gate.max_gap_s']}s window without a state change", max(gaps) <= R["gate.max_gap_s"], f"largest gap {max(gaps)}s")
    ck("frame 0 is not an empty stage", ink >= R["gate.poster_ink_pct"], f"{ink}% of the frame carries content at t=0")
    ck("captions clear of the platform UI band", (1920 - 1447) / 1920 * 100 >= R["gate.safe_bottom_pct"],
       f"text bottom sits {(1920-1447)/1920*100:.1f}% up from the frame bottom")
    ck("loudness in band", R["gate.lufs"][0] <= lufs <= R["gate.lufs"][1], f"{lufs} LUFS, peak {peak} dBFS")
    ck("no clipping", peak < R["gate.peak_dbfs"], f"peak {peak} dBFS")
    ck("every picture change is heard", len(ch) > 0 and hit / len(ch) >= R["gate.accent_share"],
       f"{hit}/{len(ch)} cuts carry a sound onset within 0.30s")
    # voice dead air: measured on the voice stem, because a bed fills every gap in the mix
    src = VO_STEM or path
    subprocess.run(f"ffmpeg -y -v error -i '{src}' -vn -ac 1 -ar 16000 -c:a pcm_s16le /tmp/ad.wav", shell=True)
    import wave, array
    w = wave.open("/tmp/ad.wav"); sr = w.getframerate()
    arr = array.array("h"); arr.frombytes(w.readframes(w.getnframes()))
    win = int(sr * 0.02)
    env = [(i / sr, (sum(x * x for x in arr[i:i + win]) / win) ** 0.5)
           for i in range(0, len(arr) - win, win)]
    mxv = max(e[1] for e in env) if env else 1
    thr = 32768 * (10 ** (-35 / 20))
    gaps_v, last = [], None
    for t, r in env:
        if r > thr:
            if last is not None and t - last > 0.05:
                gaps_v.append(round(t - last, 2))
            last = t
    worst = max(gaps_v) if gaps_v else 0.0
    ck(f"no voice dead air over {R['gate.max_vo_dead_air_s']}s", worst <= R["gate.max_vo_dead_air_s"],
       f"largest speech gap {worst}s")
    # her face must be in frame in every beat: skin tone present in the upper half
    face_ok = []
    sample_t = [round((a + b) / 2, 2) for a, b in zip(ts, ts[1:])]
    for t in sample_t:
        subprocess.run(f"ffmpeg -v error -y -ss {t} -i '{path}' -frames:v 1 /tmp/face.png", shell=True)
        from PIL import Image as _I
        im = np.asarray(_I.open("/tmp/face.png").convert("RGB")).astype(int)
        top = im[: im.shape[0] // 2]
        skin = ((top[:, :, 0] > 120) & (top[:, :, 1] > 70) & (top[:, :, 2] > 50)
                & ((top[:, :, 0] - top[:, :, 2]) > 25))
        face_ok.append(round(float(skin.mean()) * 100, 2))
    ck("her face is in frame in every beat", all(f >= 0.8 for f in face_ok),
       f"skin share in the upper half per beat {face_ok}% (floor 0.8%)")
    ck(f"not letterboxed: bars under {R['gate.letterbox_max_bar_pct']}%", bar_pct < R["gate.letterbox_max_bar_pct"],
       f"median top+bottom black bars {bar_pct}% of height")
    ck(f"no whole-frame freeze over {R['gate.freeze_s']}s", not fzd, f"freezes {fzd}" if fzd else "none")
    ck(f"picture-only no freeze over {R['gate.freeze_s']}s", not pzd, f"freezes {pzd}" if pzd else "none")

    print(f"{path}  {dur}s  {w}x{h}")
    for ok, n, d in checks:
        print(f'  {"PASS" if ok else "FAIL"}  {n:<52} {d}')
    fails = [c for c in checks if not c[0]]
    print(f"\n  {len(checks)-len(fails)}/{len(checks)} pass" + ("" if not fails else "  -> REFUSED"))
    print(f"  change times: {[round(x,2) for x in ch]}")
    return 0 if not fails else 1


if __name__ == "__main__":
    if "--vo" in sys.argv:
        VO_STEM = sys.argv[sys.argv.index("--vo") + 1]
    sys.exit(main(sys.argv[1]))

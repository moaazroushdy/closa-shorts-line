#!/usr/bin/env python3
"""Gate for a Closa film. Every check is measured from the delivered file."""
import json, subprocess, sys, math
import numpy as np
from PIL import Image

W, H = 1080, 1920
BAND = np.array([10, 14, 24])
SAFE = dict(x0=90, x1=990, y_bottom=1550, y_top=180)


def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


def probe(path):
    out = sh(f"ffprobe -v error -print_format json -show_format -show_streams '{path}'")
    return json.loads(out)


def frames_gray(path, scale=270):
    """Yield downscaled grayscale frames."""
    p = subprocess.Popen(
        f"ffmpeg -v error -i '{path}' -vf scale={scale}:-1 -pix_fmt gray -f rawvideo -",
        shell=True, stdout=subprocess.PIPE)
    w, h = scale, int(scale * H / W)
    n = w * h
    while True:
        buf = p.stdout.read(n)
        if len(buf) < n:
            break
        yield np.frombuffer(buf, dtype=np.uint8).reshape(h, w).astype(np.int16)
    p.wait()


def motion(path):
    diffs = []
    prev = None
    for f in frames_gray(path):
        if prev is not None:
            diffs.append(float(np.abs(f - prev).mean()))
        prev = f
    # longest run of frames whose change is under the still threshold
    thr = 0.35
    longest = cur = 0
    first = None
    for i, d in enumerate(diffs):
        if d < thr:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0
            if first is None:
                first = (i + 1) / 30.0
    return dict(frames=len(diffs) + 1, mean=round(float(np.mean(diffs)), 3),
                p10=round(float(np.percentile(diffs, 10)), 3),
                longest_still_s=round(longest / 30.0, 2), first_motion_s=round(first or 0, 2))


def loudness(path):
    out = sh(f"ffmpeg -hide_banner -nostats -i '{path}' -af ebur128=peak=true -f null - 2>&1")
    i = out.rfind("Integrated loudness")
    lra = out.rfind("Loudness range")
    tp = out.rfind("True peak")
    integ = float(out[i:].split("I:")[1].split("LUFS")[0])
    lra_v = float(out[lra:].split("LRA:")[1].split("LU")[0])
    peak = float(out[tp:].split("Peak:")[1].split("dBFS")[0])
    return dict(lufs=round(integ, 1), lra=round(lra_v, 1), true_peak=round(peak, 1))


def text_boxes(path, times):
    boxes = []
    for t in times:
        sh(f"ffmpeg -v error -y -ss {t} -i '{path}' -frames:v 1 /tmp/gate_f.png")
        a = np.asarray(Image.open("/tmp/gate_f.png").convert("RGB")).astype(int)
        reg = a[1240:1560]
        m = (np.abs(reg - BAND).sum(axis=2) > 60)
        rows = m.sum(axis=1)
        runs = []
        cur = None
        for i, c in enumerate(rows):
            if c > 3:
                cur = [i, i] if cur is None else [cur[0], i]
            else:
                if cur and cur[1] - cur[0] > 4:
                    runs.append(cur)
                cur = None
        if cur and cur[1] - cur[0] > 4:
            runs.append(cur)
        merged = []
        for r in runs:
            if merged and r[0] - merged[-1][1] <= 14:
                merged[-1][1] = r[1]
            else:
                merged.append(list(r))
        runs = merged
        if not runs:
            boxes.append(None)
            continue
        ar = runs[0]
        seg = m[ar[0]:ar[1] + 1]
        xs = np.where(seg.any(axis=0))[0]
        boxes.append(dict(x0=int(xs.min()), x1=int(xs.max()),
                          y0=ar[0] + 1240, y1=ar[1] + 1240,
                          h=int(ar[1] - ar[0] + 1),
                          lines=len(runs),
                          bottom=int(runs[-1][1] + 1240)))
    return boxes


def contrast(path, t):
    sh(f"ffmpeg -v error -y -ss {t} -i '{path}' -frames:v 1 /tmp/gate_c.png")
    a = np.asarray(Image.open("/tmp/gate_c.png").convert("RGB")).astype(int)
    reg = a[1240:1420]
    m = (np.abs(reg - BAND).sum(axis=2) > 60)
    if m.sum() == 0:
        return 0
    txt = reg[m]
    fg = np.median(txt, axis=0)
    bg = BAND.astype(float)

    def lum(c):
        c = c / 255.0
        c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
    l1, l2 = lum(fg), lum(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return round(float((hi + 0.05) / (lo + 0.05)), 2)


def legibility_360(path, t):
    sh(f"ffmpeg -v error -y -ss {t} -i '{path}' -frames:v 1 -vf scale=360:640 /tmp/gate_s.png")
    a = np.asarray(Image.open("/tmp/gate_s.png").convert("RGB")).astype(int)
    reg = a[413:473]  # band text area at 1/3 scale
    m = (np.abs(reg - BAND).sum(axis=2) > 60)
    ys, xs = np.where(m)
    if len(xs) == 0:
        return dict(rows=0)
    return dict(rows=int(ys.max() - ys.min()), x0=int(xs.min()), x1=int(xs.max()))


def main(path, beats_path):
    p = probe(path)
    v = [s for s in p["streams"] if s["codec_type"] == "video"][0]
    au = [s for s in p["streams"] if s["codec_type"] == "audio"]
    beats = json.load(open(beats_path))
    times = []
    acc = 0
    for b in beats:
        times.append(round(acc + b["dur"] / 2, 2))
        acc += b["dur"]

    res = {}
    res["container"] = dict(codec=v["codec_name"], w=int(v["width"]), h=int(v["height"]),
                            fps=v["r_frame_rate"], dur=round(float(p["format"]["duration"]), 2),
                            audio=bool(au), ar=au[0]["sample_rate"] if au else None,
                            ch=au[0]["channels"] if au else None)
    res["loudness"] = loudness(path)
    res["motion"] = motion(path)
    boxes = text_boxes(path, times)
    res["text_boxes"] = boxes
    res["contrast"] = [contrast(path, t) for t in times]
    res["legible_360"] = [legibility_360(path, t) for t in times]

    fails = []
    c = res["container"]
    if (c["w"], c["h"]) != (1080, 1920):
        fails.append(f"resolution {c['w']}x{c['h']}")
    if c["fps"] != "30/1":
        fails.append(f"fps {c['fps']}")
    if not c["audio"]:
        fails.append("no audio stream")
    L = res["loudness"]
    if not (-17.0 <= L["lufs"] <= -15.0):
        fails.append(f"loudness {L['lufs']} LUFS outside -17..-15")
    if L["true_peak"] > -1.0:
        fails.append(f"true peak {L['true_peak']}")
    M = res["motion"]
    if M["longest_still_s"] > 1.0:
        fails.append(f"longest still {M['longest_still_s']}s")
    if M["first_motion_s"] > 0.5:
        fails.append(f"first motion at {M['first_motion_s']}s")
    for i, b in enumerate(boxes):
        if b is None:
            fails.append(f"beat {i+1}: no text found")
            continue
        if b["x0"] < SAFE["x0"] or b["x1"] > SAFE["x1"]:
            fails.append(f"beat {i+1}: text x {b['x0']}..{b['x1']} outside safe {SAFE['x0']}..{SAFE['x1']}")
        if b["bottom"] > SAFE["y_bottom"]:
            fails.append(f"beat {i+1}: text bottom {b['bottom']} below {SAFE['y_bottom']}")
        if b["lines"] != 2:
            fails.append(f"beat {i+1}: expected 2 text lines, found {b['lines']}")
        if b["h"] < 50:
            fails.append(f"beat {i+1}: Arabic cap height {b['h']} px under 50")
    for i, cr in enumerate(res["contrast"]):
        if cr < 4.5:
            fails.append(f"beat {i+1}: contrast {cr}:1 under 4.5")
    for i, lg in enumerate(res["legible_360"]):
        if lg.get("rows", 0) < 16:
            fails.append(f"beat {i+1}: at 360 px the headline is {lg.get('rows')} px tall")
    res["fails"] = fails
    res["pass"] = not fails
    print(json.dumps(res, indent=1, ensure_ascii=False))
    return res


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

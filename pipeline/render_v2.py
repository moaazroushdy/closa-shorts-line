#!/usr/bin/env python3
"""Render a Closa film in the lamis_v2 lane.

Full-bleed still with a soft lower scrim, kinetic Arabic caption chunks (2-4 words,
one gold turn word), a virtual three-camera rotation from the single 2K still
(CAM_A medium, CAM_B punch-in, CAM_C hands insert), and a picture reset at least
every 2.5 s. No English subline by default.

spec: {"beats":[{"image","ar","dur","cam":["A","B"],"em":"كلمة"}...], "out":"...", "fps":30}
"""
import json, math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chunker import chunk_line

W, H, FPS = 1080, 1920, 30
INK = (244, 242, 236)
GOLD = (228, 161, 27)
SCRIM = (10, 14, 24)
AR_FONT = "/downloads/fonts/Cairo.ttf"
CAP_Y = 1330          # caption baseline centre
CAP_MAX_W = 900
RESET_S = 2.5         # picture must reset at least this often


def fit_font(text, target_h, max_w, weight=700):
    d = "rtl"
    f100 = ImageFont.truetype(AR_FONT, 100)
    try:
        f100.set_variation_by_axes([weight])
    except Exception:
        pass
    b = f100.getbbox(text, direction=d, language="ar")
    h100, w100 = b[3] - b[1], b[2] - b[0]
    size = int(min(100.0 * target_h / max(h100, 1), 100.0 * max_w / max(w100, 1)))
    for _ in range(20):
        f = ImageFont.truetype(AR_FONT, size)
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
        bb = f.getbbox(text, direction=d, language="ar")
        if bb[2] - bb[0] <= max_w and bb[3] - bb[1] <= target_h:
            return f
        size -= 2
    return f


def chunks(line, n=3):
    """Meaning-aware chunking, from chunker.py."""
    return chunk_line(line)


def scrim_layer():
    """Soft bottom gradient: alpha 0 at y=1120 to 0.88 at the bottom."""
    top, bot = 1000, H
    col = Image.new("L", (1, bot - top))
    for i in range(bot - top):
        p = i / max(1, (bot - top - 1))
        col.putpixel((0, i), int(255 * (0.92 * p ** 0.85)))
    return col.resize((W, bot - top))


SCRIM_L = scrim_layer()


def draw_chunk(img, text, em, pop=1.0):
    """Draw a caption chunk: measure the real ink, put a pill behind it, then the text."""
    d0 = ImageDraw.Draw(img)
    f = fit_font(text, 74, CAP_MAX_W)
    layer = Image.new("RGBA", (W, 320), (0, 0, 0, 0))
    dl = ImageDraw.Draw(layer)
    words = text.split()
    total = dl.textlength(text, font=f, direction="rtl", language="ar")
    x_right = W / 2 + total / 2
    for word in words:
        core = word.strip("،.؟!:؛")
        col = GOLD if (em and core == em.strip("،.؟!:؛")) else INK
        dl.text((x_right, 150), word, font=f, fill=col + (255,), anchor="ra",
                direction="rtl", language="ar")
        x_right -= dl.textlength(word + " ", font=f, direction="rtl", language="ar")
    bb = layer.getbbox()
    if bb is None:
        return
    pad_x, pad_y = 34, 20
    x0, y0 = bb[0] - pad_x, bb[1] - pad_y
    x1, y1 = bb[2] + pad_x, bb[3] + pad_y
    pill = Image.new("RGBA", (x1 - x0, y1 - y0), (10, 14, 24, 168))
    mask = Image.new("L", pill.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pill.size[0] - 1, pill.size[1] - 1], 26, fill=255)
    # place so the ink centre sits on CAP_Y
    dy = int(CAP_Y - (bb[1] + bb[3]) / 2)
    img.paste(pill, (x0, y0 + dy), mask)
    img.paste(layer, (0, dy), layer)



def _ease_out_back(p):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2


def draw_card(img, t_in, dur, left_txt, right_txt, pos="tr"):
    """A comparison badge: a crossed row and a checked row on a dark plate.
    Marks are drawn as strokes, not glyphs, because the Arabic font has no ✕/✓."""
    p = min(1.0, t_in / 0.22)
    e = _ease_out_back(p)
    alpha = int(255 * min(1.0, p * 1.6))
    layer = Image.new("RGBA", (460, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    rows = [(left_txt, 34, (150, 150, 158), "x"), (right_txt, 96, (228, 161, 27), "v")]
    for text, y, col, mark in rows:
        f = fit_font(text, 40, 330)
        d.text((430, y), text, font=f, fill=col + (alpha,), anchor="ra",
               direction="rtl", language="ar")
        if mark == "x":
            d.line([(34, y + 12), (58, y + 36)], fill=(190, 84, 66, alpha), width=6)
            d.line([(58, y + 12), (34, y + 36)], fill=(190, 84, 66, alpha), width=6)
        else:
            d.line([(32, y + 26), (44, y + 38), (62, y + 12)], fill=(228, 161, 27, alpha), width=6)
    bb = layer.getbbox()
    if bb is None:
        return
    pad = 26
    plate_box = (bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad)
    pw, ph = plate_box[2] - plate_box[0], plate_box[3] - plate_box[1]
    plate = Image.new("RGBA", (pw, ph), (14, 18, 28, int(0.88 * alpha)))
    ImageDraw.Draw(plate).rounded_rectangle([0, 0, pw - 1, ph - 1], 24,
                                            fill=(14, 18, 28, int(0.88 * alpha)),
                                            outline=(204, 178, 93, alpha), width=3)
    plate.paste(layer.crop(plate_box), (0, 0), layer.crop(plate_box))
    x = 44 if pos == "tl" else W - pw - 44
    y = 190 + int(2 * math.sin(t_in * 3.4))
    slide = int((1 - e) * 46)
    x += slide if pos == "tl" else -slide
    img.paste(plate, (x, y), plate)


def cam_crop(src, cam, t_in_beat, dur, t_global):
    sw, sh = src.size
    base = max(W / sw, H / sh)
    punch = 1.0 + 0.055 * math.exp(-t_in_beat / 0.07)          # cut punch
    drift = 0.030 * (t_in_beat / max(dur, 0.01))                # slow push
    sway_x = 3.0 * math.sin(2 * math.pi * 0.11 * t_global + 1.0)
    sway_y = 5.0 * math.sin(2 * math.pi * 0.18 * t_global)
    if cam == "A":
        zoom, cy = 1.02, 0.46
    elif cam == "B":
        zoom, cy = 1.20, 0.36
    else:  # C: tight medium-close that keeps her eyes in frame, never a headless torso
        zoom, cy = 1.42, 0.33
    scale = base * zoom * (1.0 + drift) * punch
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    r = src.resize((nw, nh), Image.BILINEAR)
    left = int(nw * 0.5 - W / 2 + sway_x)
    top = int(nh * cy - H / 2 + sway_y)
    left = max(0, min(left, nw - W))
    top = max(0, min(top, nh - H))
    return r.crop((left, top, left + W, top + H))


def timeline(beats):
    """Per frame: which beat, which chunk, which camera."""
    segs = []
    for bi, b in enumerate(beats):
        cs = chunks(b["ar"], b.get("chunk", 3))
        per = b["dur"] / len(cs)
        for ci, c in enumerate(cs):
            segs.append(dict(beat=bi, chunk=c, t0=0, dur=per, em=b.get("em", "")))
    # camera: split each beat into reset windows of at most 2.5 s
    for bi, b in enumerate(beats):
        cams = b.get("cam") or ["A", "B"]
        n = max(1, math.ceil(b["dur"] / RESET_S))
        for k in range(n):
            pass
    return segs


def main(spec_path):
    spec = json.load(open(spec_path))
    beats = spec["beats"]
    srcs = [Image.open(b["image"]).convert("RGB") for b in beats]
    total = sum(b["dur"] for b in beats)
    nframes = int(round(total * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
           "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", spec["out"]]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    bounds, acc = [], 0.0
    for b in beats:
        bounds.append((acc, acc + b["dur"]))
        acc += b["dur"]

    chunk_cache = {}
    for bi, b in enumerate(beats):
        cs = chunks(b["ar"], b.get("chunk", 3))
        per = b["dur"] / len(cs)
        chunk_cache[bi] = [(c, per) for c in cs]

    for i in range(nframes):
        t = i / FPS
        bi = next(k for k, (a, z) in enumerate(bounds) if a <= t < z) if t < total else len(beats) - 1
        b = beats[bi]
        tin = t - bounds[bi][0]
        # chunk within beat
        cs = chunk_cache[bi]
        k = min(len(cs) - 1, int(tin / cs[0][1]))
        ctext = cs[k][0]
        cstart = bounds[bi][0] + k * cs[0][1]
        # camera: alternate at most every 2.5 s inside the beat
        cams = b.get("cam") or ["A", "B"]
        nwin = max(1, math.ceil(b["dur"] / RESET_S))
        wi = min(nwin - 1, int(tin / (b["dur"] / nwin)))
        cam = cams[wi % len(cams)]

        frame = cam_crop(srcs[bi], cam, tin, b["dur"], t)
        # proof card: from the halfway point on, on alternating beats, held 1.6 s
        half = total / 2
        card = b.get("card")
        if t >= half and isinstance(card, dict) and card.get("left") and card.get("right"):
            ct = tin
            if ct < float(card.get("hold", 1.6)):
                draw_card(frame, ct, float(card.get("hold", 1.6)),
                          card["left"], card["right"], pos=card.get("pos", "tr"))
        frame.paste(Image.new("RGB", (W, H - 1000), SCRIM),
                    (0, 1000), SCRIM_L)
        # kinetic caption pop over 3 frames
        age = (t - cstart) * FPS
        pop = 1.07 - 0.07 * min(1.0, age / 3.0)
        draw_chunk(frame, ctext, b.get("em", ""), pop)
        p.stdin.write(frame.tobytes())
    p.stdin.close()
    p.wait()
    print(json.dumps({"out": spec["out"], "frames": nframes, "seconds": round(total, 2)}))


if __name__ == "__main__":
    main(sys.argv[1])

#!/usr/bin/env python3
"""Compose one Closa frame to the measured reference grammar.

Measured from the reference Short (dfovKwC4znM) at 720x1280, scaled x1.5 to 1080x1920:
  photo area        0 .. 1157 px  (60.2% of frame height)
  lower band        rgb(10,14,24), flat
  gold rule         y 1215..1220 (6 px), x 90..989, rgb(204,178,93)
  Arabic headline   cap height 78 px, near-white rgb(248,252,255), centred
  English subline   cap height 33 px, gold rgb(214,194,111), centred
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
PHOTO_H = 1157
BAND = (10, 14, 24)
GOLD = (204, 178, 93)
WHITE = (248, 252, 255)
SUB = (214, 194, 111)

AR_FONT = "/downloads/fonts/Cairo.ttf"
EN_FONT = "/downloads/fonts/Poppins-Medium.ttf"

AR_TARGET_H = 78
EN_TARGET_H = 34
RULE_Y = 1215
AR_CENTER_Y = 1322   # centre of the Arabic line box (measured 1284..1360)
EN_CENTER_Y = 1432   # centre of the English line box (measured 1416..1448)


def fit_font(path, text, target_h, weight=None, lang="ar", max_w=900):
    size = target_h
    for _ in range(40):
        f = ImageFont.truetype(path, size)
        if weight is not None:
            try:
                f.set_variation_by_axes([weight])
            except Exception:
                pass
        box = f.getbbox(text, direction="rtl" if lang == "ar" else "ltr", language=lang)
        h = box[3] - box[1]
        w = box[2] - box[0]
        if h >= target_h and w <= max_w:
            return f
        size = int(size * (target_h / max(h, 1)) ** 0.9)
        if size < 10:
            break
    f = ImageFont.truetype(path, target_h)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def draw_centered(draw, text, font, cy, fill, lang):
    box = draw.textbbox((0, 0), text, font=font, direction="rtl" if lang == "ar" else "ltr", language=lang)
    tw, th = box[2] - box[0], box[3] - box[1]
    x = (W - tw) / 2 - box[0]
    y = cy - th / 2 - box[1]
    draw.text((x, y), text, font=font, fill=fill,
              direction="rtl" if lang == "ar" else "ltr", language=lang)
    return (x + box[0], y + box[1], x + box[0] + tw, y + box[1] + th)


def compose(img_path, ar, en, out_path, zoom=1.0, top_px=None):
    im = Image.open(img_path).convert("RGB")
    # cover-crop the photo into the top area
    sw, sh = im.size
    scale = max(W / sw, PHOTO_H / sh) * zoom
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - W) // 2
    top = 0 if top_px is None else int(top_px)
    top = max(0, min(top, nh - PHOTO_H))
    im = im.crop((left, top, left + W, top + PHOTO_H))

    canvas = Image.new("RGB", (W, H), BAND)
    canvas.paste(im, (0, 0))
    d = ImageDraw.Draw(canvas)
    d.rectangle([90, RULE_Y, 989, RULE_Y + 5], fill=GOLD)

    ar_f = fit_font(AR_FONT, ar, AR_TARGET_H, weight=700)
    en_f = fit_font(EN_FONT, en, EN_TARGET_H, lang="en", max_w=860)
    draw_centered(d, ar, ar_f, AR_CENTER_Y, WHITE, "ar")
    draw_centered(d, en, en_f, EN_CENTER_Y, SUB, "en")
    canvas.save(out_path)
    return out_path


if __name__ == "__main__":
    img, ar, en, out = sys.argv[1:5]
    zoom = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    top = int(sys.argv[6]) if len(sys.argv) > 6 else None
    print(compose(img, ar, en, out, zoom, top))

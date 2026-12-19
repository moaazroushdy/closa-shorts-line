#!/usr/bin/env python3
"""Machine forensic layer for motion-graphics-style-clone.

Probes a reference video, extracts frames, detects scene cuts by frame
differencing, extracts a dominant HEX palette, measures loudness, and writes
a JSON + Markdown starter report that the human layer completes.

Usage:
  python3 analyze_reference.py VIDEO [--fps 5] [--out DIR] [--palette-colors 8]
                               [--cut-threshold 0.16] [--dense-fps 12]

Requires: ffmpeg/ffprobe on PATH, Pillow, numpy.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(video: Path) -> dict:
    out = run([
        "ffprobe", "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(video),
    ])
    if out.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {out.stderr.strip()}")
    data = json.loads(out.stdout)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), {})
    fps = 0.0
    rate = v.get("avg_frame_rate", "0/1")
    if "/" in rate and float(rate.split("/")[1]) > 0:
        fps = float(rate.split("/")[0]) / float(rate.split("/")[1])
    return {
        "file": str(video),
        "duration_s": round(float(data["format"].get("duration", 0)), 3),
        "size_bytes": int(data["format"].get("size", 0)),
        "video": {
            "codec": v.get("codec_name"), "width": v.get("width"),
            "height": v.get("height"), "fps": round(fps, 3),
            "frames": v.get("nb_frames"),
        },
        "audio": {
            "codec": a.get("codec_name"),
            "sample_rate": a.get("sample_rate"),
            "channels": a.get("channels"),
        } if a else None,
    }


def extract_frames(video: Path, out_dir: Path, fps: float) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    res = run([
        "ffmpeg", "-v", "error", "-y", "-i", str(video),
        "-vf", f"fps={fps}", "-q:v", "3", str(out_dir / "frame_%05d.jpg"),
    ])
    if res.returncode != 0:
        raise RuntimeError(f"frame extraction failed: {res.stderr.strip()}")
    return sorted(out_dir.glob("frame_*.jpg"))


def frame_signature(path: Path) -> np.ndarray:
    """Small grayscale signature for cut detection (64x114)."""
    with Image.open(path) as img:
        small = img.convert("L").resize((64, 114))
    return np.asarray(small, dtype=np.float32) / 255.0


def detect_cuts(frames: list[Path], fps: float, threshold: float) -> list[dict]:
    cuts, prev = [], None
    for i, frame in enumerate(frames):
        sig = frame_signature(frame)
        if prev is not None:
            diff = float(np.mean(np.abs(sig - prev)))
            if diff >= threshold:
                cuts.append({"time_s": round(i / fps, 3),
                             "frame_index": i, "mean_abs_diff": round(diff, 4)})
        prev = sig
    return cuts


def dominant_palette(frames: list[Path], colors: int) -> list[dict]:
    """Median-cut palette over a sample of frames, weighted by pixel share."""
    sample = frames[:: max(1, len(frames) // 24)][:24] or frames
    strips = []
    for frame in sample:
        with Image.open(frame) as img:
            strips.append(img.convert("RGB").resize((90, 160)))
    sheet = Image.new("RGB", (90, 160 * len(strips)))
    for i, strip in enumerate(strips):
        sheet.paste(strip, (0, i * 160))
    quantized = sheet.quantize(colors=colors, method=Image.MEDIANCUT)
    palette = quantized.getpalette()[: colors * 3]
    counts = np.bincount(np.asarray(quantized).ravel(), minlength=colors)
    total = counts.sum()
    out = []
    for i in np.argsort(-counts):
        r, g, b = palette[i * 3: i * 3 + 3]
        out.append({"hex": f"#{r:02X}{g:02X}{b:02X}",
                    "share_pct": round(100.0 * counts[i] / total, 2)})
    return out


def loudness(video: Path) -> dict | None:
    res = run([
        "ffmpeg", "-i", str(video), "-vn",
        "-af", "loudnorm=print_format=json", "-f", "null", "-",
    ])
    match = re.search(r"\{\s*\"input_i\".*?\}", res.stderr, re.S)
    if not match:
        return None
    raw = json.loads(match.group(0))
    return {
        "integrated_lufs": float(raw["input_i"]),
        "true_peak_dbtp": float(raw["input_tp"]),
        "lra": float(raw["input_lra"]),
    }


def scenes_from_cuts(cuts: list[dict], duration: float) -> list[dict]:
    bounds = [0.0] + [c["time_s"] for c in cuts] + [duration]
    return [
        {"scene": i + 1, "start_s": round(bounds[i], 3),
         "end_s": round(bounds[i + 1], 3),
         "length_s": round(bounds[i + 1] - bounds[i], 3)}
        for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] > 0.05
    ]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=5.0,
                    help="frame sampling rate (house rule: 4-6)")
    ap.add_argument("--dense-fps", type=float, default=12.0,
                    help="rate for transition neighbourhoods (reported, "
                         "extract manually per forensic template)")
    ap.add_argument("--cut-threshold", type=float, default=0.16,
                    help="mean abs grayscale diff that counts as a cut")
    ap.add_argument("--palette-colors", type=int, default=8)
    ap.add_argument("--out", default=None, help="output directory")
    args = ap.parse_args()

    video = Path(args.video).expanduser()
    if not video.exists():
        print(f"error: {video} not found", file=sys.stderr)
        return 2
    out_dir = Path(args.out).expanduser() if args.out else \
        Path.cwd() / f"{video.stem}-forensic"

    specs = probe(video)
    frames = extract_frames(video, out_dir / "frames", args.fps)
    cuts = detect_cuts(frames, args.fps, args.cut_threshold)
    scenes = scenes_from_cuts(cuts, specs["duration_s"])
    report = {
        "specs": specs,
        "sampling": {"fps": args.fps, "frames_extracted": len(frames),
                     "dense_fps_for_transitions": args.dense_fps,
                     "frames_dir": str(out_dir / "frames")},
        "cuts": cuts,
        "scenes": scenes,
        "scene_count": len(scenes),
        "avg_scene_length_s": round(
            specs["duration_s"] / len(scenes), 3) if scenes else None,
        "visual_changes_per_10s": round(
            10.0 * len(cuts) / specs["duration_s"], 2)
        if specs["duration_s"] else None,
        "palette": dominant_palette(frames, args.palette_colors),
        "loudness": loudness(video) if specs["audio"] else None,
        "next_human_layer": "Fill references/forensic-report-template.md "
                            "from these frames; fit easing per motion-spec.md.",
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        f"# Forensic starter — {video.name}", "",
        f"- Duration {specs['duration_s']}s | "
        f"{specs['video']['width']}x{specs['video']['height']} | "
        f"{specs['video']['fps']} fps | codec {specs['video']['codec']}",
        f"- Scenes detected {len(scenes)} | avg "
        f"{report['avg_scene_length_s']}s | cuts/10s "
        f"{report['visual_changes_per_10s']}",
        f"- Frames sampled {len(frames)} @ {args.fps} fps -> frames/",
        f"- Loudness {report['loudness']}", "",
        "## Dominant palette (measure roles manually per style-guide.md)",
        *[f"- `{p['hex']}` — {p['share_pct']}%" for p in report["palette"]],
        "", "## Scenes (verify against frames; threshold "
        f"{args.cut_threshold})",
        "| # | Start | End | Length |", "|---|---|---|---|",
        *[f"| {s['scene']} | {s['start_s']} | {s['end_s']} | {s['length_s']} |"
          for s in scenes],
        "", "Note: continuous/dissolve films may show 1 detected scene; the "
        "human layer then splits scenes by story beats on the frames.",
        "Human layer: fill forensic-report-template.md sections 2-9.",
    ]
    (out_dir / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in
                      ("specs", "scene_count", "avg_scene_length_s",
                       "palette", "loudness")}, ensure_ascii=False, indent=2))
    print(f"\nWrote {out_dir}/report.json, report.md, frames/ "
          f"({len(frames)} frames)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

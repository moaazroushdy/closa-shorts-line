#!/usr/bin/env python3
"""lamis_v2 lane: spec -> tightened voice -> beat grid -> render -> 3-layer mix -> gate.

spec: {"slug","vo","out","images":[...],"lines":[{"ar","en","em"}...],"cams":[[..]..],"turn":idx}
"""
import json, os, subprocess, sys
LINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LINE)
import audio_v2


def decode(path, sr=24000):
    import wave, array
    # tighten the delivery first: no gap longer than 0.22 s survives the filter
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-af",
                    "adelay=60, silenceremove=start_periods=1:start_silence=0.05:"
                    "start_threshold=-45dB:stop_periods=-1:stop_duration=0.24:"
                    "stop_threshold=-30dB:stop_silence=0.16:detection=rms",
                    "-ac", "1", "-ar", str(sr), "-c:a", "pcm_s16le", "/tmp/v2_raw.wav"], check=True)
    w = wave.open("/tmp/v2_raw.wav")
    a = array.array("h"); a.frombytes(w.readframes(w.getnframes()))
    return a, sr


def decode_plain(path, sr=24000):
    import wave, array
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ac", "1",
                    "-ar", str(sr), "-c:a", "pcm_s16le", "/tmp/v2_plain.wav"], check=True)
    w = wave.open("/tmp/v2_plain.wav")
    a = array.array("h"); a.frombytes(w.readframes(w.getnframes()))
    return a, sr


def phrases_raw(a, sr, n):
    """Phrase detection on the RAW voice, before any trimming."""
    win = int(sr * 0.02)
    env = [(i / sr, (sum(x * x for x in a[i:i + win]) / win) ** 0.5)
           for i in range(0, len(a) - win, win)]
    mx = max(e[1] for e in env); thr = mx * 0.035
    runs, cur = [], None
    for t, r in env:
        if r > thr:
            cur = [t, t] if cur is None else [cur[0], t]
        else:
            if cur and cur[1] - cur[0] > 0.10:
                runs.append(tuple(cur))
            cur = None
    if cur:
        runs.append(tuple(cur))
    runs = [r for r in runs if r[1] - r[0] > 0.08]
    if len(runs) < n:
        raise SystemExit(f"found {len(runs)} voiced runs, expected at least {n}")
    gaps = [(runs[i + 1][0] - runs[i][1], i) for i in range(len(runs) - 1)]
    cut = set(i for _, i in sorted(gaps, reverse=True)[:n - 1])
    merged, cur = [], [runs[0][0], runs[0][1]]
    for i in range(len(runs) - 1):
        if i in cut:
            merged.append((cur[0], cur[1]))
            cur = [runs[i + 1][0], runs[i + 1][1]]
        else:
            cur[1] = runs[i + 1][1]
    merged.append((cur[0], cur[1]))
    if len(merged) != n:
        raise SystemExit(f"found {len(merged)} phrases, expected {n}")
    return merged


def collapse_inside(seg, sr, keep=0.16, floor_db=-45):
    """Shorten any silence inside one phrase to `keep`, so no clause pause survives."""
    import array
    win = int(sr * 0.02)
    thr = 32768 * (10 ** (floor_db / 20))
    n = len(seg) // win
    out = array.array("h"); i = 0
    while i < n:
        block = seg[i * win:(i + 1) * win]
        if (sum(x * x for x in block) / win) ** 0.5 < thr:
            j = i
            while j < n and (sum(x * x for x in seg[j * win:(j + 1) * win]) / win) ** 0.5 < thr:
                j += 1
            run = (j - i) * win
            out += seg[i * win:i * win + (int(keep * sr) if run > int(0.22 * sr) else run)]
            i = j
        else:
            out += block
            i += 1
    out += seg[n * win:]
    return out


def trim_edges(seg, sr, keep=0.03, floor_db=-45):
    """Trim leading and trailing silence inside one phrase so joins stay tight."""
    import array
    win = int(sr * 0.02)
    thr = 32768 * (10 ** (floor_db / 20))
    n = len(seg) // win
    loud = [i for i in range(n) if (sum(x * x for x in seg[i * win:(i + 1) * win]) / win) ** 0.5 > thr]
    if not loud:
        return seg
    a0 = max(0, loud[0] * win - int(keep * sr))
    a1 = min(len(seg), (loud[-1] + 1) * win + int(keep * sr))
    return seg[a0:a1]


def build_vo(a, sr, ph, gap=0.16, lead=0.30, tail=4.20, turn_pause=0.0):
    """Join the phrases with a 0.14 s gap so no dead air survives, and return beat starts."""
    import wave, array
    sil = lambda s: array.array("h", [0] * int(s * sr))
    out = sil(lead); starts = []
    for i, (s0, e0) in enumerate(ph):
        if i == len(ph) - 1 and turn_pause:
            out += sil(turn_pause)          # one deliberate pause before the turn
        starts.append(len(out) / sr)
        seg = a[int(max(0, s0 - 0.05) * sr):int(min(len(a) / sr, e0 + 0.06) * sr)]
        out += trim_edges(collapse_inside(seg, sr), sr)
        if i < len(ph) - 1:
            out += sil(gap)
    out += sil(tail)
    w = wave.open("/tmp/v2_vo.wav", "wb")
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(out.tobytes()); w.close()
    return starts, len(out) / sr


def splice_gaps(path, out, keep=0.15, floor_db=-45):
    """Cut every silence longer than 0.22 s down to `keep`, then return the new length."""
    import wave, array
    w = wave.open(path); sr = w.getframerate()
    a = array.array("h"); a.frombytes(w.readframes(w.getnframes()))
    win = int(sr * 0.02)
    thr = 32768 * (10 ** (floor_db / 20))
    silent = [(sum(x * x for x in a[i:i + win]) / win) ** 0.5 < thr
              for i in range(0, len(a) - win, win)]
    out_a = array.array("h"); i = 0; n = len(silent)
    while i < n:
        if silent[i]:
            j = i
            while j < n and silent[j]:
                j += 1
            run = (j - i) * win
            edge = (i == 0) or (j == n)          # never cut the lead-in or the tail hold
            keep_n = run if edge else (int(keep * sr) if run > int(0.22 * sr) else run)
            out_a += a[i * win:i * win + keep_n]
            i = j
        else:
            out_a += a[i * win:(i + 1) * win]
            i += 1
    out_a += a[n * win:]
    o = wave.open(out, "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
    o.writeframes(out_a.tobytes()); o.close()
    return len(out_a) / sr


def run(spec_path):
    spec = json.load(open(spec_path))
    n = len(spec["lines"])
    a, sr = decode(spec["vo"])
    ph = phrases_raw(a, sr, n)
    starts, dur = build_vo(a, sr, ph)
    starts = [0.0] + [round(x, 3) for x in starts[1:]]
    ends = starts[1:] + [round(dur, 3)]
    durs = [round(b - x, 3) for x, b in zip(starts, ends)]
    places = spec.get("places") or []
    if places:
        for i in range(len(places) - 1):
            if places[i] == places[i + 1]:
                raise SystemExit(f"beats {i+1} and {i+2} share the place '{places[i]}': refused")
        if len(set(places[-2:])) < 2 and len(places) > 2:
            raise SystemExit("the last third does not change place: refused")
    beats = [{"image": spec["images"][i], "ar": spec["lines"][i]["ar"],
              "em": spec["lines"][i].get("em", ""), "dur": durs[i],
              "cam": spec["cams"][i],
              "card": (spec.get("cards") or [None] * n)[i]} for i in range(n)]
    bpath = f"/tmp/{spec['slug']}-v2beats.json"
    json.dump({"beats": beats, "out": f"/tmp/{spec['slug']}-v2silent.mp4"}, open(bpath, "w"),
              ensure_ascii=False, indent=1)
    subprocess.run([sys.executable, os.path.join(LINE, "render_v2.py"), bpath], check=True)
    # chunk times for the punctuation layer
    chunk_t = []
    for b in beats:
        cs = max(1, len(b["ar"].split()) // 3 + 1)
        for k in range(cs):
            chunk_t.append(round(sum(x["dur"] for x in beats[:beats.index(b)]) + k * b["dur"] / cs, 3))
    ct = f"/tmp/{spec['slug']}-chunks.json"
    json.dump(sorted(chunk_t), open(ct, "w"))
    turn_t = sum(durs[:spec.get("turn", n - 1)])
    audio_v2.main("/tmp/v2_vo.wav", f"/tmp/{spec['slug']}-v2mix.wav", ct, turn_t, trim=False)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"/tmp/{spec['slug']}-v2silent.mp4",
                    "-i", f"/tmp/{spec['slug']}-v2mix.wav", "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
                    spec["out"]], check=True)
    rep = subprocess.run([sys.executable, os.path.join(LINE, "audit.py"), spec["out"], "--vo", "/tmp/v2_vo.wav"],
                         capture_output=True, text=True).stdout
    print(rep[-1400:])
    print(json.dumps({"out": spec["out"], "durs": durs, "total": round(sum(durs), 2)}))


if __name__ == "__main__":
    run(sys.argv[1])

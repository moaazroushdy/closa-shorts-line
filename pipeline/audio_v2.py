#!/usr/bin/env python3
"""Three-layer audio for the lamis_v2 lane, then two-pass loudnorm to -14 LUFS.

layer 1  voice-over, dead air trimmed to 0.14-0.20 s, one deliberate pre-turn pause kept
layer 2  subtle rhythmic bed at about -19 dB under speech (procedural, licence clean)
layer 3  punctuation at about -6 dB: hook whoosh at t=0, soft pop on each caption chunk,
         riser into the last beat

usage: audio_v2.py vo.wav out.wav chunk_times.json [turn_t]
chunk_times.json = [0.0, 0.9, 1.8, ...] seconds where a caption chunk changes
"""
import json, subprocess, sys, wave
import numpy as np

SR = 48000


def load(path):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path, "-ac", "1",
                    "-ar", str(SR), "-c:a", "pcm_s16le", "/tmp/a_in.wav"], check=True)
    w = wave.open("/tmp/a_in.wav")
    n = w.getnframes()
    a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    return a, w


def save(a, path):
    a = np.clip(a, -1.0, 1.0)
    w = wave.open(path, "wb")
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((a * 32767).astype(np.int16).tobytes())
    w.close()


def env(a, win=0.02):
    w = int(SR * win)
    n = len(a) // w
    return np.array([np.sqrt((a[i * w:(i + 1) * w] ** 2).mean()) for i in range(n)]), win


def whoosh(dur=0.35):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, False)
    noise = np.random.default_rng(7).normal(0, 1, n)
    # moving band: crude sweep by modulating with a chirp
    chirp = np.sin(2 * np.pi * (200 + 1800 * t / dur) * t)
    s = noise * 0.35 + chirp * 0.5
    envl = np.exp(-t / (dur * 0.45)) * np.minimum(1, t / 0.01)
    return s * envl


def pop(dur=0.09):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, False)
    s = np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.02)
    return s


def riser(dur=0.6):
    n = int(SR * dur)
    t = np.linspace(0, dur, n, False)
    noise = np.random.default_rng(11).normal(0, 1, n)
    sweep = np.sin(2 * np.pi * (120 + 900 * (t / dur) ** 2) * t)
    envl = (t / dur) ** 2
    return (noise * 0.25 + sweep * 0.4) * envl


def bed(n, bpm=96):
    """Low pulse bed: soft kick-ish thump on the beat plus a low pad."""
    t = np.arange(n) / SR
    beat = 60.0 / bpm
    out = np.zeros(n)
    phase = (t % beat)
    thump = np.exp(-phase / 0.09) * np.sin(2 * np.pi * 62 * phase)
    out += thump * 0.5
    out += 0.12 * np.sin(2 * np.pi * 110 * t)
    return out


def add(dst, src, at, gain):
    i = int(at * SR)
    j = min(len(dst), i + len(src))
    if i < len(dst):
        dst[i:j] += src[:j - i] * gain


def main(vo, out, chunks_path, turn_t=None, trim=True):
    # 1. trim dead air (skipped when the voice was already built to the beat grid)
    if trim:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", vo, "-af",
                    "adelay=100, silenceremove=start_periods=1:start_silence=0.05:"
                    "start_threshold=-45dB:stop_periods=-1:stop_duration=0.18:"
                    "stop_threshold=-32dB:stop_silence=0.10:detection=rms",
                        "-ac", "1", "-ar", str(SR), "/tmp/vo_tight.wav"], check=True)
        src = "/tmp/vo_tight.wav"
    else:
        src = vo
    v, w = load(src)
    chunks = json.load(open(chunks_path))
    n = len(v) + int(0.35 * SR)
    mix = np.zeros(n)
    mix[:len(v)] = v

    # 2. bed, low under speech
    b = bed(n)
    b = b / (np.abs(b).max() + 1e-9)
    mix += b * 0.085

    # 3. punctuation
    add(mix, whoosh(), 0.0, 0.30)
    for t in chunks[1:]:
        add(mix, pop(), t, 0.16)
    if turn_t is not None:
        add(mix, riser(), max(0.0, turn_t - 0.6), 0.22)

    save(mix, "/tmp/mix.wav")

    # two-pass loudnorm to -14 LUFS, TP -1.0
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", "/tmp/mix.wav", "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    j = p.stderr[p.stderr.rfind("{"):p.stderr.rfind("}") + 1]
    m = json.loads(j)
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=7:measured_I={m['input_i']}:"
          f"measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
          f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "/tmp/mix.wav", "-af", af,
                    "-ar", "48000", "-c:a", "pcm_s16le", out], check=True)
    print(json.dumps({"out": out, "seconds": round(n / SR, 2), "pass1": m}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else None)

# Audio Guide — measure the reference, then mix the clone

## Measurement protocol

1. Loudness: `ffmpeg -i ref.mp4 -af loudnorm=print_format=json -f null -`
   -> integrated LUFS, true peak, LRA. Record all three.
2. Music: estimate BPM by beat-tracking the intro/outro or counting beats
   over 10s x6; record genre/mood/instrumentation in words, never the track
   itself (copyrighted music is never cloned — original/CC0 equivalent).
3. SFX map: list every audible effect with timestamp + visual trigger
   (entrance / transition / count land / punch word). Classify: whoosh,
   pop, click, tick, riser, impact/thud, chime, paper, glitch, silence gap.
4. Voice-vs-music: sample RMS of a voice-only moment vs music-only moment;
   record the gap in dB and whether ducking is audible (music dips on speech
   onset, recovers in pauses) + approximate attack/release.
5. Silence: mark deliberate gaps >=300ms and what they precede (usually the
   verdict/reveal). Silence is a designed element, not missing audio.

## House mix targets (clone defaults)

| Element | Target |
|---|---|
| Integrated loudness | -14 LUFS (Shorts/Reels/TikTok normalised) |
| True peak | <= -1.5 dBTP |
| Voice | loudest element; -16 to -18 LUFS momentary, centred, dry-ish |
| Music under voice | -26 to -32 LUFS (12-16 dB under voice), ducked |
| Music alone (hook/outro) | up to -18 LUFS |
| SFX pops/clicks | -20 to -26 LUFS peaks, short (<250ms) |
| Impacts/risers | peak -12 to -16 dBFS, never masking a word onset |

Ducking: sidechain or manual automation, attack 40-80ms, release 250-450ms,
depth 8-14 dB. No pumping on every word; duck per sentence, not per syllable.

## SFX trigger rules (transition-sounds house law)

- Every scene transition: whoosh (direction matches visual) or declared
  silence with reason. Frame-exact: SFX transient on the transition frame.
- Entrances: pop/click only for hero elements (max ~1 per 400ms); caption
  word swaps are silent unless the reference proves otherwise.
- Count-up: ticks accelerate then stop dead on land + thud/shimmer.
- Punch word: impact or sub-drop under the word, never over its consonants.
- Reveal/verdict: 300-800ms silence or riser cut before it (pattern interrupt).
- CTA: one sting/chime; loop point clean (no tail cut mid-reverb).

## Sync rules

- Visual entrance lands on trigger-word onset +/-80ms (word-level transcript).
- Beat grid: if music BPM is strong, entrances quantise to beat or half-beat
  when within 120ms of the word; voice wins conflicts.
- Rhythm density target from forensic report: visual changes per 10s and
  SFX per 10s are recorded and matched, not maximised.

## Fill-in record (per reference)

| Item | Measured |
|---|---|
| Integrated / peak / LRA | __ LUFS / __ dBTP / __ |
| Music genre/mood/BPM | __ |
| Voice-music gap + ducking | __ dB, attack __ms release __ms |
| SFX inventory (type, count, triggers) | __ |
| Silence gaps | __ |
| Uncertain (hypothesis + verify) | __ |

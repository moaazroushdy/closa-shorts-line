# Closa film grammar

## Grammar v2 — lamis_v2, the default for new films

| element | value |
|---|---|
| frame | 1080x1920, 30 fps, full-bleed still |
| length | 16-32 s (sweet spot 18-26 s) |
| scrim | soft gradient from y=1000 to the bottom, 0 to 0.92 alpha, rgb(10,14,24) |
| captions | Cairo Bold 64-74 px, 2-4 word chunks, off-white #F4F2EC, one gold turn word #E4A11B, dark pill behind |
| caption zone | y 1240-1460, clear of the bottom 24% (platform UI) |
| cameras | CAM_A 1.02 / CAM_B 1.20 / CAM_C 1.55, a reset at least every 2.5 s |
| audio | three layers: voice trimmed to 0.14 s gaps, bed about -19 dB, punctuation about -6 dB |
| loudness | -14.0 LUFS ±1.0, true peak at or under -1.0 dBTP |

Measured on the first lane-2 film: 17.37 s, -14.8 LUFS, peak -1.4 dBFS, 12 picture
changes, caption contrast 17.3:1, 13/13 on the gate audit.

## Grammar v1 — legacy split band (archival only)

Source: channel's best-performing Short, `dfovKwC4znM` (162 views, published 2026-12-08),
read from the player in a signed-in browser session; frames and audio captured from the
page, not from a re-upload.

## Numbers at 720x1280 (multiply by 1.5 for 1080x1920)

| element | measured |
|---|---|
| length | 15.18 s |
| beats | 6, cuts at 0 / 3 / 5 / 8 / 11 / 13 s |
| photo area | top 60.2% (ends y=771) |
| band | rgb(10,14,24), flat |
| gold rule | y=813, 4 px, x 60..659, rgb(204,178,93) |
| Arabic headline | 52 px cap, rgb(248,252,255), centred, y 856..907 |
| English subline | 22 px, rgb(214,194,111), y 944..965 |
| audio | voice only, no music bed |
| voice | female, median pitch 219 Hz, six phrases with 0.4-0.6 s gaps |

## What we hold in our own films

Same set, same framing, one still per beat, hard cuts, same band geometry (within 2 px).
Two deliberate differences: our beats run 2.8-3.4 s because the approved lines are
longer, and our motion is a built-in push and sway rather than generated video, because
there is no video model on the toolchain. The mouth does not lip-sync; that is the one
thing a video model would buy.

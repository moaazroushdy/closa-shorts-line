# Assets — required list + generation prompts (original equivalents only)

Rule: clone the construction rules (palette, line weight, proportions,
shading), never the copyrighted character/logo/music. Every asset below is
generated/collected fresh per style package; prompts are templates with
slots filled from the forensic style-guide.

## Asset inventory per style package

| Asset | Format | Notes |
|---|---|---|
| Character sheet (if character-led) | PNG transparent, 2048px tall | 4 angles + 6 expressions, locked outfit |
| Pose/expression cutouts | PNG transparent | one per emotion beat in script |
| Icon set | SVG | single family: stroke/fill + corner style from style-guide |
| Background plates | PNG 1080x1920 | per scene type; grain/vignette baked or CSS overlay |
| Texture/grain overlay | PNG tileable | opacity per style-guide |
| Map/diagram bases | SVG/PNG | simplified, palette-matched |
| Product reference (ads) | real photo PNG | mandatory real pack, natural size; never AI-invented |
| Music bed | WAV/MP3 CC0 or generated | BPM/mood from audio-guide; no copyrighted track |
| SFX pack | WAV | whoosh/pop/click/riser/impact/chime, frame-exact placement |
| Fonts | woff2 | free Google Fonts match; Arabic + Latin subsets |

## Generation prompt templates

Character sheet:
> Character reference sheet, [art style: flat vector / 2D cutout / soft 3D],
> [age/gender/build], [locked outfit with HEX colours], [line weight]px
> outlines in [outline HEX], [shading: flat 2-tone], palette strictly
> [bg/primary/accent HEX], four angles (front, 3/4, side, back) and six
> expressions (neutral, surprised, thinking, determined, joyful, grateful),
> plain [bg HEX] background, no text, no logo, no watermark.

Scene background plate:
> Vertical 9:16 background plate, [location], [art style], palette strictly
> [HEX list], [gradient direction/stops], empty centre stage for character
> and text, no people, no text, no signage, no logo.

Icon:
> Single [object] icon, [filled/outline] style, [stroke]px stroke in
> [HEX], corner radius [r]px, flat, transparent background, centred,
> no text. (Generate the set in one sheet for family consistency, then slice.)

Prop/object:
> [Object] in [art style], palette [HEX list], [shading], three-quarter
> view, transparent background, no text, no brand marks.

Music bed (generate or CC0 search terms):
> [genre] instrumental, [BPM] BPM, [mood], loopable 60s, no vocals,
> sparse arrangement leaving centre space for voice, [key instruments].

## Checks before an asset enters the timeline

- Palette sampled from the asset matches style-guide HEX (Delta-E ~3).
- No baked text/letters/logos anywhere (typeset in render layer only).
- Character identity consistent across poses (face, outfit, proportions).
- Transparent edges clean at 200% zoom; no halo on dark and light bg.
- Licence recorded for every non-generated asset (CC0/source/date).

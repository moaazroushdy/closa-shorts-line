# Style Guide — measurement protocol + fill-in template

How to measure a reference so another agent can rebuild it blind, then the
exact template to fill for `styles/<reference-slug>/references/style-guide.md`.
All positions are % of the 1080x1920 canvas (x from left, y from top) unless
stated in px at 1080x1920.

## 1. Colour measurement (never eyeball)

1. Extract frames: `python3 scripts/analyze_reference.py ref.mp4 --fps 5`
   (frames + dominant palette + scene cuts in the JSON report).
2. Sample flat regions, not anti-aliased edges: take the median of a 9x9 px
   patch inside each flat area (background, card, primary shape, accent,
   text fill, shadow). Record HEX + where sampled (frame time + x/y %).
3. Palette roles to fill: `bg`, `bg-alt`, `surface/card`, `primary`,
   `secondary`, `accent`, `accent-2`, `text`, `text-muted`, `shadow`,
   `success`, `danger`. A role the reference never uses = `absent`, not invented.
4. Gradients: sample both ends + midpoint; record angle in degrees
   (CSS convention, 0deg = to top) and stops as `HEX @ %`. Check 3 frames:
   static gradient vs animated (hue drift / position drift per second).
5. Grain/noise/vignette: zoom a flat area 400%; record grain opacity %,
   vignette strength (corner vs centre luminance ratio), texture type.
6. Contrast: text vs its background >= 4.5:1; if the reference violates it,
   record the measured ratio and flag it — clone the look, note the risk.

## 2. Typography measurement

- Cap-height of headline/caption/body as % of frame height (measure px on a
  1080x1920 frame / 1920). Font size in the render = cap-height / 0.7 approx
  for Latin; verify by overlaying a test render on the reference frame.
- Identify font by letterforms (a/g/R/Q, Arabic tooth/loop shapes); record
  closest match + free Google Fonts alternative + weight (400/600/800/900).
  Arabic metric matches: Cairo (geometric, heavy weights), Tajawal (clean),
  Rubik Arabic, Noto Kufi Arabic (display), IBM Plex Sans Arabic (text).
- Record: casing, letter-spacing (em), line-height (x), alignment, max words
  per line/group, stroke width (px + colour), shadow (offset px, blur px,
  opacity), highlight mechanics (word colour / box / underline swipe /
  scale), caption position (centre x%, block centre y%).

## 3. Layout measurement

- Safe margins: nearest element edge to each canvas edge, in % and px.
  House danger zones regardless of reference: right rail x>72% below y44%,
  bottom 20% (platform UI). If the reference puts content there, record it
  and move the clone's critical content out — declare the deviation.
- Grid: columns, gutter %, baseline rhythm; where headline / hero visual /
  captions / counter / logo sit (centre x%, top y%, width %).
- Corner radius (px at 1080 wide), border width, card padding %, icon size
  % of frame width, character height % of frame height.

## 4. Illustration / asset style

- Art style class: flat vector / 2D cutout / 3D render / isometric /
  kinetic type / infographic / stick figure / collage / photo+graphics.
- Line weight (px at 1080), outline colour, shading (flat / 2-tone /
  gradient / soft shadow), highlight side, texture overlay.
- Character construction: proportions (head:body ratio), eye style, hands,
  clothing rules; icon family (filled/outline, stroke px, corner style).
- Depth: parallax layers count + relative speeds; drop-shadow recipe.

## 5. Fill-in template (copy into the style package)

```markdown
# Style Guide — <reference-slug>
Source: <file/link> | analysed <date> | frames sampled <n> @ <fps>fps
## Palette
| Role | HEX | Sampled at (t, x%, y%) | Notes |
| bg | #...... | 0.5s, 50%, 8% | flat / gradient ... |
## Gradients / background treatment
## Typography
| Role | Font (match / free alt) | Weight | Cap-height %H | Colour | Stroke/shadow | Tracking/leading |
## Layout (1080x1920)
| Element | Centre x% | Top y% | Width % | Notes |
## Illustration rules
## Uncertain items (hypothesis + how to verify)
```

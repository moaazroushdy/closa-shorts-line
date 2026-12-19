# Scene Templates — parameterized recipes (slots drop in)

Each template: purpose, slots, layout (% of 1080x1920), motion (fit numbers
from motion-spec.md), audio cue, hold rule. Values are house defaults;
the forensic report overwrites them per reference.

## 1. Kinetic Headline (hook / verdict)
- Slots: `headline` (2-5 words), `accent_word`, optional `subline`.
- Layout: headline centre x50%, block centre y38-46%, width <=84%;
  cap-height 6-9%H. Subline y+9%H, cap-height 2.6%H.
- Motion: words slam/pop staggered 70-110ms, accent word last with slam-in
  + zoom punch 1.06; hold >=600ms after last word before cut.
- Audio: pop per word, riser into accent word, impact on land.

## 2. Big Number Reveal
- Slots: `number`, `unit`, `label`, optional `compare_number`.
- Layout: number centre y42%, cap-height 11-15%H, tabular figures;
  label above y30% (2.4%H), unit inline at 45% of number size.
- Motion: count-up 0.8-1.4s power2.out from 0 (or from compare value),
  scale settle 1.04->1.0 on land; label fades 150ms before count starts.
- Audio: tick/riser during count, thud + shimmer on land.

## 3. List Pop-in (steps / mistakes / benefits)
- Slots: `title`, `items[2-5]` each {icon, text <=6 words}.
- Layout: title y18-24%; rows start y34%, row height 9-11%H, icon 7%W,
  text start x14% (LTR) / mirrored RTL; max 5 rows, else split scenes.
- Motion: rows slide-up stagger 75ms; active row highlight box sweep on its
  trigger word; completed rows dim to 55% opacity.
- Audio: soft pop per row; check/click on completion.

## 4. Character + Speech Bubble
- Slots: `character` (pose), `bubble_text` (<=9 words), `emotion`.
- Layout: character height 46-58%H, centre x32% (LTR) / x68% (RTL);
  bubble opposite side, top y16-26%, width <=56%, tail to character.
- Motion: character pop-in 320ms back.out(1.4) or slide-in; bubble scale
  0.7->1 origin at tail, 280ms; idle float ±7px/2.8s; blink/expression
  swap on emotion word.
- Audio: boing/pop on bubble, voice carries the line.

## 5. Before / After Split
- Slots: `before` {visual,label}, `after` {visual,label}, `divider_label`.
- Layout: vertical split 50/50 (or horizontal y52%); labels top of each half
  y14%, cap-height 3%H; before desaturated -40% unless reference differs.
- Motion: before enters first, hold 700ms, divider wipe 450ms reveals after;
  after side gets accent glow pulse once.
- Audio: dull thud (before), bright chime (after reveal).

## 6. Map Zoom / Location
- Slots: `map_image`, `pin_label`, `zoom_from`, `zoom_to`, `route_path?`.
- Layout: map full-bleed; pin centre-ish (x50%, y44%); label card bottom
  safe y72-80%, width <=76%.
- Motion: scale zoom_from->zoom_to over 1.2-2.0s easeInOut with pin drop
  (y -80px -> 0, bounce back.out(2.2), 380ms) at 70% of zoom; route draw-on
  800ms if present.
- Audio: whoosh swell with zoom, pin pop.

## 7. Icon Burst / Feature Grid
- Slots: `centre` {icon|word}, `satellites[3-6]` {icon,label}.
- Layout: centre y44%, size 16%W; satellites on circle radius 30%W,
  labels under icons 2.2%H.
- Motion: centre slam-in; satellites pop stagger 55ms along radial paths
  (from centre to slot, 380ms back.out(1.7)); connecting lines draw-on 300ms.
- Audio: pop arpeggio ascending.

## 8. Timeline / Progress
- Slots: `stages[3-5]` {label, state}, `progress_%`, `counter?`.
- Layout: track y56%, x12-88%; nodes 4.5%W; labels alternate above/below
  or all above; counter top y30% if used.
- Motion: fill width animates to progress over 0.9-1.5s power2.inOut;
  node pops as fill passes it; current node pulses 1.0<->1.15/900ms.
- Audio: rising tick per node, success chime at final.

## 9. Quote Card
- Slots: `quote` (<=14 words), `attribution`, optional `portrait`.
- Layout: card x8-92%, y30-62%, radius per style-guide; quote cap-height
  3.4-4.2%H, line-height 1.35; attribution y+4%H under quote, 2.2%H muted.
- Motion: card slide-up 450ms; quote words fade stagger 45ms (Arabic:
  word groups, RTL order); big quote-mark scales in behind at 8% opacity.
- Audio: paper/soft whoosh in; music dips extra -3dB.

## 10. CTA End Card
- Slots: `cta_line`, `action` (follow/comment/share/save), `brand_mark`,
  optional `next_hook`.
- Layout: brand y30%, cta headline y44% cap-height 5-7%H, action pill
  y60-66% width <=64%; nothing critical below y80%.
- Motion: headline pop; pill pulse 1.0<->1.05/800ms x3 then rest;
  arrow/hand indicator bounce toward platform button side (declare side).
- Audio: final logo sting / chime; last frame holds >=800ms for loop point.
- Loop rule: final frame echoes frame 0 composition when the reference loops.

## Template record (fill per reference)

| Template used | Scenes | Fitted motion numbers | Deviations from defaults |
|---|---|---|---|

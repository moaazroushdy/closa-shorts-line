# Motion Spec — numeric animation library + easing-fitting protocol

The library below is the measuring ruler: fit every reference move to the
nearest entry, then record the fitted numbers (duration ms, easing, stagger,
overshoot) in the style package. Defaults are starting hypotheses, never
claims about a specific reference.

## Fitting protocol (how to measure a move)

1. Extract the move at full frame rate (12 fps minimum around transitions):
   `ffmpeg -ss <t0> -i ref.mp4 -t <dur> -vf fps=30 frames/%04d.png`.
2. Track one anchor point (element centre / scale / opacity) per frame;
   normalise progress 0->1 against time 0->1.
3. Fit: duration = first frame at rest - first frame moving; overshoot =
   (peak - final) / (final - start) as %; easing = nearest cubic-bezier
   below, or spring (stiffness k, damping c, mass m) if it oscillates.
4. Stagger = start-frame difference between sibling elements (ms).
5. Record camera separately: scale change %/s, pan px/s, rotation deg,
   shake amplitude px + frequency Hz.

## Easing ruler (cubic-bezier / spring equivalents)

| Name | cubic-bezier | Spring (k/c/m) | Feel |
|---|---|---|---|
| easeOut | (0.16,1,0.3,1) | 170/26/1 | smooth settle, no overshoot |
| easeOutBack soft | (0.34,1.4,0.64,1) | 210/22/1 | ~6% overshoot |
| easeOutBack pop | (0.34,1.56,0.64,1) | 260/20/1 | ~10-12% overshoot |
| easeOutBack slam | (0.22,1.8,0.36,1) | 340/18/1 | ~16-20% overshoot |
| easeInOut | (0.65,0,0.35,1) | — | symmetric moves, wipes |
| easeIn fast | (0.55,0,1,0.45) | — | exits, whip starts |
| linear | (0,0,1,1) | — | draw-on, progress, marquees |

GSAP equivalents: `power3.out` ≈ easeOut; `back.out(1.7)` ≈ pop;
`back.out(2.6)` ≈ slam; `elastic.out(1,0.45)` = springy overshoot with
oscillation; `expo.out` = long-tail settle.

## Animation library (defaults to fit against)

| Move | Default duration | Easing | Overshoot | Notes |
|---|---|---|---|---|
| Pop-in (scale 0.6->1 + fade) | 280-380ms | back.out(1.7) | 10% | captions, icons, numbers |
| Slam-in (scale 1.35->1, no fade) | 180-260ms | back.out(2.6) | 16% | hooks, verdict words |
| Slide-up (y +60px -> 0 + fade) | 350-500ms | power3.out | 0 | cards, list rows |
| Slide-in side (x ±120px) | 320-450ms | power3.out | 0 | RTL: enter from left reads forward |
| Wipe / mask reveal | 400-700ms | easeInOut | 0 | direction recorded; clip-path inset |
| Draw-on (stroke dashoffset) | 600-1200ms | linear/power1.inOut | 0 | charts, underlines, paths |
| Underline swipe | 250-400ms | power2.out | 0 | scaleX 0->1, origin = reading start (RTL: right) |
| Highlight box sweep | 300-450ms | power2.out | 0 | behind active word, one mechanism only |
| Shake (error/impact) | 300-450ms | keyframes ±8px decaying | — | 5-7 oscillations, amplitude halves |
| Zoom punch (camera 1->1.08) | 250-400ms | power2.out | 0 | on punch word; return over 600ms |
| Slow push-in (camera) | whole scene | linear | 0 | 1.00->1.05 over 3-5s |
| Parallax drift | whole scene | linear | 0 | layers at 0.3x/0.6x/1.0x of fg speed |
| Morph (shape A->B) | 500-900ms | easeInOut | 0 | same path point count or crossfade+scale |
| Glitch (RGB split + slice) | 120-240ms | steps(2-3) | — | pattern interrupt only, max 1/scene |
| Whip-pan transition | 220-320ms | easeIn then easeOut | — | blur 8-16px mid-move, direction recorded |
| Crossfade | 200-350ms | linear | 0 | calm/emotional styles |
| Slide-push transition | 380-550ms | easeInOut | 0 | new scene pushes old out, full-frame |
| Idle float | 2400-3600ms loop | sine inOut yoyo | — | y ±6-10px |
| Idle breathe/pulse | 1600-2200ms loop | sine inOut yoyo | — | scale 1.00<->1.03 |
| Counter count-up | 700-1400ms | power2.out | 0 | ease-out tail, tabular numbers |
| Typewriter | 28-45ms/char | steps | — | Latin only; Arabic = word-by-word reveal |

Stagger defaults: list rows 60-90ms, icon bursts 40-70ms, caption words
0ms (group swap) or karaoke colour on word timestamps, characters (Latin)
18-30ms. Exit rule: exits are 60-70% of entrance duration, easeIn, no overshoot.

## GSAP snippets (deterministic render; timeline seeked frame-by-frame)

```js
// Pop-in
gsap.fromTo(el, {scale:.6, opacity:0}, {scale:1, opacity:1, duration:.32,
  ease:"back.out(1.7)", transformOrigin:"50% 60%"});
// Slam-in
gsap.fromTo(el, {scale:1.35}, {scale:1, duration:.22, ease:"back.out(2.6)"});
// Slide-up stagger (list)
gsap.fromTo(rows, {y:60, opacity:0}, {y:0, opacity:1, duration:.42,
  ease:"power3.out", stagger:.075});
// Mask reveal (RTL-safe: reveal from right)
gsap.fromTo(el, {clipPath:"inset(0 0 0 100%)"},
  {clipPath:"inset(0 0 0 0%)", duration:.55, ease:"power2.inOut"});
// Underline swipe (RTL origin right)
gsap.fromTo(bar, {scaleX:0, transformOrigin:"100% 50%"},
  {scaleX:1, duration:.32, ease:"power2.out"});
// Zoom punch on word time t
tl.to(stage, {scale:1.08, duration:.3, ease:"power2.out"}, t)
  .to(stage, {scale:1, duration:.6, ease:"power2.inOut"}, t+.45);
// Whip-pan between scenes
tl.to(sceneA, {x:-1080, filter:"blur(12px)", duration:.26, ease:"power2.in"}, t)
  .fromTo(sceneB, {x:1080, filter:"blur(12px)"},
          {x:0, filter:"blur(0px)", duration:.3, ease:"power3.out"}, t+.2);
// Idle float (add once, yoyo)
gsap.to(el, {y:-8, duration:1.5, ease:"sine.inOut", yoyo:true, repeat:-1});
// Counter
const o={v:0}; gsap.to(o,{v:TARGET,duration:1.1,ease:"power2.out",
  onUpdate:()=>el.textContent=Math.round(o.v).toLocaleString("en-US")});
```

CSS equivalents use the cubic-bezier column of the easing ruler with
`animation-fill-mode: both`; GSAP is preferred because the render seeks one
master timeline deterministically (see render template).

## Camera + transition record (fill per reference)

| Item | Measured value |
|---|---|
| Push-in rate | __ %/s, scenes __ |
| Punch zoom | __ x, __ ms, trigger __ |
| Pan | __ px/s, direction __ |
| Rotation | __ deg, when __ |
| Handheld shake | __ px @ __ Hz / absent |
| Scene transition | type __, __ ms, direction __, easing __ |
| Idle loops | float __px/__ms, pulse __/__ms |

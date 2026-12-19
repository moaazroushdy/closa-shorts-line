# Forensic Report Template — Phase 1, fill completely per reference video

Copy to `styles/<reference-slug>/FORENSIC_REPORT.md`. Every field is filled
from measurement or marked `uncertain` + hypothesis + verification method.
No vague adjectives without numbers.

## 0. Source
- File/link: __ | duration __s | analysed __ | frames sampled __ @ __fps
  (+ __fps around transitions) | analyst tools: analyze_reference.py + manual

## 1. Technical specs
| Item | Value |
|---|---|
| Resolution / aspect | __x__ / __ |
| FPS (container / effective motion) | __ / __ |
| Duration | __s |
| Scene count / avg scene length | __ / __s |
| Pacing curve | scene lengths in order: __ ; speeds up at __, slows at __ |
| Visual changes per 10s | __ |

## 2. Visual DNA
- Palette (HEX, sampled at t/x%/y%): bg __ primary __ secondary __
  accent __ text __ shadow __ (full table in style-guide.md)
- Gradients: __ (angle, stops) | Background: flat/texture/grain __%/
  vignette __/parallax layers __
- Art style: __ | line weight __px | outlines __ | shading __ |
  corner radius __px | icon family __ | character construction __
- Layout: margins __% | headline at __ | hero at __ | captions at __ |
  counter/logo at __ (centre x%, top y%, width %)

## 3. Typography
| Role | Font match / free alt | Weight | Cap-height %H | Case | Tracking | Leading | Colour | Stroke/shadow |
| Headline | | | | | | | | |
| Caption | | | | | | | | |
| Body/label | | | | | | | | |
- Highlight mechanics: __ | caption style: __ | words per group/line: __

## 4. Motion language
| Move | Where | Duration ms | Easing (bezier/spring) | Stagger ms | Overshoot % |
|---|---|---|---|---|---|
- Camera: push __%/s | punch __x/__ms | pan __px/s | rotation __deg |
  shake __px@__Hz
- Transitions: type __ | __ms | direction __ | easing __
- Idle loops: __

## 5. Timing & sync
- Trigger model: word / sentence / beat | entrance-to-word offset __ms
- Hold before cut: __ms typical | rhythm rule: __

## 6. Audio
- Music: genre __ mood __ BPM __ | SFX inventory + triggers: __
- Loudness: __ LUFS, peak __ dBTP, LRA __ | voice-music gap __dB,
  ducking attack/release __/__ms | silence gaps: __

## 7. Story structure
- Hook (0-3s technique, first frame/words): __
- Body pattern: __ | retention devices + timestamps: __
- Ending/CTA mechanic + loop: __

## 8. Scene-by-scene breakdown
| # | Time | On screen | Assets | Animation | Transition in | Text | Audio |
|---|---|---|---|---|---|---|---|

## 9. Recipe extraction
| Scene(s) | Template | Slots | Fitted numbers |
|---|---|---|---|

## Uncertain register
| Item | Hypothesis | How to verify | Impact if wrong |
|---|---|---|---|

---
name: motion-graphics-style-clone
description: Motion-Graphics Style Clone — reverse-engineer any reference vertical video (9:16, 20-90s) frame-by-frame into a reusable style package (forensic report, HEX palette, typography, numeric motion language with easing/stagger/overshoot, parameterized scene templates, audio/SFX map, storytelling pattern), then recreate that exact look and feel for ANY new topic. Trigger on: reference video, clone/copy this style, extract the motion graphics, انسخ الستايل, استخرج موشن جرافكس من الفيديو, اعمل زي الفيديو ده, style transfer for Shorts/Reels/TikTok. Inputs accepted: a reference video file/link, an idea only, a full script, or a voiceover audio file — in Arabic (Egyptian/fusha, RTL) or English. Output: forensic style package + scene plan + rendered 1080x1920 video in the cloned style. Never copies copyrighted characters, logos, or music; style only, original equivalents.
---

# Motion-Graphics Style Clone — استنساخ ستايل الموشن جرافكس من فيديو مرجعي

Owner order 2026-12-19: store this skill and wire it into every motion-graphics
repo so the exact style he wants can be pulled out of any similar reference
video easily and reused for any new topic.

**Visual signature of the method (one sentence):** every reference frame is
measured — colour in HEX, type in % of frame height, motion in ms +
cubic-bezier/spring + stagger + overshoot — and rebuilt as parameterized
templates, so the clone is a numeric recipe, never an impression.

This is a **method skill**: it ships no fixed look. Each reference video
produces its own style package under `styles/<reference-slug>/` (forensic
report + filled references), and that package then drives production for new
topics. The files in `references/` are both the measurement protocol and the
blank templates to fill.

## House rules that always apply (owner systems)

- **Skill-first:** name this skill before executing; no ad-hoc style guessing.
- **viral-video-system Stage 0 first** for any video that will publish:
  seed viewer, demand, packaging, hook, retention, share/save, score —
  before script/render. Cloning a style never skips the front gate.
- **Bounded hill-climbing:** style/template choices are candidate tournaments
  (micro: 3 candidates; standard: 5-8 screened to beam 3, max 2 rounds/stage
  + 3 final). Frozen objective + hard gates; accept only measured improvement
  above noise; stop on plateau. Never an endless loop.
- **First-time-right-art:** style bible + one proof frame judged before full
  production; beauty rubric avg >= 8, no axis < 7; 168px/grayscale/mobile
  checks; predicted-vs-owner ledger.
- **Captions-artistry** for burned captions (1-3 word groups, one emphasis
  mechanism, word-level sync, no dark plate by default) and
  **arabic-video-typography** for glyphs: Arabic RTL, split by **words only,
  never characters**, correct shaping, safe zones (x120-888, y288-1248 on
  1080x1920; captions end <= y1240).
- **Transition-sounds:** every transition/scene change carries an SFX or a
  declared deliberate silence with reason, frame-synced, ducked under voice.
- **Measure, never claim:** no number without a frame, a probe, or a count.
  Uncertain = labelled `uncertain` + best hypothesis + how to verify.
- **Garbled Arabic / broken text vetoes** regardless of score. No generated
  text baked into AI imagery; all text is typeset in the render layer.

## Phase 1 — Forensic analysis (silent first, then report)

Run `scripts/analyze_reference.py <video>` for the machine layer (specs,
frame extraction at 4-6 fps, denser 12 fps around detected transitions,
dominant palette HEX, scene-cut list, loudness), then do the human layer on
the extracted frames. Fill `references/forensic-report-template.md` completely:

1. **Technical specs:** resolution/aspect, fps, duration, scene count,
   average scene length, pacing curve (where it speeds up/slows down).
2. **Visual DNA:** exact HEX palette (bg/primary/secondary/accent/text/
   shadow), gradients (angle + stops), background treatment (flat/texture/
   grain/vignette/parallax layers), art style, illustration rules (line
   weight, outlines, shading, corner radius, icon family, character
   construction), layout system (safe margins, grid, element positions as
   % from top/left).
3. **Typography:** closest font + free Google Fonts alternative, weights,
   sizes as % of frame height, casing, letter-spacing, line-height, colours,
   stroke/shadow, highlight mechanics, caption style, words per line/group.
4. **Motion language (most important):** every animation type with duration
   ms/frames, easing (cubic-bezier or spring stiffness/damping/mass),
   stagger, overshoot %; camera behaviour (zoom/pan/push/rotate/shake with
   speed + magnitude); transitions (type/duration/direction/easing);
   idle/loop animations. Protocol: `references/motion-spec.md`.
5. **Timing & sync:** word-triggered vs sentence-triggered, visual changes
   per 10s, rhythm rules, hold times before cut.
6. **Audio:** music genre/mood/BPM, SFX types and exact trigger points,
   voice-vs-music loudness ratio, ducking. Protocol: `references/audio-guide.md`.
7. **Story structure:** hook technique (first 3s), body pattern, retention
   tricks (pattern interrupts, re-hooks, progress cues), ending/CTA.
8. **Scene-by-scene table:** timestamp, on-screen content, assets, animation,
   transition, text, matching audio — every scene, no sampling gaps.
9. **Recipe extraction:** classify scenes into parameterized templates
   (`references/scene-templates.md`); each template gets slots
   (text/image/number/icon) so new content drops in.

Sampling rule: 4-6 frames/sec minimum; 12 fps within +/-0.5s of every
transition; full frame rate for the single fastest move to fit its easing.
If detail is insufficient, ask for exactly the missing segment/frames —
never invent.

## Phase 2 — Build the style package

Output `styles/<reference-slug>/` mirroring this skill's structure with every
value filled from Phase 1 (no placeholders left): `SKILL.md` (the cloned
style's own skill), `references/{style-guide,motion-spec,scene-templates,
audio-guide,storytelling}.md`, `scripts/` (render code), `assets/ASSETS.md`
(required assets + generation prompts; original equivalents only).

**Default render stack: HTML + GSAP, deterministic frame-stepped render**
(`scripts/render_html_gsap_template.html`). Why, in this house: exact numeric
easing/stagger control, perfect Arabic RTL shaping in the browser engine,
no licence cost, reproducible frames (seek the timeline, screenshot, encode
with FFmpeg), and it matches the owner's existing html-render-core pipeline.
Remotion is acceptable when the repo already uses React; MoviePy/FFmpeg-only
when the style is pure cuts/zooms with no typography choreography. State the
choice and why in the package.

## Input handling (production mode, once a style package exists)

a) **Idea only** -> write the script in the style's storytelling structure
   (`references/storytelling.md`), show it, wait for approval, then produce.
b) **Script given** -> split into scenes, map each scene to a template,
   present the scene-plan table, then produce.
c) **Voiceover audio given** -> transcribe with word-level timestamps
   (Whisper), build the timeline from the voice so every visual entrance
   lands on its trigger word; never stretch the voice to fit the visuals.
d) **Arabic + English:** Arabic is RTL end-to-end (layout mirrored, reading
   order right-to-left, karaoke sweep right-to-left), Arabic-friendly fonts
   matched to the style (Cairo/Tajawal/Rubik Arabic/Noto Kufi Arabic as
   metric matches), shaping by the text engine — never split Arabic into
   letters, never reverse strings manually. Numbers/dates follow the
   dialect convention declared in the brief.

## Step-by-step pipeline

1. Stage 0 viral front gate (publishing videos) + seed viewer declared.
2. Script (or transcript) -> scene plan table (template per scene, slots filled).
3. Style tournament if the look is not yet locked (bounded hill-climbing).
4. Asset list -> generate/collect original assets (`assets/ASSETS.md` prompts);
   real product reference image mandatory for product ads, natural pack size.
5. Proof frame per template -> judge (rubric >=8/no axis <7, 168px, grayscale).
6. Timeline build: word-level sync, motion-spec values verbatim, SFX ledger.
7. Render 1080x1920 deterministic; encode H.264/AAC.
8. QA checklist below; fix or declare every flaw before delivery.
9. File owner corrections into the style package so the next video is right
   first time.

## Hard rules (non-negotiables that preserve the look)

- Palette HEX, font, and easing values from the forensic report are law;
  deviations need a declared reason and a tournament win.
- One emphasis mechanism per beat (colour OR scale OR box OR underline).
- Text never enters platform danger zones (right rail x>780 below y840,
  bottom third); captions end <= y1240.
- No static frame > 3s; a visual reset at least every ~2s in Shorts pacing
  unless the reference's measured rhythm says otherwise.
- Entrances land on trigger words within +/-80ms; SFX on the exact frame.
- Style yes, assets no: never clone copyrighted characters/logos/music;
  build original equivalents with the same construction rules.
- Loudness -14 LUFS integrated, true peak <= -1.5 dBTP, voice always on top.

## Common mistakes

- Eyeballing colour ("a warm orange") instead of sampling pixels -> HEX.
- Copying scene content instead of extracting templates with slots.
- Ease-in-out everywhere; references live on overshoot springs — fit them.
- Sentence-block captions (read-ahead kills retention); 1-3 word groups.
- Splitting Arabic by characters or reversing it manually -> broken shaping.
- Rendering at 720p "to save time" then upscaling type — type goes soft.
- Music at voice level; duck -12 to -18 dB under speech (audio-guide).
- Declaring fidelity without a side-by-side frame comparison.

## Output spec

1080x1920 (9:16), 30 fps default (match reference if 24/60 measured),
H.264 High profile, yuv420p, AAC 48kHz, -14 LUFS / <=-1.5 dBTP, duration per
brief (style sweet spot from forensic pacing curve), file naming
`<topic-slug>_<style-slug>_v<N>.mp4`, plus clean master without burned text
when upscaling/re-captioning is planned.

## QA checklist (run before delivering, report each line)

- [ ] Palette: sampled output frames match report HEX within Delta-E ~3.
- [ ] Font/weights/sizes (% frame height) match; Arabic shaping intact RTL.
- [ ] Easing/stagger/overshoot values identical to motion-spec; spot-check
      3 entrances frame-by-frame against the reference timing.
- [ ] Safe margins respected; nothing critical bottom-third/right-rail.
- [ ] Sync: entrances on trigger words +/-80ms; captions word-level.
- [ ] Audio: -14 LUFS, peak, ducking, SFX ledger complete (or silence+reason).
- [ ] Proof frames passed rubric/168px/grayscale; side-by-side vs reference.
- [ ] No copyrighted character/logo/music; assets original.
- [ ] Flaws declared plainly; fidelity score with what cannot clone + workaround.

## Minimum questions (ask only these, only if missing)

1. Language/dialect (Egyptian Arabic / fusha / English)?
2. Target duration?
3. Voiceover file, or generate voice?
Everything else: decide from the reference and state the decision.

## References in this package

- `references/forensic-report-template.md` — Phase 1 report, fill per video.
- `references/style-guide.md` — colour/type/layout measurement + template.
- `references/motion-spec.md` — numeric animation library + GSAP/CSS code.
- `references/scene-templates.md` — 10 parameterized templates.
- `references/audio-guide.md` — music/SFX/mixing/sync.
- `references/storytelling.md` — hook/body/retention/ending patterns.
- `scripts/analyze_reference.py` — machine forensic layer (tested).
- `scripts/render_html_gsap_template.html` — deterministic render starter.
- `assets/ASSETS.md` — asset list + generation prompts.
- `TEST_PROMPTS.md` — validation prompts, fidelity method, install notes.

<!-- hook-taxonomy-mandatory:v1 -->
## Hooks Mandatory (owner order 2026-12-20)
Every video/output here MUST pass the hook gate
(`skills/hook-taxonomy-mandatory/SKILL.md`, 36 hook types:
anticipation, fake-out, danger, curiosity gap, incomplete list,
process-first, before/after, impossible number, villain, confession,
wrong-answer, countdown, comparison, shock, question, pattern
interrupt, audio/text hooks, and more). No script/render without
declared hook: types, source scene, Frame 0, 0-4 word text, first
line, first sound, open question, stakes, partial/full payoff times.
STORY LAW: open at the MOST EXCITING scene (cold open / in medias
res), withhold its outcome, then rewind/continue and return to that
scene for payoff; never setup/greeting/logo/title/definition first.
Muted 2s: topic+stakes+question. Hill-climb 5-8 hook TYPES -> beam 3
-> blind pairwise; partial payoff ~25%, re-hook 40-60%, full payoff +
callback. Adaptation here: most-exciting-scene cold open for stories; anticipation/fake-out/danger where they fit; wisdom/verdict as payoff. Truth/Arabic veto;
measure VVSA/stayed + APV/completion, predicted vs realised logged.
Evidence: Sam Foundation reel anticipation/fake-out/danger (creator
claim, lead-magnet engagement, not proof); no hook guarantees virality.

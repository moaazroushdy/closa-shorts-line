# A character-led Shorts line you can actually run

This is the working kit behind one Arabic YouTube Shorts channel: a single recurring
character, a measured visual grammar, and a gate that reads the finished file and refuses
it if it does not measure up. It is not a prompt pack. There are no prompt dumps in here.
There is a production line: a spec goes in, a gated film comes out, and every number in the
gate was read off the encoded file, not estimated.

If you have a channel, a topic and no team, you can run this. One film is about four
minutes of compute after the stills and the voice-over exist.

## What it produces

A 15-20 second vertical film, 1080x1920 at 30 fps, with:

- one recurring character whose face stays the same because every still is generated from
  a single reference image, never from text alone;
- kinetic Arabic captions in 2-4 word chunks that break on meaning, with one gold turn
  word per chunk;
- a camera that never sits still: three virtual angles cut from one 2K still, a picture
  reset at least every 2.5 seconds;
- three audio layers: the voice, a low bed under it, and punctuation on the cuts;
- a gate verdict measured on the delivered file.

`assets/` holds two stills from a film built with this kit, so you can see the look before
you run anything.

## Why this is different from a prompt collection

**The grammar is measured, not assumed.** `workflows/measured-grammar.md` records the
numbers read off a reference Short that already works: 15.18 s long, six caption beats,
the photo occupying the top 60.2% of the frame, a flat band below it, a gold rule at
y=813 with 60 px margins, a 52 px Arabic cap height over a 22 px English subline, voice
only, no music. Our first film built to that grammar matched every element within 2 px.

**The gate reads the file.** `pipeline/audit.py` opens the delivered mp4 and measures:
length, first motion, longest still, the gap between visual resets, frame-0 ink, caption
safe zone, loudness and true peak, whether every picture change carries a sound onset,
letterboxing, whole-frame and picture-only freezes, voice dead air on the voice stem, and
whether her face is in frame in every beat. A film that fails is not delivered.

**The character is a system, not a lucky prompt.** `SKILL.md` carries the identity anchor
block that must be pasted verbatim, the wardrobe rules, ten action scenes with the camera
behaviour for each, ten places with the idea each one carries, and an honest log of where
identity drifted across a ten-scene run.

**The rules that shape a film are sourced.** `workflows/shorts-distribution.md` holds
twelve distribution rules with a strength label and a link for each, and a separate list
of the folklore that must never become a gate number.

## Run it

You need Python 3 with Pillow, numpy and ffmpeg on the path, plus a way to generate stills
and a voice-over. The kit assumes an image-edit model that accepts a reference image, and
speech generation. It does not assume a video model, and that is a real limit: see below.

```
demand/
  pull.py           today's search demand for this lane, four free sources, no estimates
  SKILL.md          what each source measures, and how a phrase becomes the title and the hook
  seeds.json        the phrases people type, in their words, not ours
  niche.json        what counts as this channel's territory, and what is excluded from topic choice
pipeline/
  make_film_v2.py   one command: voice in, beat grid, render, mix, gate
  render_v2.py      the lane itself: scrim, kinetic captions, three cameras, proof cards
  audio_v2.py       three-layer mix, two-pass loudness to -14 LUFS
  chunker.py        meaning-aware Arabic caption chunking
  compose.py        one still plus one line pair to a finished frame (the older band lane)
  audit.py          the gate, measured on the delivered file
  spec.example.json a complete spec: six lines, six stills, cards, cameras
```

A film is a spec and one command:

```bash
python3 pipeline/make_film_v2.py spec.json
```

The spec is six lines of copy, six stills, a voice-over path, the camera per beat and any
proof card. Everything else is the lane.

## The order that matters

0. The phrase. Run `python3 demand/pull.py --seeds demand/seeds.json --niche demand/niche.json --geo EG --out demand/<date>.json` and pick the phrase this film is about from what came back, spelled as the file spells it. The three hooks in step 1 and the title are written on that phrase. A film whose subject no source measured is a film about us, not about the viewer. `demand/SKILL.md` says what each source measures and what none of them can: no free source returns search volume, so no volume is ever written down.
1. Three candidate hooks, each with an archetype, each built on the phrase from step 0. Pick one before a frame exists.
2. A costume brief per beat: garment and cut, colours, fabric, why it fits this film, which
   place it belongs in. Two films in a row may not open in the same outfit.
3. Places chosen for what they make the viewer feel, never a default desk.
4. Six stills, all generated from one reference image.
5. The voice-over, then the beat grid from its own phrases.
6. Render, mix, gate.
7. A contact sheet inspected at 360 px, a muted watch, a phone-speaker watch.
8. The pinned comment written before publish.

## What this kit cannot do

- **No lip-sync.** There is no video model in the chain, so the character does not move her
  mouth to the words. Motion is a deliberate push, sway and punch built into the render.
  The reference this was modelled on uses generated video; that is the one gap money or a
  video model closes.
- **The stills cost generation calls.** Six per film. Identity holds because of the single
  reference image, not because it is free.
- **No music library.** The bed is synthesised procedurally so nothing is licensed.

## Honest state

One film from this line is published, and its gate verdict, its measured numbers and its
transcript are recorded. Two more are built and gated. Nothing here claims a result the
channel has not earned: a rule is only called working after the platform's own numbers
exist for the films that used it, and `workflows/shorts-distribution.md` says exactly which
numbers those are.

## Licence and use

Take it, run it, change it. If you publish films made with it, the only thing asked is that
you keep the gate honest: measure the delivered file, and do not report a number you did
not read.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill Climbing — every stage + final whole

Core: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). This repo uses bounded
candidate tournaments at every meaningful stage and again on the final whole:
diverse candidates → frozen objective + hard gates → cheap screening → diverse
beam/Pareto → one-lever refinement → keep only measured improvement above noise →
ledger → final-whole climb. Micro budget = 3 candidates/beam 2/1+1 rounds.
Standard = 5–8 screened to beam 3, max 2 refinement rounds/stage + max 3 final
rounds. Deep only by explicit owner order. Stop on target, 2 no-keep rounds,
marginal gain/noise, evaluator disagreement, or cap — never very long loops.

- **Domain:** video
- **Stage map:** Stage 0 Viral Front Gate → idea → packaging → hook/script → visual → voice → edit → final whole → publish/measure
- **Every existing skill** carries a skill-specific Bounded Hill-Climb Contract.
- **Ledger:** `docs/hill-climb-ledger.md`.

**Stage 0 Viral Front Gate is mandatory before script/render:** seed viewer/persona,
demand evidence, one promise, packaging candidates, presentation/process opening,
hook, retention architecture, share/save/comment triggers, emotion arc, and
calibrated score/gate. No production before pass or logged owner override.

## First-Time-Right Art (owner order 2026-12-19)
Mandatory before any art/visual production in this repo: read and apply
`docs/FIRST_TIME_RIGHT_ART.md` — style bible + proof frame, 5–8 art-direction
candidates screened to beam 3, blind pairwise finalists, beauty rubric
avg>=8/no axis<7, Docker-terminal golden anchor, no full render/build before
proof frame passes, predicted-vs-owner-verdict ledger. Openings: 5–8 candidates,
muted first-2s topic+stakes+open question. Every transition declares intentional
SFX or deliberate silence with reason in the SFX ledger; QC fails missing declarations.

<!-- incomplete-list-open-loop:v1 -->
## Incomplete-List Open Loop (owner order 2026-12-19)
Where a list/table/checklist genuinely fits, consider the empty-table
retention pattern (`skills/incomplete-list-open-loop/SKILL.md`): Frame 0
shows a titled incomplete table/list/scale with named rows, muted-readable
(topic + stakes + open question in 2s, presentation-opening and
process-first compatible); rows fill one by one on beats, strongest/verdict
row last, completed table held at the end. Adaptation here: verdict/evidence table fills on story beats; strongest row last.
Declare row count + fill times in the brief/plan; every promised row paid
off, no fake/padded rows, safe-zone/168px readability, SFX or deliberate
silence per row fill. Bounded hill-climb tournament on list title, row
order, fill timing; measure stayed/VVSA, APV/completion, rewatch, share/save
vs comparable work, one variable per test. Evidence: Logan Forsyth breakdown
(8.3M -> 43.9M creator-reported repost example, not controlled proof).

## Motion-Graphics Style Clone (owner order 2026-12-19)

Reference-video style extraction lives at `skills/motion-graphics-style-clone/SKILL.md` (forensic Phase 1 -> reusable style package Phase 2 -> validation Phase 3). Pipeline rule: when the owner sends a reference video and asks for its style (انسخ الستايل / اعمل زي الفيديو ده), run this skill first — measure HEX palette, type %H, motion ms+easing/stagger/overshoot, scene table, parameterized templates — then produce inside this repo's pipeline. Viral Stage 0, bounded hill-climbing tournaments, proof frame, captions-artistry, Arabic RTL words-only, SFX per transition. Style only; never copyrighted characters/logos/music.

## Abdo Builds Things skills in this pipeline (owner order 2026-12-19)

Extracted by studying the Abdo Builds Things channel; canonical source: https://github.com/moaazroushdy/abdo-builds-things-skills (money figures there are the creator's claims pre-expenses, never profit promises). Invoke each skill at its pipeline stage, not as parked files:

- `skills/abdo-builds-things/code-cartoon-channel/SKILL.md` — idea/script stage: measured style + approved start frame + voice-first before any animation/render.
- `skills/abdo-builds-things/agent-qc-before-delivery/SKILL.md` — pre-delivery gate: contact sheet, reference comparison, invented-items file before owner sees output.
- `skills/abdo-builds-things/design-system-from-reference/SKILL.md` — style-lock/proof-frame stage: one reference image -> measured design system for every screen/scene.
- `skills/abdo-builds-things/shorts-proof-of-work/SKILL.md` — publish cadence: proof-of-work Shorts that sell the long video and clients.
- `skills/abdo-builds-things/content-money-math/SKILL.md` — Stage 0 greenlight: RPM/break-even after subscription+time before producing content.
- `skills/abdo-builds-things/ai-editing-chatcut/SKILL.md` — edit/montage stage: chat-driven editing, Arabic captions as motion graphics.

Hard gates stay: approved start/proof frame before render, agent QC before delivery, break-even math before production spend, no invented numbers.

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

<!-- text-placement-reel-2026-12-21 -->
## Text Placement — أماكن الكتابة (owner order 2026-12-21, reel عبدالرحمن خالد)
Mandatory at plan + QC via `skills/platform-text-safe-zones/SKILL.md` (all video repos EXCEPT explainer;
reel gave positions qualitatively, pixels = measured MASTER 1080x1920):
- TEXT HOOK at TOP: pill/banner x140-760, y300-420; 2-line hook may extend
  to y560 only if pill zone insufficient — declare which; never below eye line.
- EYE-LINE LOCK: eyes y≈640 (band y600-700, face y560-900), eye y within
  ±20px across cuts AND zoom/punch-in; zoom scales around the eye line.
- CAPTIONS lower-middle: x140-760, y990-1240, word-by-word synced.
- GREEN SAFE ZONE: MASTER x120-888, y288-1248 (below y840 x120-780).
- RED ERROR ZONE = HARD VETO / QC hard fail: top y<288, bottom y1248-1920,
  right rail x780-1080 below y840 — no text, no eyes/face-critical, no
  product-critical content there under any circumstances.
Source: https://www.facebook.com/reel/1546305397326050/ (2026-12-14 as shown).

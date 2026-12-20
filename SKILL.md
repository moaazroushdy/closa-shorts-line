---
name: lamis
description: "Build the Closa character Lamis: her locked identity, wardrobe, the ten action scenes that hold attention, the camera and motion per action, and the channel voice. Load before generating any Closa still, film or prompt that contains her."
---

# Lamis — the Closa character system

One identity, one wardrobe logic, one camera language, one voice. Every Closa film is
built from this file. If a generated image or a line of copy disagrees with this file,
the file wins.

Measured grammar for the film itself lives beside this skill in
`references/closa-grammar.md`; the numbers there come from the channel's own
best-performing Short (dfovKwC4znM) and are not a matter of taste.

## 1. Identity anchors

Never describe her from scratch. Paste the block below into every prompt, verbatim,
and always pass a reference image with `tools image edit` (never `image create`).

```
IDENTITY ANCHOR (must not change): Lamis, the same woman as the reference image.
Same face shape, same large dark-brown eyes with the same eyebrow arch, same
straight nose, same full lips and closed-lip smile, same warm olive skin, same dark
brown hair with the loose side strands falling on her right, same small gold hoop
earrings, same age around thirty. Same photographic language: warm amber key light,
cool teal rim, shallow depth of field, subtle film grain, no text, no logos, no
watermark, no border.
```

Mechanism that actually held identity, tested on ten scenes: `tools image edit` with
`--model-mode smart`, `--aspect-ratio 9:16`, `--image-size 2K`, the canonical still as
the single reference image, and the identity block above as the first paragraph of the
prompt, with the scene as the second paragraph. No seeds are exposed by the image tool;
the reference image is the seed. One reference, not several, because multiple references
pull the face toward an average.

Canonical still: `/downloads/closa-base-f1.png` (full-length copy of the channel's
existing character, extended to a clean 9:16 frame with no caption band).

### Known drift, from the ten-scene run

- Small props the prompt names can be dropped: the headset in the call scene did not
  render. Re-check every named prop in the output before delivery.
- Wardrobe can add itself: a trench coat in the street scene, an apron in the kitchen.
  That is acceptable and stays inside the wardrobe logic below, but check it is not a
  new colour family.
- Trousers drifted khaki in the pyramids scene. Black trousers are the rule; re-prompt
  if a scene comes back in another colour.
- Hair parting holds; the loose side strands sometimes move to the other side. Acceptable.

## 2. Wardrobe

Full wardrobe: `references/wardrobe.md` (eight named looks, colour story each, which
scenes each belongs in, and the drift risk each one carries).

Hard constraint, stated by the owner: nice, chic and modest. Every look covers her
fully, long sleeves and high neckline, nothing tight or sheer, no shorts, no swimwear.
Chic comes from cut, fabric, colour and styling, never from skin.

Check before any frame is used: if a look shows more than her face, neck, hands and
forearms, it is rejected. Run the check on the generated image, not on the prompt.

The white shirt and black trousers is look 1, not the look. A film picks the look that
belongs to its place and its line.

## 3. The ten scenes and what she is doing

Each entry is scene, action, and what the camera does. The action must be readable in
under one second at phone size, and the hands must be doing something.

| # | scene | action | camera |
|---|-------|--------|--------|
| 1 | modern kitchen, morning | cutting a red apple into slices, knife and apple sharp in the foreground | medium close, slight low angle, hands in the lower third |
| 2 | same kitchen | peeling potatoes over a steel bowl, steam behind her | medium, hands and bowl in frame, she looks down then up |
| 3 | Giza pyramids, late afternoon | standing, hands loose, hair moving in the wind | wide-ish medium, pyramids sharp behind, she is 40% of the frame height |
| 4 | meeting room | beside a glass whiteboard with a hand-drawn funnel, marker in hand, mid-explanation | medium, board readable at the edge, she is off-centre |
| 5 | city street at night, wet | walking toward camera, coat over the shirt | medium, shallow focus, bokeh behind, slight motion in the frame |
| 6 | office, close | holding a phone toward camera showing a rising chart | close-up, phone and face share the frame |
| 7 | boat at sea, daylight | at the rail watching two dolphins break the surface, three-quarter from behind so the face still reads | medium wide, sea and dolphins in focus, she is the foreground anchor |
| 8 | Cairo street market | talking to a vendor, both hands open, listening as much as speaking | medium, vendor seen from the side and out of focus |
| 9 | shopping mall | talking across a counter to a customer, leaning in, one hand explaining | medium, customer from behind and out of focus |
| 10 | her desk, office | headset video call, one hand raised mid-explanation, other party off-frame | medium close, laptop turned away, screen light on her face |

Rule that keeps the films cheap: any second person is off-frame, from behind, or out of
focus. Never a second locked face.

## 4. Motion that holds attention

- The picture never stops. Inside a beat, a slow push (about 4% over the beat) plus a
  small sway is the floor, not the ceiling.
- One new still per beat, hard cut, one beat per spoken line. A gesture change is the
  beat marker; the face does not change.
- The action should be in progress at frame 0, never about to start.
- Hands do the talking: point, open palm, hold the object, stop the viewer. Same gesture
  vocabulary as the reference: neutral, index up, both palms up, hands clasped, flat
  palm out, open and certain.

## 4b. The two lanes

`legacy_band_v1` — the split band measured off dfovKwC4znM (photo top 60.2%, flat navy
band, gold rule, Arabic over English subline, voice only). Kept for archival parity.

`lamis_v2` — the default for new films. Full-bleed still with a soft lower scrim, kinetic
Arabic captions in 2-4 word chunks with one gold turn word, a virtual three-camera
rotation from the single 2K still, a picture reset at least every 2.5 s, a three-layer
audio stack, and no English subline unless the film is bilingual. Numbers in
`references/closa-grammar.md`.

## 5. Voice

- Channel voice: **Aoede**, female, Egyptian Arabic, warm and confident, unhurried,
  one short pause between lines. Permanent for the channel; do not substitute.
- Speech is rendered by the main agent (`tools speak`) and handed over as a file. A
  film's lines are written first, approved, then spoken: the on-screen line and the
  spoken line must be word for word identical.
- In `lamis_v2` the audio is three layers, mixed and measured: (1) the voice, dead air
  trimmed so no gap between phrases runs past 0.14 s; (2) a subtle rhythmic bed about
  19 dB under speech; (3) punctuation about 6 dB under: a whoosh at frame 0, a soft pop
  on each caption chunk, a riser into the turn. One deliberate pause before the turn is
  kept. The mix lands at **-14.0 LUFS ±1.0, true peak at or under -1.0 dBTP** — this
  settles the old -16 question: -14 wins, everywhere, in the skill and in the gate.
- In `legacy_band_v1` the voice is the only audio. That is an archival setting, not a
  choice to make for a new film.

## 5b. Places

Full set: `references/locations.md`. Every place carries an idea, the stories it suits,
the wardrobe it pairs with, and what the camera can do there that it cannot elsewhere.
Never default to a desk: pick the place that makes the line land.

## 5c. Before a single asset is generated

0. **Costume brief, one line per beat, before any frame is generated.** The actual outfit
   in words, trendy and modest, chosen for this film's idea and that beat's place — not
   the white shirt by default. Each line names: the garment and its cut, its colours, its
   fabric, why it fits this film's idea, and which place it belongs in. Generation starts
   from that description, never from a wardrobe guess.
   Two rules bind it: two films in a row must not open in the same outfit, and a costume
   change inside one film is allowed only where the story turns. The modest check does
   not move: face, neck, hands and forearms only. Trendy comes from cut, fabric, colour
   and styling.
1. Three candidate hooks, written down, each with its archetype: contrarian, investigator
   (secret), experimenter (test), teacher (step), magician (visual command), fortuneteller
   (shift). Pick one. The hook is chosen, not stumbled into.
2. Read-aloud test on every line: one breath, no stacked clauses, concrete nouns and
   verbs. A line that needs a second read is rewritten, not shortened.
3. Name who would send this to a friend, and why. If there is no answer, the film has no
   share value and the script goes back.
4. Frame 0 must be mid-action: an object in hand or a gesture already in progress, with
   the picture, the caption, the voice and the audio hit all landing inside 0.8 s.

## 5e. The Check step, and what a number means

Distribution rules live in `references/shorts-distribution.md`, twelve of them, each with
a strength label and a source. Three bind every film: the hook lives in the frame and not
in the title; frames stay simple with the key element central and uninterrupted for a
second; and no gate may ever assume a warm-up, a test audience or a viral push, because
the platform says there is no such stage.

When a film has 24-48 hours of data, record engaged views and viewed-vs-swiped-away with
the date. Raw views mean nothing since March 2025: every start and replay counts as a
view, and engaged views is the old metric and the one monetisation uses. Judge against
the channel's own median for the format, never against our best film. One rule changes per
cycle; a rule that loses its numbers is deleted, and its numbers are kept.

## 5d. The two watches, as steps not intentions

- **Mute watch**: play the whole film with the sound off. The idea and the turn must land
  from picture and caption alone.
- **Phone-speaker watch**: play it on a phone speaker. No clipped consonants, no pop
  fatigue, no bed drowning the voice.
- **Contact sheet at 360 px**: build one from six frames, inspect it at 360 px wide.
  Check: Arabic joins unbroken, the gold word still readable, nothing in the platform UI
  dead zone, wardrobe modest, layout different from the previous episode.

## 5f. Pre-publish checklist

1. Hook archetype named and the three candidate hooks written.
2. Costume brief written per beat.
3. Read-aloud test passed on every line.
4. Mute watch and phone-speaker watch done; contact sheet inspected at 360 px.
5. Gate run on the delivered file, 16 checks, nothing failed.
6. Timestamped Arabic transcript written, one line per spoken or on-screen line.
7. 9:16 cover set (it wins the grid and search, not the swipe feed).
8. **Pinned comment prompt written**, in the voice of the two comments on the live film:
   one real question a viewer can answer in a line, no link, no pitch.
9. Handoff issued with the gate ids and their measured values.

## 6. Film grammar, in one paragraph

18-20 s, 1080x1920, 30 fps, six beats of 2-3.5 s, hard cuts, one set per film, photo in
the top 60.2%, flat band rgb(10,14,24) below, gold rule rgb(204,178,93) at y=1215 with
90 px margins, Arabic headline in Cairo Bold at 78 px cap height (shrinking to fit 900 px
width, never below 52), English subline in Poppins Medium at 34 px, rgb(214,194,111).
Loudness about -14 LUFS integrated, true peak at or under -1.0 dBTP: -14 is the observed point where YouTube turns loud audio down, not a published target, because YouTube publishes no loudness figure (support.google.com/youtube/answer/16619284). The earlier "-15.5 to -16 LUFS" line had no population behind it and is gone; the only measurement this lane has is -14.8 LUFS on the first lane-2 film, inside the -14 aim. Full numbers and the reference frame
comparison: `references/closa-grammar.md`.

## 7. Pipeline

```
spec.json  ->  make_film.py  ->  mp4 + gate verdict
```

- `/downloads/line/make_film.py` — voice-over in, beat grid out, render, mux, gate.
- `/downloads/line/render.py` — frames to the grammar above.
- `/downloads/line/compose.py` — one still + one line pair to a finished frame.
- `/downloads/line/gate.py` and `/downloads/line/audit.py` — the checks.
- Library thresholds: `references/gate-rules.json` (copy of rules-11fda515.json),
  content sha256 `080f4c5e...`.
- Copy rules: `references/copy-and-script.md`. Motion vocabulary: `references/motion.md`.

A new film is: six lines of copy, six stills from this file's scene table, one Aoede
voice-over, then one command.

## 8. Evidence tags, and the voice check

**Every rule in this lane says where it came from.** One of three marks on the rule itself:
`[مصدر]` a named source with a link and the read date, `[ممارسة]` a working rule measured on this channel
or set by the owner, `[فرضية]` a guess that is never quoted to him as fact and never becomes a gate
threshold. A rule with no mark is not ready. Ported from `Roushdy-Hegazy/animation-studio` (MIT, forked
13 Dec 2026) and the same rule as `shorts-studio`'s `skills/studio-standard/references/evidence-tags.md`.

Two consequences for this lane:
1. `references/gate-rules.json` is generated, and it carries no evidence field yet. Its own generator
   (`skills/build_rules.py` in the source repo) is not in this repo, and its `library` entries point at
   `/downloads/studio/skills/...` paths that do not exist here, so the file cannot be regenerated from
   this repo as it stands. Until it can, the marks live in the skills and not in the gate.
2. A number from `closa-grammar.md` is `[ممارسة]`: it was measured on dfovKwC4znM and on this channel's
   own films. A number from another channel's survey is not, and does not enter the grammar.

**The voice check** is in `references/narration-and-casting.md`: how a flat read is measured, why this
lane keeps one voice where a kids lane would demand two, and which of those thresholds are still
`[فرضية]` here.

## Emotional voice storytelling (2026-12-14, mandatory)
`references/emotional-voice-storytelling.md` — the voice reacts with
feeling while telling the story: emotion-arc mapping per beat,
character-emotion description while speaking (inner state, body, breath,
pace, pitch, volume, pauses, emphasis), a voice-direction sheet per film,
brain-immersion mechanics and 7/7 QC. Load it before writing or recording
any Lamis line; declare lane, emotion arc (one peak, real contrast), sheet
and peak emotion in the film plan. Egyptian Arabic delivery keeps the
dialect honest: pause and breath carry what adjectives would fake.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](skills/bounded-hill-climbing/SKILL.md). Apply them to **lamis** — "Build the Closa character Lamis: her locked identity, wardrobe, the ten action scenes that hold attention, the camera and motion per action, and the channel voice. Load before generating any Closa still, film or prompt
- **Candidates:** generate diverse art/visual candidates differing by silhouette, composition, palette, lighting, camera, pose, and motion language; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** beauty/appeal 25, story clarity 25, character consistency 20, motion readability 15, production feasibility 15.
- **Hard gates:** no crude placeholder as final; character/style locks preserved; anatomy/hands/text checked; safe zones respected.
- **Evidence:** contact sheet, character/style lock comparison, motion strip, mobile-size review, blind pairwise; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** judge art inside the timed sequence with voice, captions, and platform UI; then run the repo final-whole climb before ship/publish.
- **Ledger:** record candidate, lever, evidence, score, gates, cost, keep/revert/beam decision, and next hypothesis in the repo hill-climb ledger.
- **Viral Front Gate:** before production, this skill inherits Stage 0 seed/persona, demand, one promise, packaging/opening, retention, share/save, emotion, and score/gate; no script/render before pass or logged owner override.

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

# closa-shorts-line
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

<!-- virality-analyzer-gates:v1 -->
## Virality Analyzer gates — BEFORE advice + AFTER final test (owner order 2026-12-19)

Every video in this repo passes the measuring instrument twice. Analyzer:
https://github.com/moaazroushdy/virality-analyzer-pipeline (embedded copy in
viral-video-system `tools/virality-analyzer/`). This adds measurement; it
never lowers any existing rule/gate in this repo — stricter rule wins.

### BEFORE production (Stage 0 / packaging / script lock — advice loop)
Once title + thumbnail concept + script/plan exist, BEFORE render or
generation spend:
```bash
python3 -m virality analyze --script script.txt --title "<title>" \
  --thumb-text "<=4 words>" --platform shorts --out <package>/before/
```
Apply ranked fixes one lever at a time (bounded hill-climbing: micro
3 candidates/1+1 rounds, standard beam 3, max 2 rounds/stage), re-score
each lever, keep only gains above noise (~3 pts). Target >=75; 60-74 fix
loop; <60 redesign premise/packaging before spending. Record BEFORE score
+ levers changed in the plan/brief.

### AFTER production (final gate before publish — test)
On the final mp4 with real title/thumbnail/transcript:
```bash
python3 -m virality analyze final.mp4 --title "<title>" \
  --thumbnail thumb.png --thumb-text "<hook>" --transcript captions.srt \
  --platform shorts --out <package>/after/
```
Exit code = gate: >=75 publish-eligible; 60-74 fix the ONE named lever,
re-score once (max 3 final-whole rounds); <60 reject/rework; garbled
Arabic veto at any score. Save report.md/json + contact sheet beside the
video package. No publish without an AFTER report or a recorded owner
override. After publishing, log predicted vs real (48h/7d) in the
viral-video-system calibration log; weights change only above the
500-view sample floor.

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

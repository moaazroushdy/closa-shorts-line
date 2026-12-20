# keyword-trends: what people are actually typing today

Answers one question, with sources: **which search phrases carry demand for this channel right now, and which of them should the next film be built on.** It feeds two places, in this order: the choice of topic out of the source material, then the wording of the title, the hook and the caption.

It never invents a number. Every figure in its output carries the source it came from, what that source measures, and the time it was read. A source that cannot be read is written down as not measured, with the reason. There is no estimate in this file and none in its output.

## The four sources, and what each one is worth

| id | what it reads | what it measures | what it does not measure |
|---|---|---|---|
| `youtube_autocomplete` | `suggestqueries.google.com/complete/search?client=chrome&ds=yt` per seed, `hl=ar&gl=EG` and `hl=en&gl=US` | the exact phrases Google's YouTube search box offers, in Google's own order, with Google's `suggestrelevance` score for each | how many times anything was searched. There is no volume in this source |
| `trends_explore_youtube` | Google Trends, YouTube Search property (`gprop=youtube`), geo, `now 7-d` | relative interest 0-100 inside the compared set, plus the related and rising queries Google returns | absolute counts. 100 means "the busiest term in this comparison", not a number of searches |
| `trends_rss` | `trends.google.com/trending/rss?geo=<country>` | Google's own daily trending searches per country, with Google's **approximate** traffic bucket (`2000+`) | an exact count, and anything YouTube-specific: this is general Search |
| `studio_research` | YouTube Studio > Research, on the channel owner's signed-in session | the outlier videos in and around the channel's niche for a query: channel, subscribers, views, age, as Studio shows them | how many people search the term. This view ranks existing videos |

Two of these a script can read (`youtube_autocomplete`, `trends_rss`). One is usually reachable but rate-limits a server (`trends_explore_youtube`, HTTP 429). One needs his session and has to be read in the cloud browser (`studio_research`). The script reports exactly which of those happened.

## Run it

**1. Pull what the script can read.**

```bash
python3 pull.py --seeds seeds.json --niche niche.json --geo EG --geo SA \
  --explore-max 8 --out signals/keywords/$(date +%F).json
```

**2. Read the two sources that need a browser, and write them down.**

- Google Trends, YouTube Search property, his geo, past 7 days: `trends.google.com/trends/explore?date=now%207-d&geo=EG&gprop=youtube`. Read the relative interest and the related/rising queries for the five in-niche terms that matter. If the API in step 1 came back `rate_limited`, this is the only way to get the numbers at all.
- YouTube Studio > Research, on his channel, searched for the strongest term: `studio.youtube.com/channel/<channel-id>/analytics/hub_research?search_query=<term>`. Record the outlier videos with their views and age.

Write both into a supplement file, each with its own `source_url`, `read_at` and `measures`. `supplement-2026-12-16.json` beside this file is a complete worked example, and `seeds.example.json` shows the seed-file format for a lane that has no seeds of its own yet.

**3. Re-run with the supplement, and that file is the record.**

```bash
python3 pull.py --seeds seeds.json --niche niche.json --geo EG \
  --supplement supplement-<date>.json --out signals/keywords/<date>.json
```

No network package and no third-party dependency: `pull.py` is standard library only.

## The output file

`signals/keywords/YYYY-MM-DD.json`. The dated file is the source of truth; `latest.json` is a convenience copy and a stale copy is not evidence. Every keyword row carries:

- `rank` and `rank_basis`: the ordinal position and the exact inputs that produced it;
- `autocomplete`: which seed produced it, in which language and country, with Google's score;
- `trends`: mean and peak relative interest, the geo, the window, and `source_url` + `read_at` when it was read in the browser;
- `related` / `rising`: what Google Trends returned alongside it;
- `in_niche` with `niche_terms` or `off_niche_terms`: whether it belongs to this channel's territory, and why.

## How a keyword becomes a topic

A topic is chosen in this order, and the brief has to show the work:

1. **In the niche.** Take the top `in_niche` terms only. A high-demand term that the niche filter excluded (on Closa, "البيع على امازون") is demand for a different channel, and choosing it is how a sales channel turns into an Amazon channel.
2. **Carried by a measured source.** A term is usable when at least one source measured it: it appeared in autocomplete, or it has relative interest, or Studio showed outliers for it. A phrase invented because it sounds like what people would search is not a candidate.
3. **Supported by a second source where possible.** The strongest candidates show up twice: typed in autocomplete *and* present in Trends related queries, or backed by outlier videos in the niche. Say which sources agree.
4. **Fits the lesson.** The keyword chooses the wording and the angle; it does not invent the lesson. If the demand points at a topic the channel has nothing true to say about, the topic is wrong, not the source.
5. **Recorded in the brief.** The brief carries a `## Demand` block naming the keyword, the source id, the value, and the `read_at`. A brief whose topic has no Demand block is a draft, and nothing downstream starts from a draft.

## How it enters the film

- **Title:** uses the keyword **exactly as autocomplete spells it**. Autocomplete is the one place that shows the spelling people type, so "ازاي ابيع" and "إزاي أبيع" are not interchangeable; use the measured spelling, and if the title needs a different spelling, say why in the brief.
- **Hook line:** the first line answers the question the keyword asks. If the keyword is "اعتراضات العملاء وكيفية الرد عليها", the hook is about one specific objection, not about sales in general.
- **Caption:** the same phrase, kept inside the 42-character caption limit. If it does not fit, shorten it; do not swap it for a synonym nobody typed.
- **Related queries** are the raw material for the second and third films on a topic: they are phrases Google says sit next to this one, so a series can be planned from one measured term instead of one guess per episode.

## What this cannot measure, and what to do instead

- **Absolute search volume for any keyword.** No free source returns it, and the paid ones are not connected. Do not write "X searches a month" from this skill. Write the relative position and the source.
- **YouTube-specific counts per phrase.** Google Trends' YouTube property gives a relative index; YouTube Studio gives video performance. Neither is a search count.
- **Studio's "searches across YouTube" volume table**, when the channel is too small for Studio to show it. On Closa today the Research tab returned the outlier view, not a volume table. If the volume view is what you need, check whether Studio shows it before quoting anything.
- **Anything behind a paywall** (Keyword Planner, Ahrefs, Semrush, vidIQ). Not connected, not to be approximated.
- **A term's absence.** Autocomplete only offers what Google chooses to offer; a missing term proves nothing.

## When a source fails

| symptom | what it means | what to do |
|---|---|---|
| `trends_explore_youtube: rate_limited` (429) | Google throttled the server that asked | read Trends in the cloud browser, pass it in with `--supplement`, and leave the API source marked rate-limited |
| `youtube_autocomplete: failed` | the suggest endpoint refused or returned non-JSON | retry once later in the day; do not hand-write suggestions |
| `studio_research: not_measured` | no signed-in session on the channel | read it in the cloud browser on a config signed in to his channel, or report it unmeasured |
| every source unmeasured | there is no demand data today | say so. An episode can still be made on a source-grounded topic, but the brief says the demand was not measured rather than filling the gap |

## The one rule

A number that cannot be measured is reported as not measured. Never as an estimate, never as "roughly", never as a volume borrowed from a blog.

<!-- bounded-hill-climbing:v1 -->
## Bounded Hill-Climb Contract

Core mechanics: [skills/bounded-hill-climbing/SKILL.md](../skills/bounded-hill-climbing/SKILL.md). Apply them to **keyword-trends: what people are actually typing today** — keyword-trends: what people are actually typing today
- **Candidates:** generate diverse audience/angle candidates differing by seed viewer, demand evidence, promise, format, and distribution surface; screen cheaply before expensive production/judging.
- **Objective (frozen before scoring):** seed fit 30, demand evidence 25, promise clarity 20, repeatability 15, measurement quality 10.
- **Hard gates:** exact seed declared; no borrowed/poisoned audience; no invented platform thresholds; calibrated claims only.
- **Evidence:** demand/reference evidence, seed sheet, packaging silent test, outcome ledger with minimum evidence; proposer and judge stay separate where feasible, with blind randomised pairwise finalists for subjective choices.
- **Budget:** micro = 3 candidates, beam 2, 1 refinement + 1 final round; standard = 5–8 screened to beam 3, max 2 refinement rounds here + max 3 final-whole rounds; deep only by explicit owner order with a written cap.
- **Refinement:** keep a diverse beam/Pareto set, change one lever at a time (declare coupled surfaces), accept only improvement above evaluator noise with no hard-gate/guardrail regression, and revert losers.
- **Stop:** target reached, 2 no-keep rounds, marginal gain inside noise/below threshold, evaluator disagreement dominates, or time/cost/render cap reached; one bounded bold jump only if budget remains.
- **Final whole:** compare outcomes by seed/format batch, not one noisy post; then run the repo final-whole climb before ship/publish.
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

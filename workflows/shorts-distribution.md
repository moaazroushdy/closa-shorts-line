# How Shorts distribution actually works, and the twelve rules we apply

Source: research read 11 Dec 2026. Every rule carries a strength label and a source.
Rules labelled platform documentation or measured sample may shape the film and the
record. Folklore is written down so nobody re-invents it, and it never enters the gate.

## What is established

- Shorts are ranked per viewer on how the film performs when it is offered to that
  viewer: the share who chose to view, average view duration, average percentage viewed,
  likes and post-watch surveys. (platform documentation,
  https://support.google.com/youtube/answer/11914225)
- A seed audience is real: the system finds a set of people likely to enjoy it, and
  traffic grows or tapers from there. (staff statement, TechCrunch 25 Aug 2023,
  https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- There is no separate warm-up, test-audience or viral-push stage with its own trigger.
  (staff statement, r/NewTubers 3 Jul 2026)
- Since 31 March 2025 every start or replay counts as a view; the old metric survives as
  **Engaged views**, which is what monetisation uses. (platform documentation,
  https://support.google.com/youtube/answer/10059070)
- The first seconds dominate the rest of the watch: in 90,000 Spotlight videos the
  probability of watching past 5 s correlated 0.926 with normalised average watch
  percentage. (measured sample, https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/07122.pdf)
- No specific hook word predicted performance across 4,983 TikTok hooks; sentiment
  profiles did differ for views. (measured sample, weak,
  https://mmi.sumdu.edu.ua/wp-content/uploads/2025/12/04_A876-2025-Ludovit-et-al.pdf)
- Simple frames, a central key element held uninterrupted for at least one second, and
  cuts rather than clutter, raised attention in 2,520 eye-tracked ad viewings. (lab study,
  https://link.springer.com/article/10.1007/s11747-025-01137-x)
- Publish time is not a documented growth lever, and three independent samples put the
  effect at a few percent either way. (platform documentation + measured samples,
  https://support.google.com/youtube/answer/16533387, https://getanyapi.com/blog/best-time-to-post-on-youtube-shorts)
- Shorts now take a custom 9:16 thumbnail, recommended 2160x3840. The feed autoplays, so
  the thumbnail is not the click there. (platform documentation,
  https://support.google.com/youtube/answer/72431)

## The twelve rules

1. **Report engaged views and viewed-vs-swiped-away, never raw views.** Record only.
   Measure: both numbers plus the date, because the view definition changed in March 2025
   and again in August 2026. (platform documentation)
2. **Judge every film against our own median, not our best film.** Record only.
   Measure: engaged views divided by the channel median for the format. (measured sample)
3. **Put the hook in the frame, not the title.** The first 1.5 s carry the promise in
   three channels at once: spoken line, burned caption, visible motion. Measure:
   viewed-vs-swiped-away against the median; first caption inside 0.5 s and first motion
   inside 0.35 s stay as they are. (platform documentation + measured sample)
4. **Hook on emotion or an open question, not on clever wording.** Rewrite the first line
   only. Measure: two hooks on the same body across two films, compared on
   viewed-vs-swiped-away. (measured sample, weak)
5. **Keep frames simple, hold the key element central and uninterrupted for a full
   second, cut rather than crowd.** Shot design and the caption plate. Measure: retention
   curve from Studio plus our frame-delta floor. (lab study)
6. **No gate may assume a warm-up, a test audience or a viral push.** Nothing to measure:
   the platform says there is no such test. (staff statement)
7. **Set a 9:16 custom thumbnail once, at publish.** Upload step only. Measure: that it is
   set. (platform documentation)
8. **Titles at 40 characters or fewer, front-loaded, searchable term first.** Title
   writing only. Measure: share of views from YouTube search. (platform documentation)
9. **The publish slot is routine, not a lever.** Measure: after about twenty films,
   compare outlier rate across slots; make no claim before that. (platform documentation +
   measured sample)
10. **Cadence is a volume decision.** Measure: engaged views per week against films
    published, expecting each film to do slightly worse per doubling. (measured sample)
11. **One first comment that asks a real question; never counted as distribution.**
    Measure: comment rate tracked beside engaged views. (platform documentation: comments
    are a viewer-side personalisation signal, not a documented content-performance input)
12. **Run YouTube's own "Get feedback" analysis when the upload flow offers it.** An
    outside check on hook and pacing. Measure: agreement or disagreement with our gate,
    logged per film. (platform documentation)

## Kept out of the gate, on purpose

A three-stage algorithm with named triggers; "the first 1.5 seconds" presented as
measured; lists of psychological scroll-stoppers with effect sizes; an interrupt cadence
in seconds; comments, shares or replays as levers we can engineer; "thumbnails decide the
click in the feed"; best-time-to-post tables, including our own earlier 4/8/10 PM choice;
"post more to train the algorithm"; "delete and repost to revive". None of these has a
checkable source, and a rule we cannot act on in the edit is not a rule.

## The Check step this defines

When a film has 24-48 hours of data, record: engaged views, viewed-vs-swiped-away,
average view duration, average percentage viewed, and the date. Compare against the
channel median for the format, not against the best film. One rule changes per cycle, and
a rule that loses its numbers is deleted with its numbers kept.

## Open gap

Which hook mechanics actually appear in the highest-performing Shorts in the Arabic sales
and business niche is not established. Settling it needs a hand-coded sample of about
fifty Shorts, first three seconds each, with view counts from the same date.

## Second playbook, folded 11 Dec 2026

Folded from the owner's second playbook as relayed: measurable and consistent items go in,
folklore stays out with a note. This pass worked from the relayed list, not the raw file.

**Already ours, marked satisfied rather than re-added:** frame 1 is the feed thumbnail
(the lane opens mid-action); but/therefore scripting (each beat turns on the previous one);
a visual reset every 2.5 s; protecting the last two seconds and the loop bridge; a pinned
comment prompt written before publish; titles under 40 characters.

**Adopted, new:**
1. **Never delete and re-upload a flop.** Wait 48-72 hours first: a Short can catch a
   second wave, and reposting is a spam risk. (staff statement, TechCrunch 25 Aug 2023)
2. **When a film breaks out, build three to five structural spin-offs while that audience
   cluster is active.** Spin-off = same structure, new idea, one Lego brick changed.
   Measure: engaged views per spin-off against the channel median. (measured sample,
   upload-frequency study)
3. **The custom 9:16 cover wins the channel grid and search, not the swipe feed.** The feed
   autoplays. Set one every time; never argue that it decides the swipe. (platform
   documentation, https://support.google.com/youtube/answer/72431)
4. **The Related-video bridge: point a Short at a longer film** where one exists, because
   the Short's job is discovery and the long film's job is watch time. (platform
   documentation, related video in the Shorts player)

**Folklore, kept out of the gate:** "30% swipe away in two seconds"; "75% stayed to
watch"; "31% of comments per view". No checkable source, so they are notes, not numbers.

**Cadence conflict, left open:** the playbook says three a day hurts the channel; the
owner's standing instruction is three a day. Nothing here changes cadence. That is his
call, not the skill's.

**Pre-publish checklist gains one item:** write the pinned comment prompt before publish,
in the voice of the two comments already on the live film: one real question a viewer can
answer in a line, no link, no pitch.

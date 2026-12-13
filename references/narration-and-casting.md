# Narration and casting

The voice layer for this lane. `SKILL.md` section 5 fixes the channel voice (Aoede, Egyptian Arabic,
warm, unhurried). This file is about the thing that actually fails: a narrator who reads every line the
same way, and the fact that nobody can prove it without measuring.

## 1. What this lane needs, and what it does not

It does not need a second voice. The kids lane this was ported from requires two voices minimum, because
a child has to tell who is speaking. This lane has one locked narrator and one character, and the single
voice is the brand. Importing a two-voice rule here would break the channel. [ممارسة]

What it does need is a measured difference between lines, so a flat read is caught before upload instead
of after.

## 2. The measurement

Run on the rendered audio, with the line list (speaker, start, end) beside it:

| Check | Rule | What a failure means |
| --- | --- | --- |
| Pitch movement inside a line | A line whose F0 deviates less than 1.5 semitones is flat. | The read is monotone: the words are right and the meaning is not there. |
| Difference between speakers | Median F0 of two speakers closer than 2 semitones reads as one person. | Only applies on a bilingual or guest film; the house films have one voice. |
| Emotion per line | Every line carries an emotion and an energy 1-5. At least 3 distinct emotions and an energy range of at least 2 across the film. | A single emotional register for 40 s is the flat narrator in a different costume. |
| Repeated delivery | No three consecutive lines with the same speaker, emotion and energy. | The pattern the ear hears as reading. |

The pitch measure is autocorrelation on the voiced stretches. It is a screen, not a verdict: the ear
still decides, and a line that measures fine and sounds bored is bored. [ممارسة]

## 3. Where the numbers come from, and what they are not

The 1.5-semitone and 2-semitone figures were set as working thresholds in a children's animation studio
and carried here because nothing better exists. They were not measured on this channel, on Arabic speech,
or on the Aoede voice. They are [فرضية] at this size of the job: use them as a tripwire, not as a gate.
The first film that fails one gets listened to before anything is re-recorded.

## 4. What the research does support

| Source | What it lets us say | Mark |
| --- | --- | --- |
| Fernald 1985, *Four-month-old infants prefer to listen to motherese*, Infant Behavior and Development. https://doi.org/10.1016/s0163-6383(85)80005-9 | Infants prefer speech with a higher pitch and wider variation. | [مصدر] |
| Cooper & Aslin 1990, Child Development 61(5). https://academic.oup.com/chidev/article-abstract/61/5/1584/8293748 | The preference is present in the first month. | [مصدر] |

Neither of these is evidence about a sales film for adults. They establish that pitch variation carries
meaning for a listener; they do not set a target for this channel. Background, never a rule.
[مصدر محدود]

## 5. What the lane already does better than this file

- Dead air is measured, not judged. `SKILL.md` section 5: no gap between phrases past 0.14 s. That is a
  stricter and more useful rule than anything in the source skill, and it stays the owner.
- The three-layer mix (voice, bed about 19 dB under, punctuation about 6 dB under) is this lane's own
  measured grammar in `closa-grammar.md`. Nothing here replaces it.
- The spoken line and the on-screen line are word for word identical, and the lines are approved before
  they are spoken. This file's checks assume that discipline.

## Origin

Adapted from `Roushdy-Hegazy/animation-studio` (MIT, forked 13 Dec 2026)
`07-voice-and-sound/skills/voice-casting-and-narration/`. Its two-voice minimum, its 3-6 / 6-10 age bands
and its narrator-for-children guidance were not carried over: they belong to a kids channel and would
contradict this lane's single locked voice. What was carried is the flat-read measurement and the
line-level emotion requirement.

# Validation — test prompts, fidelity method, install notes

## 3 test prompts (run after installing the skill + one style package)

1. **Idea only (Arabic):**
   «استخدم سكيل motion-graphics-style-clone مع حزمة ستايل <reference-slug>.
   الفكرة: ليه العميل بيقول غالي وهو قصده حاجة تانية؟ اعمل سكربت 40 ثانية
   بمصري بنفس بنية الستايل ووريني جدول المشاهد قبل الرندر.»
   Pass: script in the style's hook/body/CTA pattern + scene-plan table with
   template per scene; asks only missing minimum questions.

2. **Script given (English):**
   "Use motion-graphics-style-clone with style package <reference-slug>.
   Script: [paste 120-150 words]. Split into scenes mapped to templates,
   build the timeline with the motion-spec numbers verbatim, render
   1080x1920, and report the QA checklist line by line."
   Pass: palette/font/easing match the forensic report; proof frames shown;
   QA lines each measured, flaws declared.

3. **Voiceover given (Arabic audio):**
   «ده تعليق صوتي مصري 45 ثانية. فرّغه بتوقيتات كلمة-كلمة، وابنِ التايملاين
   عليه بحيث كل دخلة بصرية تقع على كلمتها، كابشنز 2-3 كلمات RTL، وSFX لكل
   انتقال أو صمت معلن بسبب.»
   Pass: word-level sync +/-80ms, Arabic shaping intact, SFX ledger complete,
   -14 LUFS / peak <= -1.5 dBTP reported from measurement.

## Fidelity score method (0-100%, self-assessment per clone)

Score side-by-side against the reference on matched beats:
palette match 15, typography 15, layout/safe zones 10, motion numbers
(duration/easing/stagger/overshoot) 25, transitions/camera 10, audio
(BPM/SFX/ducking/loudness) 10, story rhythm (scene lengths, hook, CTA) 15.
Report the score with the per-axis table; >=85 = publishable clone,
70-84 = declared deviations, <70 = re-measure, do not ship as a clone.

## What cannot be perfectly cloned + closest workaround

| Limit | Workaround |
|---|---|
| Exact proprietary font | Metric-matched Google Fonts alternative; match cap-height %H and weight, overlay-test |
| Copyrighted character/logo/music | Original equivalent with same construction rules / CC0 or generated bed at same BPM+mood |
| Hand-drawn frame-by-frame quirks | Fit easing/stagger numerically; add 1-2px boil/jitter if measured in reference |
| AI-generated reference artefacts (morphing hands/text) | Do not reproduce defects; typeset text, use clean assets |
| Unknown off-screen timeline (masked layers) | Label uncertain + hypothesis; verify by denser frame sampling |
| Platform compression differences | Judge fidelity on the master file, not the platform stream |

## Installation notes

- **Claude (skill upload):** zip the `motion-graphics-style-clone/` folder
  (SKILL.md at zip root of the folder) and upload as a skill; keep the zip
  lean (no rendered videos inside; scripts/references only, well under
  typical size limits).
- **Google Antigravity:** copy the folder into the workspace skills
  directory (e.g. `.agent/skills/motion-graphics-style-clone/`) so SKILL.md
  frontmatter is discoverable; references/scripts travel with it.
- **Gemini:** paste SKILL.md + the needed references/*.md as context (no
  native skill folders); attach the forensic report of the target style.
  Context limits: paste motion-spec + scene-templates only when producing,
  style-guide + forensic template only when analysing.
- **This house (Muse):** canonical at
  `~/workspace/custom-skills/motion-graphics-style-clone/`, routed in
  `~/AGENTS.md`, mirrored into every motion/video repo under
  `skills/motion-graphics-style-clone/` (or `docs/` where `skills/` is
  generated). Local copy wins on conflict; re-mirror after edits.

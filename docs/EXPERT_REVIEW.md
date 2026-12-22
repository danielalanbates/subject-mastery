# Expert review, 2026-10-27

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

## 2026-12-21 to 2026-12-22: Upper-Division verified cohort (21 subjects, 630 lessons)

Every lesson in the `m81-upper-division` node of 21 subjects was read in full, checked for factual,
mathematical, numeric, conceptual, coherence, and text-to-speech accuracy, and then verified by an independent
skeptical reviewer sub-agent that checked every proposed edit against the source lesson and audited all 30
lessons for missed defects. Accepted and extra edits were applied deterministically with
`tools/apply_review.py` and recorded under `expert_review` in each subject's `provenance.json`. The first
12 flagship subjects (`360` lessons) are narrated in Hadley and published in `v0.15.0`; the remaining 9
verified subjects stay `"planned"` until narrated in `v0.16.0`.

| Subject (Upper-Division) | Lessons | Proposed | Rejected | Corrected by verifier | Extra found by verifier | Applied |
|---|---:|---:|---:|---:|---:|---:|
| Economics | 30 | 27 | 0 | 2 | 11 | 38 |
| Biology | 30 | 29 | 1 | 4 | 11 | 39 |
| Mathematics | 30 | 23 | 0 | 3 | 15 | 38 |
| Computer Science | 30 | 24 | 0 | 3 | 11 | 35 |
| Physics | 30 | 38 | 2 | 2 | 10 | 46 |
| Chemistry | 30 | 43 | 0 | 1 | 9 | 52 |
| World History | 30 | 18 | 0 | 2 | 9 | 27 |
| Psychology | 30 | 27 | 0 | 2 | 8 | 35 |
| Calculus | 30 | 22 | 0 | 1 | 11 | 33 |
| Statistics | 30 | 17 | 0 | 0 | 7 | 24 |
| Artificial Intelligence | 30 | 29 | 0 | 1 | 12 | 41 |
| Astronomy | 30 | 45 | 0 | 5 | 16 | 61 |
| Logic | 30 | 33 | 0 | 7 | 10 | 43 |
| US History | 30 | 31 | 0 | 1 | 13 | 44 |
| Anatomy & Physiology | 30 | 32 | 0 | 3 | 12 | 44 |
| Political Science | 30 | 14 | 0 | 2 | 6 | 20 |
| Law Basics | 30 | 22 | 0 | 1 | 16 | 38 |
| Geology | 30 | 15 | 0 | 0 | 12 | 27 |
| Environmental Science | 30 | 11 | 0 | 0 | 17 | 28 |
| Philosophy | 30 | 61 | 0 | 2 | 12 | 73 |
| Medicine Basics | 30 | 48 | 0 | 2 | 6 | 54 |
| **All** | **630** | **609** | **3** | **44** | **234** | **840** |

`statistics/m81-upper-division/m01-probability-theory-and-distributions/l01-joint-and-conditional-distributions`
was expanded from 592 to ~785 words so every lesson meets the minimum spoken length, and
`law-basics/m81-upper-division/m01-administrative-and-regulatory-law/l03-agency-adjudication-and-enforcement`
was tightened from 1,016 to ~810 prose words so every lesson stays under the 940-word limit. Full review journals
are stored in the build logs (`review-<subject>-ud.jsonl`). Unreviewed `m81-upper-division` nodes and all
`m91-masters-level` nodes remain `"planned"` until they pass the same independent read and narration pipeline.

## 2026-12-18 to 2026-12-21: the last six subjects, written out and strong-read in the cloud

Missing lessons were written first by Claude sub-agents (World Religions 3, Christian Apologetics 22,
Engineering Basics 25, Electronics 25). Then each subject had one full read by a Claude reviewer sub-agent
and an independent Claude verifier, the same method as the five above; the lessons written in this pass got
the same scrutiny and are marked `review_verdict: pass` in `provenance.json` once verified. No proposed edit
was rejected in these six; the verifiers corrected the wording of a few and added their own.

| Subject | Lessons | Written in this pass | Proposed | Extra found by verifier | Applied (main categories) |
|---|---:|---:|---:|---:|---|
| Koine Greek | 60 | 0 | 124 | 1 | 125 (87 speech, 19 factual, 10 coherence, 7 clarity) |
| Biblical Hebrew | 62 | 0 | 127 | 7 | 134 (90 speech, 24 factual, 8 clarity, 5 coherence); fixes the two pages that failed the audio check |
| World Religions | 55 | 3 | 73 | 5 | 78 (51 factual, 10 coherence, 5 speech, 4 clarity) |
| Christian Apologetics | 60 | 22 | 65 | 1 | 66 (37 factual, 9 coherence, 7 clarity, 7 speech) |
| Engineering Basics | 60 | 25 | 43 | 3 | 46 (14 clarity, 12 factual, 8 speech, 5 numeric); a layer-of-protection risk figure was off tenfold |
| Electronics | 60 | 25 | 30 | 5 | 35 (14 factual, 6 numeric, 6 clarity, 3 coherence); impedance arithmetic and safety wording |

Quotations of the Bible were checked with `pipeline/check_quotes.py` against KJV, WEB and ASV texts rebuilt
from the eBible corpus on Hugging Face (ebible.org itself was not reachable from the cloud workspace).

Left for a later pass (noted by the verifiers, not edited):

- Koine Greek: the perfect tense and the mi-verbs are never taught; the genitive absolute appears early.
  Respellings for the voice are in `RESPELL_SUBJECT` (docs/VOICE.md); Greek-dense pages may need a manual listen.
- Biblical Hebrew: transliteration spellings vary between lessons; if a page fails the audio check, add a
  subject respelling rather than editing the lesson.
- Christian Apologetics: Habermas has no first name; `m09/l01` says Aquinas "added" the theological virtues;
  `m04/l02` dates Paul's letters "50 and 65".
- World Religions: possible additions (the Shia list of obligations, the potlatch ban, Reform Judaism's
  return to ritual).
- Engineering Basics: older lessons capitalise unit names and many open the same way ("Imagine standing...").
- Electronics: `m04/l03` to `l05` repeat the car and flywheel analogy; generic mains disclaimers remain in m03
  and m07.

## 2026-12-18: v0.13.0 candidates, strong read redone in the cloud

The 2026-12-17 corrections to these five subjects were made on the Mac and never committed, so the read was
done again from the 2026-12-16 text, in a cloud workspace. Each subject had one full read by a Claude Opus 5.5
reviewer sub-agent, then an independent Claude Opus 5.5 verifier that checked every proposed edit against
the lesson and added any it found itself. `tools/apply_review.py` applied the accepted edits and recorded
`expert_review` in each `provenance.json`.

| Subject | Lessons | Proposed | Rejected | Extra found by verifier | Applied |
|---|---:|---:|---:|---:|---:|
| Ancient Civilizations | 60 | 29 | 3 | 2 | 28 in 23 lessons (18 factual, 4 coherence, 4 speech, 2 clarity) |
| Ethics | 60 | 22 | 2 | 2 | 22 in 20 lessons (12 factual, 3 quotation, 3 coherence, 2 clarity, 2 speech) |
| Literature | 60 | 22 | 0 | 1 | 23 in 21 lessons (13 factual, 3 quotation, 3 coherence, 2 clarity, 1 numeric, 1 speech) |
| Music Theory | 59 | 32 | 3 | 0 | 29 in 24 lessons (12 factual, 7 speech, 5 clarity, 4 coherence, 1 numeric) |
| Latin | 60 | 60 | 2 | 2 | 60 in 36 lessons (29 speech, 17 factual, 8 clarity, 6 coherence), plus one hand fix to `m08/l03` |

Left for a later pass (noted by the verifiers, not edited):

- Ancient Civilizations: Chinese names may need respellings in the speech normaliser; the Athenian assembly
  figures describe the 4th century BC.
- Ethics: Greek terms may need entries in the respelling table.
- Literature: `m10/l05` is thin and would benefit from a fuller rewrite.
- Music Theory: a lone note letter "A" can be read as "uh"; listen, and add a normaliser rule if needed.
- Latin: `m08/l04` and `m08/l05` use the subjunctive before module 10 teaches it; "us, a, um" in `m09/l01`
  and the hyphenated endings in `m05/l01` should be checked by ear.

## 2026-12-14: free-model review is not enough to publish from

| Subject | Reviewer | Lessons | Corrections applied |
|---|---|---:|---:|
| Logic | Claude Sonnet 5.5 sub-agent, full read | 60 | 126 in 50 lessons (70 logic, 23 speech, 18 coherence, 13 factual, 2 numeric) |
| Political Science | Claude Sonnet 5.5 sub-agent, full read | 57 | 204 in 54 lessons (115 factual, 47 balance, 27 logic, 11 coherence, 3 dated, 1 numeric) |
| Art History | Claude Sonnet 5.5 sub-agent, full read | 59 | 210 in 58 lessons (119 factual, 54 contested, 21 coherence, 10 logic, 6 speech) |
| Rhetoric and Writing | same | 59 | 90 in 39 lessons |
| Artificial Intelligence | same | 60 | 82 in 41 lessons |
| Geology | same (after a weak Gemini pass that found 7 in 40 lessons) | 60 | 75 in 41 lessons |
| Environmental Science | same | 60 | 91 in 41 lessons |
| Medicine Basics | same | 59 | 95 in 43 lessons (22 about safety) |
| Nutrition | same | 60 | 104 in 48 lessons |
| Public Health | same | 60 | 80 in 46 lessons (28 factual, 12 balance, 11 numeric, 10 logic, 7 dated) |
| Sociology | same | 61 | 111 in 49 lessons (60 balance, 28 factual) |
| Law Basics | same | 60 | 141 in 56 lessons (81 factual, 16 dated); 2022 to 2026 rulings checked on the web |
| Geography | same | 60 | 36 in 24 lessons |
| Linguistics | same | 59 | 130 in 51 lessons (60 factual, 30 balance) |
| Accounting | same | 60 | 50 in 30 lessons (every worked example recomputed) |
| Finance | same | 60 | 94 in 42 lessons |
| Business Management | same | 61 | 68 in 36 lessons |

The Logic drafts had already passed the writer's own AI review, yet they taught a valid argument as invalid,
allowed universal generalization from an existential instance, and gave posterior odds wrong by a factor of
about a thousand. The two subjects differ, so the numbers are not a controlled comparison, but treat
`expert_review.py` as a first pass: **before a subject becomes `available`, a strong model (or a person)
reads every lesson.**

## 2026-10-27: the method

Before this review, Mathematics and the five drafted subjects (Chemistry, Computer Science, Psychology, US History, Church History) had only been drafted and checked by small free models. This pass brought them up to the editorial standard of the four pilot subjects, which Claude had read by hand on 2026-10-02. All ten subjects were then narrated and published in v0.2.0.

## Method

| Step | What happened |
|---|---|
| 1. Expert read | One reviewer per subject (Claude Opus 5.5, acting as a senior professor of the field and an audio editor) read every lesson in full, in path order. It checked facts, recomputed every worked example with Python, checked quotations, flagged phrases the John voice misreads (judged against `pipeline/tts.py` normalise()), checked the lesson contract, and checked that each lesson teaches what its title promises without relying on later lessons. It changed no files. It returned exact `old` → `new` replacements, each of which must occur exactly once. |
| 2. Independent verification | A second, skeptical expert re-checked every proposed edit. For factual, numeric, quotation and coherence edits, it accepted an edit only if the original was wrong and the replacement was right. When uncertain it rejected. When the idea was right but the wording was flawed, it accepted the edit with a corrected replacement. It then read the eight most number-heavy lessons that the first reviewer had passed and returned any misses it could verify itself. |
| 3. Deterministic apply | `tools/apply_review.py` applied only accepted and extra edits. It refused any edit whose text no longer occurred exactly once, re-ran the writer's contract checks on every touched lesson, and recorded `expert_review` in each lesson's `provenance.json`. |
| 4. Checks | `pipeline/build.py --check` passed. `pipeline/check_quotes.py` ran on the two Bible subjects: 47 quotations checked, all exact, apart from two straight-quote pairing false positives in one Zwingli lesson, where the actual quotation "This is my body" (KJV, Matthew 26:26) is exact. Narration was re-rendered from the corrected text. |

## Results

| Subject | Lessons | Proposed | Rejected | Corrected by verifier | Extra found by verifier | Applied |
|---|---:|---:|---:|---:|---:|---:|
| Mathematics | 66 | 72 | 0 | 1 | 4 | 76 |
| Chemistry | 63 | 68 | 0 | 8 | 2 | 70 |
| Computer Science | 60 | 61 | 3 | 2 | 0 | 58 |
| Psychology | 68 | 70 | 0 | 3 | 4 | 74 |
| US History | 66 | 75 | 0 | 3 | 1 | 76 |
| Church History | 66 | 82 | 1 | 6 | 7 | 88 |
| **All** | **389** | **428** | **4** | **23** | **18** | **442** |

After v0.2.0 shipped, the same process ran on the new Calculus (59 lessons) and Physics (58 lessons) drafts. It proposed 138 edits and the verifier accepted all of them, corrected 3 replacements and found 9 more problems, so 147 corrections were applied (Calculus 90, Physics 57). They include:
- the Bernoulli pressure arithmetic: 144,000 pascals, not 142,000
- an energy budget whose efficiency figure contradicted the climb it was meant to power
- a claim that doubling kinetic energy doubles molecular speed (it multiplies speed by about 1.41)
- 28 Calculus phrasings where the voice would have read a lone variable "a" as "uh"

These two subjects stay planned until they are narrated.

Applied edits by kind, for the six v0.2.0 subjects: 252 factual, 42 numeric, 14 quotation, 43 text-to-speech, 55 coherence, 35 clarity, 1 contract. No lesson needed a full rewrite.

Representative corrections:

- **Mathematics:**
  - "The square root of eighteen is the square root of nine times the square root of three" now uses root two.
  - A cubic's "turning points" used inputs where the function only rises.
  - A circle check substituted the centre, which can never satisfy the equation.
  - A spoken quadratic formula divided only the first term.
- **Chemistry:**
  - A false claim that standard enthalpies of formation of elements follow periodic trends. Every element in its standard state is zero by definition.
  - A Key idea with Le Chatelier backwards.
  - Calcium oxide given calcium carbonate's atoms.
- **Computer Science:** the four essential freedoms were attributed to the Open Source Initiative. They come from the Free Software Foundation's Free Software Definition.
- **US History:** an unverifiable, probably invented presidential quotation was replaced with a documented one.
- **Church History:** Saladin took Jerusalem in 1187, before the Third Crusade, not during it.

The rejected edits were judgment calls in which the original wording was acceptable. Examples: "trillions of operations" for a quadratic sort of a million items, and a Key ideas list that left out a topic without saying anything wrong.

## 2026-11-29/30: Statistics, Philosophy, Astronomy, Anatomy & Physiology

The same process ran on the four subjects drafted on 2026-11-25 (240 lessons), with Claude Fable 5.2
as both reviewer and independent verifier. It ran two subjects at a time, never more than four agents at once.

| Subject | Lessons | Proposed | Rejected | Corrected by verifier | Extra found by verifier | Applied |
|---|---:|---:|---:|---:|---:|---:|
| Statistics | 60 | 87 | 2 | 1 | 0 | 85 |
| Philosophy | 60 | 64 | 0 | 1 | 0 | 64 |
| Astronomy | 60 | 75 | 0 | 2 | 1 | 76 |
| Anatomy & Physiology | 60 | 73 | 0 | 2 | 0 | 73 |
| **All** | **240** | **299** | **2** | **6** | **1** | **298** |

Applied edits by kind: 137 factual, 39 numeric, 3 quotation, 24 text-to-speech, 40 coherence, 51 clarity,
4 contract. No lesson needed a rewrite, and every edit applied cleanly. Representative corrections:

- **Statistics:**
  - An expected-value sum that added to 1.5 where the text said 1.0 (a wrong probability in one term).
  - A margin of error ten times too small for the bounds the lesson then stated.
  - "p" with a typed circumflex, which no voice can read, became "p hat".
- **Philosophy:**
  - Space and time were filed under Kant's categories of the understanding. They are the forms of intuition.
  - Sextus Empiricus was called the leader of a school he wrote about centuries later.
  - The Confessions was dated to the early fifth century; it was written about 397 to 400.
- **Astronomy:**
  - A scale model that put the planets inside a gymnasium. With a seventy-centimeter Sun, Neptune is 2.3 kilometers away.
  - Mercury's magnetic field was credited to Messenger. Mariner 10 found it in 1974.
  - The astrolabe was called a medieval invention. It is Hellenistic.
- **Anatomy & Physiology:**
  - A stray Russian word in Cyrillic letters in the middle of a sentence.
  - Palms "outward" in anatomical position; they face forward.
  - The nucleolus described as unstained; it is dark-staining.

The two rejected edits were roundings the verifier judged acceptable as spoken. The reviewers also
reported two speech-normaliser faults, which were fixed at the source for the new voices rather than
only worked around in the text (normaliser profile 2, docs/VOICE.md): "Let X" was read as "Let the
Tenth", and digits were left for the engine to guess. The workflow journals are kept with the build logs
(`logs/reviews/`).

These four subjects stay planned until their narration is complete.

## Limits

- The reviewers are AI models, not credentialed subject-matter experts. This review is far stronger than the free-model pass, but it is not peer review or accreditation. Corrections from readers are welcome at help@batesai.org or as GitHub issues.
- The review prompts are in `tools/review_workflow.js`. The per-edit decisions, with reasons, are summarised in `docs/CONTENT_STATUS.md` ("Hand edits"). The full workflow journals stayed on the build machine.
- Audio was spot-checked with Whisper. Normalised word error was 1.1% on a Mathematics lesson and 2.1% on a Chemistry lesson. The Mathematics quadratic-formula lesson scored 8.5%, but almost all of that is Whisper writing numerals for spoken number words; the one real slip was "plug" heard as "plot".

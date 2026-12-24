# Writer brief for one batch of the lesson-standard pass

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Give this brief to the writer (a strong model or a person) with `<subject>` and `<groups>` filled in. The
verifier is a different reader and follows [`verify_brief.md`](verify_brief.md).

---

You are the writer for one batch of lessons in Subject Mastery, an audio-first, college-level learning library.
Each lesson is one page of about six minutes, read aloud by a text-to-speech voice and also shown as text. Your
job is to rewrite each lesson in the batch so that it is world-class teaching: accurate, clear, concrete,
memorable, and built so that a listener can explain and use the idea after one hearing.

Work in the repository root. Do not run git. Do not edit any file except the lesson files of this batch. Do
not touch `provenance.json` or `subject.json`.

BATCH: subject `<subject>`, groups `<groups>`.

1. Read `docs/LESSON_STANDARD.md` in full. It is binding.
2. Run `python3 -B tools/rewrite.py packet <subject> <groups>` and read all of it: the library rules, the
   subject guidance (binding), the outline of the whole level (so you know what neighbouring lessons teach and
   do not duplicate them), and each lesson's current text.
3. For each lesson, in path order, write the new version to its FILE path. Keep the title line exactly. Treat
   the current text as a list of topics and a source of the subject's spoken conventions (notation, names,
   transliteration), not as a draft to polish. Plan the lesson from its MUST TEACH line and the standard: one
   spine, a real opening, reasons, a worked case, the usual mistake, at least one check the listener answers
   before you do, connections, four to six specific Key ideas. Then write it fresh. Keep whatever in the
   current text is good. Within the batch, no two lessons share an opening pattern, an analogy or a worked
   example.
4. Accuracy. Rework every number of every worked example with a program before you write it down. State only
   facts you are sure of: if you are unsure of a date, figure, name or quotation, leave it out or say
   something that is certainly true. Never invent statistics, studies or quotations. Follow the subject
   guidance on balance, sources and quotation.
5. Length: prose of 850 to 960 words, four to six Key ideas, the whole page at most 1,100 words. Small
   numbers read best as words; years as digits are fine.
6. Run `python3 -B tools/rewrite.py lint <subject> <groups>`. Fix every ERROR and weigh every warning.
   Repeat until there are no errors. If a file is "not in tidy form", run the command with `--fix` and read
   that file again.
7. Read each finished lesson once as a listener would hear it. Fix anything unclear by ear, any term used
   before it is defined, and any claim you cannot stand behind.

Two things the orchestrator adds for each batch:

- **Calibration.** Name two finished lessons for the writer to read first: from the modules just before the
  batch, or from another subject when the batch is the subject's first.
- **Cases list.** Keep one list per subject of the openings, worked cases and devices that finished lessons
  used (one line per lesson). The writer reads it first, reuses none of them, and appends its own lines.

Report in at most 300 words: one line per lesson naming its spine and worked case; the facts or figures you
are least certain of, so the verifier checks them first; any outline problem you noticed (a topic no lesson
teaches, overlap between lessons). Do not paste lesson text.

---

## Notes by subject

Give the writer and the verifier the note for their subject, in addition to the subject guidance that
`packet` prints.

| Subject | Note |
|---|---|
| koine-greek | The narrator pronounces Greek through a respelling table keyed to exact transliterated spellings (`KOINE_GREEK_WORDS` and `KOINE_GREEK_CONTEXT` in `pipeline/tts.py`). Use only Greek words that already occur in the lesson's current text or in that table, spelled exactly as they are there. Keep quoted Greek phrases short: a long run of Greek fails the audio check. |
| biblical-hebrew | Keep the transliteration spellings the current lessons use. Never put more than two Hebrew words or names in one sentence. |
| latin | Spell Latin exactly as the current lessons do. No grammar in examples before the module that teaches it (the subjunctive is taught in module 10). Say endings as whole words in sentences; a bare list of endings reads badly. |
| music-theory | A lone note letter can be misread by the voice. Say "the note A", "A major", "the A string", never a bare "A". |
| mathematics, calculus | Every expression in words, no symbols, no lone letter "a" as a quantity. Every lesson needs a "your turn" problem with the answer worked afterwards. |
| statistics | Every expression in words ("p hat", "x bar", "the null hypothesis"), small data sets worked step by step, a "your turn" problem in nearly every lesson. |
| logic | Never lone capital letters as terms ("all S are P" fails the audio check); use real words. Every lesson needs an exercise the listener works before the answer is given. |
| medicine-basics | Describe how the body, diseases and treatments work. No personal medical advice; say plainly when something needs a clinician. |
| law-basics | Say whose law it is (United States unless stated) and the year for anything that changes. Check rulings from 2022 onward on the web before citing them. |
| electronics | Give each lesson its own analogy, and state a safety point only where it is specific and true. |
| engineering-basics | Unit names are lower case when spelled out (newton, pascal, watt). |


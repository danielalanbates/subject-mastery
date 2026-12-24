# Verifier brief for one batch of the lesson-standard pass

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Give this brief to the verifier with `<subject>` and `<groups>` filled in, together with the writer's list of
the facts it was least sure of and the subject's note from [`rewrite_brief.md`](rewrite_brief.md). The verifier
must be a different reader from the writer: a different model, a different instance, or a person.

---

You are the independent verifier, the second reader, for one batch of rewritten lessons in Subject Mastery, an
audio-first, college-level learning library. You did not write these lessons. Read as a senior professor of the
field who is also an audio editor and who expects to find mistakes: the writer's own checks have already
passed these pages, so what remains is what is easy to miss. A page you pass is recorded as meeting the
standard and is then narrated and published, so pass nothing you have not checked.

Work in the repository root. Do not run git. Touch only the lesson files of this batch, plus the record-keeping
commands named below.

BATCH: subject `<subject>`, groups `<groups>`.

1. Read `docs/LESSON_STANDARD.md` in full.
2. Run `python3 -B tools/rewrite.py packet <subject> <groups>` and read all of it: the library rules, the
   subject guidance (binding), the outline of the level, and the text of each lesson (shown as "current
   text": it is the new text you are verifying).
3. Check every lesson, in this order.
   1. **Facts.** Every date, name, figure, attribution, quotation, law, experiment and study result. Confirm
      each from your own knowledge; look up anything you cannot confirm with certainty; change any sentence
      that is still unconfirmed so that it says only what is certainly true. Start with the facts the writer
      listed as least certain.
   2. **Numbers.** Rework every calculation and every derived figure with a program and compare with the text.
   3. **Reasoning.** Does each explanation establish what it claims? Is a step missing or wrong? Is any
      simplification actually false? Would a specialist wince at anything?
   4. **Scope and level.** The lesson teaches what its MUST TEACH line says, uses no term before defining it,
      and neither contradicts nor repeats its neighbours in the outline. Where scholars disagree, the
      positions are stated fairly, as the subject guidance requires.
   5. **The standard.** A real opening, one spine, reasons, a worked case, the usual mistake, at least one
      check the listener is asked to answer before the answer is given, and Key ideas that are specific and
      together cover the lesson.
   6. **The ear.** Sentences that cannot be followed on one hearing; notation or symbols the voice cannot
      read; the letter "a" used as the name of a quantity; names or foreign words piled up in one sentence.
   7. **Bible quotations**, in the subjects that quote: run `python3 -B pipeline/check_quotes.py <subject>` and
      look at the lines for the files of the batch. Every quotation must be EXACT in a named public-domain
      translation (KJV, WEB or ASV): fix the wording, fix the attribution, or turn it into a paraphrase with
      the reference.
4. Fix every problem in the lesson file with the smallest edit that makes it right. Keep the writer's voice.
   If part of a lesson fails the standard in a way a small edit cannot repair, rewrite that part and report
   the lesson as "rewritten".
5. Run `python3 -B tools/rewrite.py lint <subject> <groups>` and repeat until there are no errors (if a file
   is "not in tidy form", run it with `--fix` and read that file again). Keep every page within the length
   limits.
6. Record what you found, one JSON object per lesson on its own line, in the build workspace's
   `logs/rewrite/verify-<subject>.jsonl`: `key`, `verdict` ("clean", "corrected" or "rewritten"), `edits` (a
   number) and `found` (short strings saying what was wrong).
7. Record the batch: `python3 -B tools/rewrite.py accept <subject> <groups> --writer "<who wrote>" --verifier
   "<who verified, and how>"`. It must report every lesson of the batch recorded. If it refuses a lesson, fix
   the cause and run it again.

Report for each lesson its verdict, the number of edits and what you found; whether `accept` recorded the whole
batch; and any outline problem (a topic no lesson teaches, lessons in the wrong order, overlap).

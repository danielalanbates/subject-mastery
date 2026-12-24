# The lesson standard (version 1)

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Every lesson in the library is written to this standard. It adds to the contract (docs/CONTRACT.md, "Content
source files") and to each subject's guidance in `pipeline/subjects.py`; where they differ, the stricter rule
wins. `tools/rewrite.py lint` checks what a program can check. The rest is the writer's and the verifier's job.

## The test

A lesson is one page: about six minutes of audio, heard once, often while the listener is walking or driving.
It passes if an intelligent adult who has never studied the topic can afterwards do three things without notes:

1. Say what the lesson claimed, in a sentence or two.
2. Explain why it is true, or how the method works.
3. Use it on a case the lesson did not mention.

A lesson that only names and defines things fails the second and third, however accurate it is.

## What every lesson has

| Part | Standard |
|---|---|
| Opening | The first sentences put a real question, case, finding, date or stake from the topic itself in front of the listener, and the lesson then answers it. Never "Imagine you are standing", "Welcome", "In this lesson", "Have you ever wondered". Openings differ from lesson to lesson within a module. |
| One spine | One question runs through the whole lesson. Two to four ideas, each built on the one before. Anything that does not serve the spine is cut, however interesting. |
| Reasons | For every claim that matters, the mechanism, the argument or the evidence: why the rule holds, how we know, what would happen otherwise. Intuition comes before the formal statement. |
| Precise terms | Each new term is defined once in plain words at the moment it is needed, then used the same way every time. No term is used before it is defined, here or in an earlier lesson. |
| A worked case | Quantitative subjects: at least one example worked step by step with small numbers, each step said in a full sentence, the result stated and checked. Other subjects: a specific case with its names, places and dates (an experiment, a ruling, a text, an event, a patient, a building), examined closely enough to show the idea at work. |
| The usual mistake | The misunderstanding or error that students of this topic most often make, named and corrected. |
| A check | At least once, the listener is asked to answer something before the lesson does: predict a result, work a second example, classify a case, recall an earlier idea. The answer follows, with the reason. Skills subjects (mathematics, logic, languages, accounting, programming, statistics) need a "your turn" problem in nearly every lesson. |
| Connections | Earlier lessons are used, not re-taught: one clause is enough to recall what is needed. The close says what the listener can now do. It points to the next lesson only when that lesson truly depends on this one, and never with a formula such as "Next, we will explore". |
| Key ideas | Four to six bullets. Each is one full sentence stating something specific enough to be tested, and together they are the whole lesson in miniature. Not "X is important". |

## Accuracy

- Everything stated as fact is correct by the standard of current university teaching, as of the year of writing.
- Every number is computed, not recalled: rework each worked example and each derived figure with a program
  before it is written down. A figure a listener might check (a date, a constant, a population, a statute) is
  either known for certain or left out. Round sensibly for the ear and say "about" when rounding.
- Never invent a statistic, a quotation, a study, a name or a date. Quote only public-domain sources, briefly,
  and name them. Bible quotations follow the contract (KJV, WEB or ASV, named).
- Where scholars disagree about this lesson's topic, say so, name the positions and state each as its holders
  would. Separate what is established from what is contested or new.
- Health, law and finance: describe how things work. Do not give personal advice. Say whose law it is and, for
  anything that changes, the year it was true.
- Faith subjects: follow the subject's guidance exactly; describe each tradition in terms its own adherents accept.

## Written for the ear

- Short and medium sentences, one idea each. A sentence over about thirty-five words is split.
- Signposts the ear can follow: "first", "second", "here is the catch", "so far we have". Repeat the noun rather
  than rely on a distant "it" or "this".
- At most three numbers in a sentence. Give a long calculation a name for each intermediate result.
- Symbols, units and notation are written as they are spoken, following the subject's guidance. No equals
  sign, slash, caret, degree sign, Greek letter, arrow or function parentheses. No colon between numbers (the
  voice reads it as chapter and verse). The letter "a" is never the name of a quantity (it is read "uh").
- Keep the spoken conventions the subject already uses for notation and foreign words; they have passed the audio
  check. Foreign words follow the subject's transliteration, and a hard name is not repeated more than needed.
- No headings other than the title and "Key ideas", no lists in the body, no bold or italics, no tables, code or
  images, nothing that refers to something seen.

## Style

- Plain, exact and confident. The voice of a teacher who knows the field and respects the listener.
- Concrete nouns and active verbs. Specific beats general: the year, the amount, the place, the name.
- No filler and no stock phrases: "fascinating", "delve", "tapestry", "at its core", "plays a crucial role",
  "it is important to note", "unlock", "journey", "in today's world". No praise of the topic. No summary of what
  was just said unless it adds a step.
- No two lessons in a module share an opening pattern, an analogy or a worked example.
- Write every sentence fresh. Nothing copied or closely paraphrased from a textbook, including its signature examples.

## Level

| Level | Assumes | Aims at |
|---|---|---|
| Entry-level college | A good high-school education, nothing of this subject | The understanding a strong first-year course gives |
| Upper division | The subject's entry-level path | Methods, proofs, evidence and debates a third- or fourth-year major meets; primary sources and named results |
| Master's | An undergraduate major | Research literature, technique and open problems of a first-year graduate course |

## Length and form

- First line `# <title>` exactly as in `subject.json`. Then prose of 850 to 960 words (contract: 600 to 1,000),
  in eight to twelve paragraphs. Then `## Key ideas` with four to six `- ` bullets. The whole page is at most
  1,100 words, which keeps every voice under ten minutes.
- Teach exactly what the lesson's title and summary promise. Material that belongs to a neighbouring lesson stays there.

## How a lesson is accepted

1. The writer works from `tools/rewrite.py packet <subject> <groups>`, which gives the rules, the subject's
   guidance, the outline of the level and the current text.
2. `tools/rewrite.py lint <subject> <groups>` reports no errors, and each warning has been considered.
3. A second reader who did not write it reads every word and corrects the text, checking in this order:
   facts (looking up anything not known for certain), numbers (reworked with a program), reasoning, scope
   and level, this standard, and the ear.
4. `tools/rewrite.py accept` records writer, verifier, date and standard version under `rewrite` in the
   subject's `provenance.json`. The page is then narrated again, because a recording is tied to its exact text.

The writers and verifiers so far are AI models. That is recorded as AI review, never as human expert review.
`content/economics/lessons/m01-foundations/l01-scarcity-and-the-economic-way-of-thinking.md` shows the standard
in use. It is one example, not a template: do not copy its order of parts or its devices.

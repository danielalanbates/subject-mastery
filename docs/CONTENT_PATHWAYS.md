# Content pathways: how the Subject Mastery library grows

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Standing state (v0.7.0, 2026-12-11): 16 subjects, 1,032 pages, Hadley, Trevor and Harper recorded for every page; Easton for 1,029 (3 play in Hadley); Mathematics grown to 18 modules. Waiting: planned subjects. Published lesson IDs and
voice ids are permanent; growth is additive. Nothing here overrides the license rules in
docs/RELATED_PROJECTS.md (never paste textbook or copyleft text; facts and structure only).

Update 2026-12-10: the 28 planned subjects are specified (pipeline/subjects_planned.py) and outlined (12 modules each). Lesson writing is running (13 of 1,671 written by 08:35). Order of work: planned subjects first, then depth on the 16 published subjects (Daniel's choice). Autoplay across the subject order takes turns (one lesson per subject).

Update 2026-12-14: the goal now reads "all college subjects up through a master's level". Each subject
gets two more level nodes, upper division and master's (CONTRACT, "Levels"), about 30 lessons each, hidden
until complete. Order of work: finish the 28 planned subjects' entry level, publish each as it completes and
passes review and narration, then upper division across all 44 subjects, then master's.

Subjects a full college catalog still lacks (candidates, not yet specified; add one spec to
`pipeline/subjects_planned.py`, then outline): Linear Algebra, Differential Equations, Data Science,
Information Systems, Genetics, Microbiology, Biochemistry, Organic Chemistry, Anthropology, Education,
Communication, Marketing, Economics of Organizations, Criminal Justice, Social Work, Nursing Foundations,
Kinesiology, Civil, Mechanical and Chemical Engineering, Architecture, Journalism, Spanish, French, German,
Mandarin.

| # | Pathway | What it adds | Gate to publish | Status |
|---|---|---|---|---|
| 1 | Narrate the 4 waiting subjects | +240 pages across 4 subjects | Per-page audio check, `build.py --check`, `tools/verify.sh`, audio deploy, website PR, VALIDATION record (docs/HANDOFF.md) | Next up; needs narration compute |
| 2 | Second-voice rollout | Hadley/Trevor recordings for the 12 published subjects; Voice picker appears per subject at 95% coverage | Same as 1, per subject | Rendering in progress |
| 3 | Deepen existing subjects | New lessons appended inside current topic trees | Full pipeline: draft, expert review, provenance, contract check, narration | Open; needs subject prioritization |
| 4 | New subjects | 17th subject and beyond (outlines, lessons, review, narration) | Same as 3 | Open; product decision |
| 5 | Corrections intake | Fixes to live lessons, recorded in per-page provenance (docs/EXPERT_REVIEW.md workflow) | Review + re-check + rebuild + redeploy | Always open |
| 6 | Open-license alignment | Chapter order, topic coverage, facts learned from open syllabi; never pasted or closely paraphrased | License review per docs/RELATED_PROJECTS.md before any use | Method, not a queue |
| 7 | New content types | Knowledge checks, spaced repetition (completion today measures exposure + self-report) | Needs CONTRACT/design first | Not started |
| 8 | Translations | Non-English lessons and voices | Blocked: current voices are English-only; needs voice + design decisions | Not started |

Order of work: 1, then 2 (same render pipeline), 5 continuously, 3–4 by Daniel's prioritization,
7–8 only after Daniel designs them.

## Audio hosting ceiling (plan for it before the higher levels are narrated)

Recordings are a Cloudflare Pages deployment, and the free plan caps one deployment at 20,000 files.
v0.8.0 uses about 4,900 (1,032 pages, up to five voices). All 44 subjects at entry level (about 2,640 pages)
in five voices is about 13,000; the upper-division and master's tiers in even two voices pass the cap.
Options, cheapest first: narrate higher levels in one or two voices; split audio across several Pages
projects by level; move recordings to R2 object storage (needs a billing decision from the owner).

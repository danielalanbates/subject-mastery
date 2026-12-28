# Content status

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved. · help@batesai.org · https://batesai.org

_Updated 2026-12-27 for v0.16.0. All 44 entry-level subjects plus 21 Upper-Division subjects are available (3,333 pages, 18,766 audio minutes / 312.8 hours), every page recorded in Hadley (default). The first 16 entry-level subjects are also recorded in Trevor and Harper (1,032 pages), Easton (1,029 pages), and John (756 pages). Every published upper-division subject underwent a full strong-model review and independent skeptical verification before narration (`docs/EXPERT_REVIEW.md`). The remaining 23 upper-division subjects (690 lessons) and all 44 master's levels (1,320 lessons) are written and verified, still hidden (`status: planned`) until narrated. Every written lesson has a record in its subject's provenance.json._

## Entry level complete; Upper-Division Waves 1–2 live (2026-12-27)

All 44 entry-level subjects (2,703 lessons) plus 21 verified, Hadley-narrated Upper-Division subjects (630 lessons; 3,333 total) are available in v0.16.0. Wave 2 (Logic, US History, Anatomy & Physiology, Political Science, Law Basics, Geology, Environmental Science, Philosophy, Medicine Basics) was narrated 2026-12-27 and published the same day (audio on `subjectmastery-audio-2`; deploy check verified 7,182/7,182 recordings across both audio origins). All remaining upper-division and master's-level nodes stay hidden (`status: planned`) until narrated.

The table below was generated when the masters drive still existed; its per-subject audio columns predate the 2026-12-25 drive loss and have not been regenerated (regenerating from the partial local restore would understate published audio). Published counts are the header figures above and `dist/data/catalog.json`.

<!-- STATUS-TABLE -->
| Subject | Modules | Lessons written | With audio | Hadley | Trevor | Easton | Harper | John | Audio minutes | Hand-reviewed | Draft models |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Economics | 13 | 91/91 | 91 | 0 | 0 | 0 | 0 | 0 | 547 | 30 | gemini:gemini-3.5-flash-lite (55), groq:openai/gpt-oss-120b (3), gemini:gemini-3.5-flash (2), gemini:gemini-3-flash-preview (1) |
| Biology | 13 | 91/91 | 91 | 0 | 0 | 0 | 0 | 0 | 553 | 30 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3-flash-preview (5), gemini:gemini-3.1-flash-lite (4), groq:openai/gpt-oss-120b (1), gemini:gemini-3.6-flash (1) |
| World History | 13 | 93/93 | 93 | 0 | 0 | 0 | 0 | 0 | 579 | 30 | gemini:gemini-3.5-flash-lite (47), gemini:gemini-3.1-flash-lite (10), groq:openai/gpt-oss-120b (4), gemini:gemini-3.5-flash (2) |
| Biblical Studies & Theology | 12 | 65/65 | 65 | 0 | 0 | 0 | 0 | 0 | 372 | 0 | gemini:gemini-3.5-flash-lite (53), gemini:gemini-3.1-flash-lite (7), groq:openai/gpt-oss-120b (3), gemini:gemini-3-flash-preview (1), gemini:gemini-3.5-flash (1) |
| Mathematics | 19 | 132/132 | 132 | 0 | 0 | 0 | 0 | 0 | 737 | 132 | gemini:gemini-3.5-flash-lite (56), gemini:gemini-3.1-flash-lite (13), gemini:gemini-3-flash-preview (9), gemini:gemini-3.6-flash (8), gemini:gemini-2.5-flash (8), gemini:gemini-3.8-flash (6), gemini:gemini-3.7-flash (2) |
| Psychology | 13 | 98/98 | 98 | 0 | 0 | 0 | 0 | 0 | 556 | 98 | gemini:gemini-3.1-flash-lite (68) |
| US History | 12 | 66/66 | 66 | 0 | 0 | 0 | 0 | 0 | 377 | 66 | gemini:gemini-3.1-flash-lite (66) |
| Chemistry | 13 | 93/93 | 93 | 0 | 0 | 0 | 0 | 0 | 532 | 93 | gemini:gemini-3.1-flash-lite (63) |
| Computer Science | 13 | 90/90 | 90 | 0 | 0 | 0 | 0 | 0 | 479 | 90 | gemini:gemini-3.1-flash-lite (60) |
| Church History | 12 | 66/66 | 66 | 0 | 0 | 0 | 0 | 0 | 361 | 66 | gemini:gemini-3.1-flash-lite (66) |
| Calculus | 13 | 89/89 | 89 | 0 | 0 | 0 | 0 | 0 | 506 | 89 | gemini:gemini-3.5-flash-lite (45), gemini:gemini-3-flash-preview (8), gemini:gemini-3.6-flash (3), gemini:gemini-2.5-flash (1), gemini:gemini-3.8-flash (1), gemini:gemini-3.7-flash (1) |
| Physics | 13 | 88/88 | 88 | 0 | 0 | 0 | 0 | 0 | 508 | 88 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3.5-flash (4), gemini:gemini-2.5-flash (3), gemini:gemini-3-flash-preview (1) |
| Statistics | 13 | 90/90 | 90 | 0 | 0 | 0 | 0 | 0 | 519 | 90 | gemini:gemini-3.5-flash-lite (26), gemini:gemini-3.1-flash-lite (11), gemini:gemini-3.6-flash (9), gemini:gemini-2.5-flash (7), gemini:gemini-3-flash-preview (5), groq:openai/gpt-oss-120b (2) |
| Philosophy | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 328 | 60 | gemini:gemini-3.1-flash-lite (50), gemini:gemini-3.5-flash-lite (10) |
| Astronomy | 13 | 90/90 | 90 | 0 | 0 | 0 | 0 | 0 | 483 | 90 | gemini:gemini-3.5-flash-lite (60) |
| Anatomy & Physiology | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 351 | 60 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3.1-flash-lite (10) |
| Logic | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 321 | 60 | gemini:gemini-3.1-flash-lite (20), gemini:gemini-2.5-flash (15), gemini:gemini-3.5-flash-lite (8), gemini:gemini-3-flash-preview (5), gemini:gemini-3.7-flash (4), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (4), gemini:gemini-3.6-flash (2), agy:claude-sonnet-5-5-low (1), gemini:gemini-3.5-flash (1) |
| Artificial Intelligence | 13 | 90/90 | 90 | 0 | 0 | 0 | 0 | 0 | 499 | 90 | gemini:gemini-2.5-flash (25), gemini:gemini-3.1-flash-lite (24), gemini:gemini-3.5-flash-lite (9), gemini:gemini-3.5-flash (1), agy:claude-sonnet-5-5-low (1) |
| Geology | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 326 | 60 | gemini:gemini-2.5-flash (27), gemini:gemini-3.1-flash-lite (22), gemini:gemini-3.5-flash-lite (5), gemini:gemini-3.5-flash (3), gemini:gemini-3.8-flash (2), gemini:gemini-3.7-flash (1) |
| Environmental Science | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 337 | 60 | gemini:gemini-2.5-flash (29), gemini:gemini-3.1-flash-lite (17), gemini:gemini-3.5-flash-lite (13), gemini:gemini-3.7-flash (1) |
| Medicine Basics | 12 | 59/59 | 59 | 0 | 0 | 0 | 0 | 0 | 332 | 59 | gemini:gemini-3.1-flash-lite (38), gemini:gemini-2.5-flash (12), gemini:gemini-3.5-flash-lite (9) |
| Nutrition | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 347 | 60 | gemini:gemini-3.1-flash-lite (28), gemini:gemini-2.5-flash (25), gemini:gemini-3.5-flash-lite (7) |
| Public Health | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 352 | 60 | gemini:gemini-2.5-flash (21), gemini:gemini-3.1-flash-lite (17), gemini:gemini-3-flash-preview (10), gemini:gemini-3.5-flash-lite (9), gemini:gemini-3.8-flash (1), gemini:gemini-3.5-flash (1), gemini:gemini-3.6-flash (1) |
| Sociology | 12 | 61/61 | 61 | 0 | 0 | 0 | 0 | 0 | 360 | 61 | gemini:gemini-3.1-flash-lite (25), gemini:gemini-2.5-flash (18), gemini:gemini-3.5-flash-lite (5), gemini:gemini-3.8-flash (5), gemini:gemini-3.5-flash (4), gemini:gemini-3.6-flash (2), gemini:gemini-3.7-flash (2) |
| Political Science | 12 | 57/57 | 57 | 0 | 0 | 0 | 0 | 0 | 325 | 57 | gemini:gemini-3.1-flash-lite (28), gemini:gemini-2.5-flash (16), gemini:gemini-3.5-flash-lite (12), gemini:gemini-3.8-flash (1) |
| Law Basics | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 332 | 60 | gemini:gemini-3.1-flash-lite (40), gemini:gemini-2.5-flash (15), gemini:gemini-3.5-flash-lite (3), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (1), groq:openai/gpt-oss-120b (1) |
| Geography | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 329 | 60 | gemini:gemini-3.1-flash-lite (39), gemini:gemini-2.5-flash (18), gemini:gemini-3.5-flash-lite (3) |
| Linguistics | 12 | 59/59 | 59 | 0 | 0 | 0 | 0 | 0 | 322 | 59 | gemini:gemini-3.1-flash-lite (35), gemini:gemini-2.5-flash (15), gemini:gemini-3.5-flash-lite (4), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (4), groq:openai/gpt-oss-120b (1) |
| Accounting | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 317 | 60 | gemini:gemini-3.1-flash-lite (30), gemini:gemini-2.5-flash (16), gemini:gemini-3.5-flash-lite (9), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (5) |
| Finance | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 326 | 60 | gemini:gemini-3.1-flash-lite (29), gemini:gemini-2.5-flash (16), gemini:gemini-3.5-flash-lite (10), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (4), groq:openai/gpt-oss-120b (1) |
| Business Management | 12 | 61/61 | 61 | 0 | 0 | 0 | 0 | 0 | 344 | 61 | gemini:gemini-3.1-flash-lite (38), gemini:gemini-2.5-flash (18), gemini:gemini-3.5-flash-lite (5) |
| Ancient Civilizations | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 340 | 60 | gemini:gemini-2.5-flash (30), gemini:gemini-3.1-flash-lite (26), gemini:gemini-3.5-flash-lite (4) |
| Ethics | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 316 | 60 | gemini:gemini-2.5-flash (33), gemini:gemini-3.1-flash-lite (27) |
| Literature | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 316 | 60 | gemini:gemini-2.5-flash (31), gemini:gemini-3.1-flash-lite (26), gemini:gemini-3.5-flash-lite (3) |
| Art History | 12 | 59/59 | 59 | 0 | 0 | 0 | 0 | 0 | 322 | 59 | gemini:gemini-3.1-flash-lite (26), gemini:gemini-2.5-flash (21), gemini:gemini-3.5-flash-lite (12) |
| Music Theory | 12 | 59/59 | 59 | 0 | 0 | 0 | 0 | 0 | 297 | 59 | gemini:gemini-2.5-flash (25), gemini:gemini-3.1-flash-lite (23), gemini:gemini-3.5-flash-lite (11) |
| Rhetoric & Writing | 12 | 59/59 | 59 | 0 | 0 | 0 | 0 | 0 | 305 | 59 | gemini:gemini-3.1-flash-lite (27), gemini:gemini-2.5-flash (21), gemini:gemini-3.5-flash-lite (7), groq:openai/gpt-oss-120b (2), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (2) |
| Latin | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 309 | 60 | gemini:gemini-3.1-flash-lite (36), gemini:gemini-2.5-flash (13), gemini:gemini-3.5-flash-lite (6), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (5) |
| Koine Greek | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 324 | 60 | gemini:gemini-3.1-flash-lite (38), gemini:gemini-2.5-flash (9), gemini:gemini-3.5-flash-lite (8), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (5) |
| Biblical Hebrew | 12 | 62/62 | 62 | 0 | 0 | 0 | 0 | 0 | 324 | 62 | gemini:gemini-3.1-flash-lite (33), gemini:gemini-2.5-flash (12), gemini:gemini-3.5-flash-lite (10), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (5), gemini:gemini-3.7-flash (1), gemini:gemini-3.6-flash (1) |
| Christian Apologetics | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 345 | 60 | claude-opus-5-5 (cloud sub-agent) (22), gemini:gemini-3.1-flash-lite (14), gemini:gemini-2.5-flash (8), gemini:gemini-3.5-flash-lite (8), gemini:gemini-3.6-flash (5), groq:openai/gpt-oss-120b (1), openrouter:nvidia/nemotron-3-ultra-550b-a55b:free (1), agy:claude-sonnet-5-5-low (1) |
| World Religions | 12 | 55/55 | 55 | 0 | 0 | 0 | 0 | 0 | 309 | 55 | gemini:gemini-3.1-flash-lite (33), gemini:gemini-3.5-flash-lite (9), gemini:gemini-2.5-flash (5), gemini:gemini-3.6-flash (3), claude-opus-5-5 (cloud sub-agent) (3), gemini:gemini-3-flash-preview (2) |
| Engineering Basics | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 343 | 60 | claude-opus-5-5 (cloud sub-agent) (25), gemini:gemini-3.1-flash-lite (15), gemini:gemini-2.5-flash (9), gemini:gemini-3.5-flash-lite (6), gemini:gemini-3-flash-preview (5) |
| Electronics | 12 | 60/60 | 60 | 0 | 0 | 0 | 0 | 0 | 349 | 60 | claude-opus-5-5 (cloud sub-agent) (25), gemini:gemini-2.5-flash (15), gemini:gemini-3.1-flash-lite (15), gemini:gemini-3-flash-preview (5) |
| **All** | 546 | 3063/3063 | 3063 | 0 | 0 | 0 | 0 | 0 | 17158 | 2813 | |

Upper-division and master's paths (12 verified upper-division flagships live in v0.15.0; remaining nodes hidden until verified and narrated):

| Subject | Level | Lessons written | Status |
|---|---|---|---|
| Economics | Upper Division | 30/30 | available |
| Economics | Master's Level | 30/30 | planned |
| Biology | Upper Division | 30/30 | available |
| Biology | Master's Level | 30/30 | planned |
| World History | Upper Division | 30/30 | available |
| World History | Master's Level | 30/30 | planned |
| Biblical Studies & Theology | Upper Division | 30/30 | planned |
| Biblical Studies & Theology | Master's Level | 30/30 | planned |
| Mathematics | Upper Division | 30/30 | available |
| Mathematics | Master's Level | 30/30 | planned |
| Psychology | Upper Division | 30/30 | available |
| Psychology | Master's Level | 30/30 | planned |
| US History | Upper Division | 30/30 | planned |
| US History | Master's Level | 30/30 | planned |
| Chemistry | Upper Division | 30/30 | available |
| Chemistry | Master's Level | 30/30 | planned |
| Computer Science | Upper Division | 30/30 | available |
| Computer Science | Master's Level | 30/30 | planned |
| Church History | Upper Division | 30/30 | planned |
| Church History | Master's Level | 30/30 | planned |
| Calculus | Upper Division | 30/30 | available |
| Calculus | Master's Level | 30/30 | planned |
| Physics | Upper Division | 30/30 | available |
| Physics | Master's Level | 30/30 | planned |
| Statistics | Upper Division | 30/30 | available |
| Statistics | Master's Level | 30/30 | planned |
| Philosophy | Upper Division | 30/30 | planned |
| Philosophy | Master's Level | 30/30 | planned |
| Astronomy | Upper Division | 30/30 | available |
| Astronomy | Master's Level | 30/30 | planned |
| Anatomy & Physiology | Upper Division | 30/30 | planned |
| Anatomy & Physiology | Master's Level | 30/30 | planned |
| Logic | Upper Division | 30/30 | planned |
| Logic | Master's Level | 30/30 | planned |
| Artificial Intelligence | Upper Division | 30/30 | available |
| Artificial Intelligence | Master's Level | 30/30 | planned |
| Geology | Upper Division | 30/30 | planned |
| Geology | Master's Level | 30/30 | planned |
| Environmental Science | Upper Division | 30/30 | planned |
| Environmental Science | Master's Level | 30/30 | planned |
| Medicine Basics | Upper Division | 30/30 | planned |
| Medicine Basics | Master's Level | 30/30 | planned |
| Nutrition | Upper Division | 30/30 | planned |
| Nutrition | Master's Level | 30/30 | planned |
| Public Health | Upper Division | 30/30 | planned |
| Public Health | Master's Level | 30/30 | planned |
| Sociology | Upper Division | 30/30 | planned |
| Sociology | Master's Level | 30/30 | planned |
| Political Science | Upper Division | 30/30 | planned |
| Political Science | Master's Level | 30/30 | planned |
| Law Basics | Upper Division | 30/30 | planned |
| Law Basics | Master's Level | 30/30 | planned |
| Geography | Upper Division | 30/30 | planned |
| Geography | Master's Level | 30/30 | planned |
| Linguistics | Upper Division | 30/30 | planned |
| Linguistics | Master's Level | 30/30 | planned |
| Accounting | Upper Division | 30/30 | planned |
| Accounting | Master's Level | 30/30 | planned |
| Finance | Upper Division | 30/30 | planned |
| Finance | Master's Level | 30/30 | planned |
| Business Management | Upper Division | 30/30 | planned |
| Business Management | Master's Level | 30/30 | planned |
| Ancient Civilizations | Upper Division | 30/30 | planned |
| Ancient Civilizations | Master's Level | 30/30 | planned |
| Ethics | Upper Division | 30/30 | planned |
| Ethics | Master's Level | 30/30 | planned |
| Literature | Upper Division | 30/30 | planned |
| Literature | Master's Level | 30/30 | planned |
| Art History | Upper Division | 30/30 | planned |
| Art History | Master's Level | 30/30 | planned |
| Music Theory | Upper Division | 30/30 | planned |
| Music Theory | Master's Level | 30/30 | planned |
| Rhetoric & Writing | Upper Division | 30/30 | planned |
| Rhetoric & Writing | Master's Level | 30/30 | planned |
| Latin | Upper Division | 30/30 | planned |
| Latin | Master's Level | 30/30 | planned |
| Koine Greek | Upper Division | 30/30 | planned |
| Koine Greek | Master's Level | 30/30 | planned |
| Biblical Hebrew | Upper Division | 30/30 | planned |
| Biblical Hebrew | Master's Level | 30/30 | planned |
| Christian Apologetics | Upper Division | 30/30 | planned |
| Christian Apologetics | Master's Level | 30/30 | planned |
| World Religions | Upper Division | 30/30 | planned |
| World Religions | Master's Level | 30/30 | planned |
| Engineering Basics | Upper Division | 30/30 | planned |
| Engineering Basics | Master's Level | 30/30 | planned |
| Electronics | Upper Division | 30/30 | planned |
| Electronics | Master's Level | 30/30 | planned |
| **All** | | 2640/2640 | |

Per module:

**Economics**

- `m01-foundations` Foundations of Economic Thinking: 5/5 written, 5 audio, 0 hand-reviewed
- `m02-supply-and-demand` Supply, Demand and Markets: 5/5 written, 5 audio, 0 hand-reviewed
- `m03-elasticity-and-consumer-choice` Elasticity and Consumer Choice: 5/5 written, 5 audio, 0 hand-reviewed
- `m04-costs-and-market-structure` Production Costs and Market Structure: 5/5 written, 5 audio, 0 hand-reviewed
- `m05-market-failure-and-policy` Market Failures and Government Policy: 5/5 written, 5 audio, 0 hand-reviewed
- `m06-labor-inequality-and-public-choice` Labor, Inequality and Public Choice: 5/5 written, 5 audio, 0 hand-reviewed
- `m07-measuring-the-macroeconomy` Measuring the Macroeconomy: 5/5 written, 5 audio, 0 hand-reviewed
- `m08-aggregate-demand-and-supply` Aggregate Demand and Supply: 5/5 written, 5 audio, 0 hand-reviewed
- `m09-money-banking-and-monetary-policy` Money, Banking and Monetary Policy: 5/5 written, 5 audio, 0 hand-reviewed
- `m10-fiscal-policy-and-budgets` Fiscal Policy and Government Budgets: 5/5 written, 5 audio, 0 hand-reviewed
- `m11-international-economics` International Trade and Finance: 6/6 written, 6 audio, 0 hand-reviewed
- `m12-schools-evidence-and-open-questions` Schools, Evidence and Open Questions: 5/5 written, 5 audio, 0 hand-reviewed

**Biology**

- `m01-chemistry-of-life` Chemical Foundations of Life: 5/5 written, 5 audio, 0 hand-reviewed
- `m02-the-cell` The Cell and Its Membrane: 6/6 written, 6 audio, 0 hand-reviewed
- `m03-energy-and-metabolism` Cellular Energetics and Metabolism: 6/6 written, 6 audio, 0 hand-reviewed
- `m04-cell-division-and-heredity` Cell Division and Heredity: 5/5 written, 5 audio, 0 hand-reviewed
- `m05-molecular-genetics` Molecular Genetics and Gene Expression: 5/5 written, 5 audio, 0 hand-reviewed
- `m06-evolution` Evolution: 5/5 written, 5 audio, 0 hand-reviewed
- `m07-microbes-and-fungi` Microbial and Fungal Diversity: 4/4 written, 4 audio, 0 hand-reviewed
- `m08-plant-and-animal-diversity` Plant and Animal Diversity: 4/4 written, 4 audio, 0 hand-reviewed
- `m09-how-plants-work` How Plants Work: 5/5 written, 5 audio, 0 hand-reviewed
- `m10-animal-body-and-control-systems` The Animal Body and Its Control Systems: 5/5 written, 5 audio, 0 hand-reviewed
- `m11-animal-organ-systems` Animal Organ Systems and Defense: 6/6 written, 6 audio, 0 hand-reviewed
- `m12-ecology-and-conservation` Ecology and Conservation Biology: 5/5 written, 5 audio, 0 hand-reviewed

**World History**

- `m01-historical-thinking-and-human-origins` Historical Thinking and Human Origins: 4/4 written, 4 audio, 0 hand-reviewed
- `m02-first-civilizations` The First Urban Civilizations: 5/5 written, 5 audio, 0 hand-reviewed
- `m03-classical-mediterranean-and-persia` The Classical Mediterranean and Persia: 5/5 written, 5 audio, 0 hand-reviewed
- `m04-classical-asia-africa-americas` Classical Asia, Africa and the Americas: 6/6 written, 6 audio, 0 hand-reviewed
- `m05-age-of-faiths` An Age of Faiths, 500 to 1200: 4/4 written, 4 audio, 0 hand-reviewed
- `m06-post-classical-states` Post-Classical States and Networks: 6/6 written, 6 audio, 0 hand-reviewed
- `m07-global-middle-ages` A Global Middle Ages, 1200 to 1500: 5/5 written, 5 audio, 0 hand-reviewed
- `m08-connections-across-continents` Connections Across Continents, 1450 to 1750: 6/6 written, 6 audio, 0 hand-reviewed
- `m09-early-modern-transformations` Early Modern Transformations: 5/5 written, 5 audio, 0 hand-reviewed
- `m10-age-of-revolution` The Age of Revolution, 1750 to 1900: 6/6 written, 6 audio, 0 hand-reviewed
- `m11-nationalism-and-imperialism` Nationalism and Global Imperialism: 5/5 written, 5 audio, 0 hand-reviewed
- `m12-modern-world` The Modern World, 1914 to the Present: 6/6 written, 6 audio, 0 hand-reviewed

**Biblical Studies & Theology**

- `m01-foundations-of-theology` Foundations of Theology: 5/5 written, 5 audio, 0 hand-reviewed
- `m02-the-bible` The Bible: Canon, Text and Interpretation: 5/5 written, 5 audio, 0 hand-reviewed
- `m03-torah-and-history-of-israel` The Torah and the Story of Israel: 5/5 written, 5 audio, 0 hand-reviewed
- `m04-poetry-wisdom-and-prophets` Poetry, Wisdom and the Prophets: 5/5 written, 5 audio, 0 hand-reviewed
- `m05-gospels-and-jesus` The Gospels and the Life of Jesus: 5/5 written, 5 audio, 0 hand-reviewed
- `m06-acts-and-letters` Acts and the Letters: 6/6 written, 6 audio, 0 hand-reviewed
- `m07-creeds-and-councils` The Historic Creeds and Councils: 6/6 written, 6 audio, 0 hand-reviewed
- `m08-god-and-creation` God, Creation and Humanity: 5/5 written, 5 audio, 0 hand-reviewed
- `m09-christ-and-salvation` Christ and Salvation: 5/5 written, 5 audio, 0 hand-reviewed
- `m10-spirit-church-and-last-things` The Spirit, the Church and Last Things: 6/6 written, 6 audio, 0 hand-reviewed
- `m11-church-history` Church History: 6/6 written, 6 audio, 0 hand-reviewed
- `m12-apologetics-and-ethics` Apologetics and Christian Ethics: 6/6 written, 6 audio, 0 hand-reviewed

**Mathematics**

- `m01-numbers-and-mathematical-thinking` Numbers and Mathematical Thinking: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-algebraic-expressions` Algebraic Expressions: 6/6 written, 6 audio, 6 hand-reviewed
- `m03-equations-and-inequalities` Equations and Inequalities: 6/6 written, 6 audio, 6 hand-reviewed
- `m04-coordinates-and-lines` Coordinates and Lines: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-functions` Functions: 6/6 written, 6 audio, 6 hand-reviewed
- `m06-polynomial-and-rational-functions` Polynomial and Rational Functions: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-exponential-and-logarithmic-functions` Exponential and Logarithmic Functions: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-trigonometric-functions` Trigonometric Functions: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-trigonometric-identities-and-applications` Trigonometric Identities and Applications: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-systems-and-conic-sections` Systems of Equations and Conic Sections: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-sequences-counting-and-probability` Sequences, Series, Counting and Probability: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-proof-and-mathematical-reasoning` Proof and Mathematical Reasoning: 5/5 written, 5 audio, 5 hand-reviewed
- `m13-sets-relations-and-functions` Sets, Relations and Functions: 6/6 written, 6 audio, 6 hand-reviewed
- `m14-counting-and-combinatorics` Counting and Combinatorics: 6/6 written, 6 audio, 6 hand-reviewed
- `m15-graph-theory` Graph Theory: 6/6 written, 6 audio, 6 hand-reviewed
- `m16-number-theory-and-cryptography` Number Theory and Cryptography: 6/6 written, 6 audio, 6 hand-reviewed
- `m17-logic-and-quantifiers` Logic and Quantifiers: 6/6 written, 6 audio, 6 hand-reviewed
- `m18-induction-recursion-and-growth` Induction, Recursion and Growth: 6/6 written, 6 audio, 6 hand-reviewed

**Psychology**

- `m01-psychology-as-a-science` Psychology as a Science: 6/6 written, 6 audio, 6 hand-reviewed
- `m02-biology-of-behavior` The Biology of Behavior: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-states-of-consciousness` States of Consciousness: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-sensation-and-perception` Sensation and Perception: 6/6 written, 6 audio, 6 hand-reviewed
- `m05-learning-and-memory` Learning and Memory: 6/6 written, 6 audio, 6 hand-reviewed
- `m06-thinking-language-and-intelligence` Thinking, Language and Intelligence: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-lifespan-development` Lifespan Development: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-motivation-emotion-and-stress` Motivation, Emotion and Stress: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-personality` Personality: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-social-psychology` Social Psychology: 6/6 written, 6 audio, 6 hand-reviewed
- `m11-psychological-disorders` Psychological Disorders: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-therapy-and-treatment` Therapy and Treatment: 6/6 written, 6 audio, 6 hand-reviewed

**US History**

- `m01-native-america-and-the-atlantic-world` Native America and the Atlantic World: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-the-english-colonies` The English Colonies: 6/6 written, 6 audio, 6 hand-reviewed
- `m03-the-road-to-revolution` The Road to Revolution: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-creating-a-nation` Creating a Nation: 6/6 written, 6 audio, 6 hand-reviewed
- `m05-markets-democracy-and-reform` Markets, Democracy and Reform: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-expansion-and-sectional-crisis` Expansion and Sectional Crisis: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-civil-war-and-reconstruction` Civil War and Reconstruction: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-the-west-and-the-gilded-age` The West and the Gilded Age: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-populism-empire-and-progressivism` Populism, Empire and Progressivism: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-boom-depression-and-world-war` Boom, Depression and World War: 6/6 written, 6 audio, 6 hand-reviewed
- `m11-cold-war-and-civil-rights` Cold War and Civil Rights: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-recent-america` Recent America: 6/6 written, 6 audio, 6 hand-reviewed

**Chemistry**

- `m01-matter-and-measurement` Matter and Measurement: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-atoms-molecules-and-ions` Atoms, Molecules and Ions: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-moles-and-chemical-reactions` Moles and Chemical Reactions: 6/6 written, 6 audio, 6 hand-reviewed
- `m04-thermochemistry` Thermochemistry: 4/4 written, 4 audio, 4 hand-reviewed
- `m05-electronic-structure-and-periodic-trends` Electronic Structure and Periodic Trends: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-chemical-bonding-and-molecular-shape` Chemical Bonding and Molecular Shape: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-gases` Gases: 4/4 written, 4 audio, 4 hand-reviewed
- `m08-liquids-solids-and-solutions` Liquids, Solids and Solutions: 6/6 written, 6 audio, 6 hand-reviewed
- `m09-reaction-rates-and-equilibrium` Reaction Rates and Equilibrium: 6/6 written, 6 audio, 6 hand-reviewed
- `m10-acids-bases-and-solubility` Acids, Bases and Solubility Equilibria: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-thermodynamics-and-electrochemistry` Thermodynamics and Electrochemistry: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-organic-and-nuclear-chemistry` Organic and Nuclear Chemistry: 6/6 written, 6 audio, 6 hand-reviewed

**Computer Science**

- `m01-computational-thinking-and-history` Computational Thinking and History: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-data-representation-and-compression` Data Representation and Compression: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-how-computers-work` How Computers Work: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-programming-concepts` Programming Concepts in Plain Words: 6/6 written, 6 audio, 6 hand-reviewed
- `m05-algorithms-and-efficiency` Algorithms and Efficiency: 6/6 written, 6 audio, 6 hand-reviewed
- `m06-data-structures` Data Structures: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-limits-of-computation` Limits of Computation: 4/4 written, 4 audio, 4 hand-reviewed
- `m08-networks-and-the-internet` Networks and the Internet: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-security-and-cryptography` Security and Cryptography: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-databases-and-data` Databases and Data: 4/4 written, 4 audio, 4 hand-reviewed
- `m11-software-engineering` Software Engineering: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-artificial-intelligence-and-ethics` Artificial Intelligence and Ethics: 6/6 written, 6 audio, 6 hand-reviewed

**Church History**

- `m01-the-apostolic-church` The Apostolic Church: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-the-church-of-the-martyrs` The Church of the Martyrs: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-constantine-and-the-imperial-church` Constantine and the Imperial Church: 4/4 written, 4 audio, 4 hand-reviewed
- `m04-fathers-councils-and-divisions` Fathers, Councils and Divisions: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-the-early-medieval-church` The Early Medieval Church: 6/6 written, 6 audio, 6 hand-reviewed
- `m06-the-high-medieval-church` The High Medieval Church: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-the-late-medieval-church` The Late Medieval Church: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-the-protestant-reformations` The Protestant Reformations: 6/6 written, 6 audio, 6 hand-reviewed
- `m09-catholic-reform-and-the-confessional-age` Catholic Reform and the Confessional Age: 6/6 written, 6 audio, 6 hand-reviewed
- `m10-enlightenment-revival-and-missions` Enlightenment, Revival and Missions: 6/6 written, 6 audio, 6 hand-reviewed
- `m11-the-church-in-the-modern-world` The Church in the Modern World: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-global-christianity-today` Global Christianity Today: 6/6 written, 6 audio, 6 hand-reviewed

**Calculus**

- `m01-functions-and-limits-foundations` Functions and Limits Foundations: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-limits-and-continuity` Limits and Continuity: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-derivative` The Derivative: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-differentiation-rules` Differentiation Rules: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-applications-of-derivatives` Applications of Derivatives: 6/6 written, 6 audio, 6 hand-reviewed
- `m06-integral` The Integral: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-applications-of-integration` Applications of Integration: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-techniques-of-integration` Techniques of Integration: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-differential-equations` Differential Equations: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-sequences-and-series` Sequences and Series: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-power-series` Power Series: 4/4 written, 4 audio, 4 hand-reviewed
- `m12-parametric-and-polar-curves` Parametric and Polar Curves: 5/5 written, 5 audio, 5 hand-reviewed

**Physics**

- `m01-foundations-of-physical-measurement` Foundations of Physical Measurement: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-motion-in-one-dimension` Motion in One Dimension: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-motion-in-two-dimensions` Motion in Two Dimensions: 4/4 written, 4 audio, 4 hand-reviewed
- `m04-forces-and-newtons-laws` Forces and Newton's Laws: 6/6 written, 6 audio, 6 hand-reviewed
- `m05-work-and-energy` Work and Energy: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-momentum-and-rotational-motion` Momentum and Rotational Motion: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-fluids-and-thermodynamics` Fluids and Thermodynamics: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-oscillations-and-waves` Oscillations and Waves: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-electricity-and-circuits` Electricity and Circuits: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-magnetism-and-electromagnetism` Magnetism and Electromagnetism: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-light-and-optics` Light and Optics: 4/4 written, 4 audio, 4 hand-reviewed
- `m12-modern-physics` Modern Physics: 5/5 written, 5 audio, 5 hand-reviewed

**Statistics**

- `m01-data-samples-and-studies` Data, Samples, and Studies: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-summarizing-and-describing-data` Summarizing and Describing Data: 4/4 written, 4 audio, 4 hand-reviewed
- `m03-foundations-of-probability` Foundations of Probability: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-random-variables-and-probability` Random Variables and Probability Distributions: 6/6 written, 6 audio, 6 hand-reviewed
- `m05-sampling-distributions-and-confidence` Sampling Distributions and Confidence Intervals: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-fundamentals-of-hypothesis-testing` Fundamentals of Hypothesis Testing: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-comparing-groups-and-categorical-data` Comparing Groups and Categorical Data: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-correlation-and-simple-linear-regression` Correlation and Simple Linear Regression: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-analysis-of-variance-and-multiple-regression` Analysis of Variance and Multiple Regression: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-nonparametric-and-resampling-methods` Nonparametric and Resampling Methods: 6/6 written, 6 audio, 6 hand-reviewed
- `m11-bayesian-thinking-and-inference` Bayesian Thinking and Inference: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-study-design-and-statistics-in-practice` Study Design and Statistics in Practice: 5/5 written, 5 audio, 5 hand-reviewed

**Philosophy**

- `m01-doing-philosophy` Doing Philosophy: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-ancient-greek-and-roman-philosophy` Ancient Greek and Roman Philosophy: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-classical-indian-and-chinese-philosophy` Classical Indian and Chinese Philosophy: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-medieval-philosophy` Medieval Philosophy: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-early-modern-philosophy` Early Modern Philosophy: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-late-modern-and-contemporary-philosophy` Late Modern and Contemporary Philosophy: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-epistemology-and-the-limits-of-knowledge` Epistemology and the Limits of Knowledge: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-metaphysics-and-the-nature-of-reality` Metaphysics and the Nature of Reality: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-philosophy-of-mind` Philosophy of Mind: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-philosophy-of-religion` Philosophy of Religion: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-ethics-and-political-philosophy` Ethics and Political Philosophy: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-science-art-and-open-questions` Science, Art, and Open Questions: 5/5 written, 5 audio, 5 hand-reviewed

**Astronomy**

- `m01-sky-and-celestial-motions` The Sky and Celestial Motions: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-history-of-astronomy` The History of Astronomy: 6/6 written, 6 audio, 6 hand-reviewed
- `m03-gravity-and-orbits` Gravity and Orbits: 4/4 written, 4 audio, 4 hand-reviewed
- `m04-light-and-telescopes` Light and Telescopes: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-inner-solar-system` The Inner Solar System: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-outer-solar-system-and-small-worlds` The Outer Solar System and Small Worlds: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-sun-our-star` The Sun, Our Star: 4/4 written, 4 audio, 4 hand-reviewed
- `m08-measuring-the-stars` Measuring the Stars: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-star-birth-and-planetary-systems` Star Birth and Planetary Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-lives-and-deaths-of-stars` The Lives and Deaths of Stars: 6/6 written, 6 audio, 6 hand-reviewed
- `m11-milky-way-and-other-galaxies` The Milky Way and Other Galaxies: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-cosmology-and-life-in-the-universe` Cosmology and Life in the Universe: 5/5 written, 5 audio, 5 hand-reviewed

**Anatomy & Physiology**

- `m01-foundations-of-body-organization` Foundations of Body Organization and Homeostasis: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-cellular-architecture-and-tissue-types` Cellular Architecture and Tissue Types: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-integumentary-system-and-bone-histology` The Integumentary System and Bone Histology: 6/6 written, 6 audio, 6 hand-reviewed
- `m04-skeletal-system-and-articulations` The Skeletal System and Articulations: 4/4 written, 4 audio, 4 hand-reviewed
- `m05-muscle-tissue-and-systemic-muscular-action` Muscle Tissue and Systemic Muscular Action: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-nervous-tissue-and-the-central-nervous` Nervous Tissue and the Central Nervous System: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-peripheral-nervous-system-and-special-senses` Peripheral Nervous System and Special Senses: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-endocrine-system-and-blood-composition` Endocrine System and Blood Composition: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-cardiovascular-system-and-hemodynamics` Cardiovascular System and Hemodynamics: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-lymphatic-system-and-immune-defenses` Lymphatic System and Immune Defenses: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-respiratory-and-digestive-systems` Respiratory and Digestive Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-urinary-system-fluids-reproduction` Urinary System, Fluids, Reproduction, and Development: 5/5 written, 5 audio, 5 hand-reviewed

**Logic**

- `m01-arguments-and-validity` Arguments and Validity: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-propositional-logic` Propositional Logic: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-natural-deduction` Natural Deduction: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-checking-arguments` Checking Arguments: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-predicate-logic` Predicate Logic: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-quantified-reasoning` Quantified Reasoning: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-informal-fallacies-i` Informal Fallacies I: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-informal-fallacies-ii` Informal Fallacies II: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-inductive-reasoning-and-probability` Inductive Reasoning and Probability: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-causal-reasoning` Causal Reasoning: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-formal-systems-and-their-limits` Formal Systems and Their Limits: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-evaluating-everyday-arguments` Evaluating Everyday Arguments: 5/5 written, 5 audio, 5 hand-reviewed

**Artificial Intelligence**

- `m01-defining-artificial-intelligence` Defining Artificial Intelligence: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-search-and-problem-solving` Search and Problem Solving: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-knowledge-and-reasoning` Knowledge and Reasoning: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-foundations-of-machine-learning` Foundations of Machine Learning: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-linear-models-and-optimization` Linear Models and Optimization: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-artificial-neural-networks` Artificial Neural Networks: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-specialized-deep-learning-architectures` Specialized Deep Learning Architectures: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-large-language-models` Large Language Models: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-advanced-reinforcement-learning` Advanced Reinforcement Learning: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-evaluation-and-performance-metrics` Evaluation and Performance Metrics: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-ethics-safety-and-society` Ethics Safety and Society: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-future-of-ai` The Future of AI: 5/5 written, 5 audio, 5 hand-reviewed

**Geology**

- `m01-earth-as-a-system` Earth as a System: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-minerals` Minerals: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-igneous-rocks` Igneous Rocks: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-sedimentary-rocks` Sedimentary Rocks: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-metamorphic-rocks` Metamorphic Rocks: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-deep-time` Deep Time: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-plate-tectonics-evidence` Plate Tectonics Evidence: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-plate-boundaries` Plate Boundaries: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-earthquakes` Earthquakes: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-volcanoes` Volcanoes: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-surface-processes` Surface Processes: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone` Capstone: 5/5 written, 5 audio, 5 hand-reviewed

**Environmental Science**

- `m01-systems-and-sustainability` Systems and Sustainability: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-ecology-basics` Ecology Basics: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-biogeochemical-cycles` Biogeochemical Cycles: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-energy-resources` Energy Resources: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-water-resources` Water Resources: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-soil-and-land-use` Soil and Land Use: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-biodiversity-loss` Biodiversity Loss: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-pollution` Pollution: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-climate-science` Climate Science: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-climate-impacts-and-adaptation` Climate Impacts and Adaptation: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-environmental-policy-and-economics` Environmental Policy and Economics: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone` Capstone: 5/5 written, 5 audio, 5 hand-reviewed

**Medicine Basics**

- `m01-defining-health-and-disease` Defining Health and Disease: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-immunity-and-inflammation` Immunity and Inflammation: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-infectious-diseases` Infectious Diseases: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-chronic-disease` Chronic Disease: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-genetics-and-disease` Genetics and Disease: 4/4 written, 4 audio, 4 hand-reviewed
- `m06-how-doctors-diagnose` How Doctors Diagnose: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-imaging-and-laboratory-tests` Imaging and Laboratory Tests: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-medical-treatments` Medical Treatments: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-how-treatments-are-tested` How Treatments Are Tested: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-medical-evidence` Medical Evidence: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-health-systems-and-ethics` Health Systems and Ethics: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-thinking` Capstone Thinking: 5/5 written, 5 audio, 5 hand-reviewed

**Nutrition**

- `m01-foundations-of-nutrients-and-energy` Foundations of Nutrients and Energy: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-carbohydrates-and-fiber` Carbohydrates and Fiber: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-proteins-and-amino-acids` Proteins and Amino Acids: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-lipids-and-essential-fats` Lipids and Essential Fats: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-world-of-vitamins` The World of Vitamins: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-minerals-and-hydration` Minerals and Hydration: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-digestion-and-the-microbiome` Digestion and the Microbiome: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-energy-balance-and-metabolism` Energy Balance and Metabolism: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-evaluating-dietary-patterns` Evaluating Dietary Patterns: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-interpreting-nutrition-science` Interpreting Nutrition Science: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-nutrition-through-the-lifespan` Nutrition Through the Lifespan: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-synthesis-and-future-directions` Synthesis and Future Directions: 5/5 written, 5 audio, 5 hand-reviewed

**Public Health**

- `m01-foundations-of-public-health` Foundations of Public Health: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-epidemiology-fundamentals` Epidemiology Fundamentals: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-measuring-population-health` Measuring Population Health: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-understanding-causality` Understanding Causality: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-infectious-disease-control` Infectious Disease Control: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-immunization-and-vaccines` Immunization and Vaccines: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-chronic-disease-prevention` Chronic Disease Prevention: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-environmental-health` Environmental Health: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-social-determinants-of-health` Social Determinants of Health: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-health-systems-and-policy` Health Systems and Policy: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-global-health-and-emergencies` Global Health and Emergencies: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-evaluating-public-health` Evaluating Public Health: 5/5 written, 5 audio, 5 hand-reviewed

**Sociology**

- `m01-sociological-perspective` The Sociological Perspective: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-sociological-research-methods` Sociological Research Methods: 6/6 written, 6 audio, 6 hand-reviewed
- `m03-culture-and-society` Culture and Society: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-socialization-and-the-self` Socialization and the Self: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-groups-and-organizations` Groups and Organizations: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-deviance-and-social-control` Deviance and Social Control: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-social-stratification` Social Stratification: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-race-and-ethnicity` Race and Ethnicity: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-gender-and-sexuality` Gender and Sexuality: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-family-and-kinship` Family and Kinship: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-religion-education-and-economy` Religion Education and Economy: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-social-change-and-globalization` Social Change and Globalization: 5/5 written, 5 audio, 5 hand-reviewed

**Political Science**

- `m01-foundations-of-political-power` Foundations of Political Power: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-concept-of-the-state` The Concept of the State: 4/4 written, 4 audio, 4 hand-reviewed
- `m03-political-systems-and-regimes` Political Systems and Regimes: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-constitutions-and-rule-of-law` Constitutions and Rule of Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-electoral-systems-and-outcomes` Electoral Systems and Outcomes: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-parties-and-interest-groups` Parties and Interest Groups: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-public-opinion-and-voting` Public Opinion and Voting: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-political-economy` Political Economy: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-federalism-and-local-government` Federalism and Local Government: 4/4 written, 4 audio, 4 hand-reviewed
- `m10-international-relations-basics` International Relations Basics: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-comparative-politics-and-development` Comparative Politics and Development: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-evaluating-political-claims` Capstone Evaluating Political Claims: 4/4 written, 4 audio, 4 hand-reviewed

**Law Basics**

- `m01-foundations-and-sources-of-law` Foundations and Sources of Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-court-system-and-procedure` The Court System and Procedure: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-legal-reasoning-and-interpretation` Legal Reasoning and Interpretation: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-contract-formation` Contract Formation: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-contract-performance-and-remedies` Contract Performance and Remedies: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-law-of-torts` The Law of Torts: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-property-law` Property Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-criminal-law-and-process` Criminal Law and Process: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-constitutional-law` Constitutional Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-civil-rights-and-equal-protection` Civil Rights and Equal Protection: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-business-and-employment-law` Business and Employment Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-in-legal-thinking` Capstone in Legal Thinking: 5/5 written, 5 audio, 5 hand-reviewed

**Geography**

- `m01-foundations-of-geography` Foundations of Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-maps-and-spatial-data` Maps and Spatial Data: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-earths-physical-systems` Earths Physical Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-landforms-and-landscapes` Landforms and Landscapes: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-biogeography` Biogeography: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-population-geography` Population Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-urban-geography` Urban Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-economic-geography` Economic Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-cultural-geography` Cultural Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-political-geography` Political Geography: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-human-environment-interaction` Human Environment Interaction: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-regional-case-study` Regional Case Study: 5/5 written, 5 audio, 5 hand-reviewed

**Linguistics**

- `m01-what-language-is` What Language Is: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-phonetics` Phonetics: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-phonology` Phonology: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-morphology` Morphology: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-syntax-i` Syntax I: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-syntax-ii` Syntax II: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-semantics` Semantics: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-pragmatics` Pragmatics: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-language-acquisition` Language Acquisition: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-language-variation` Language Variation: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-language-change` Language Change: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone` Capstone: 5/5 written, 5 audio, 5 hand-reviewed

**Accounting**

- `m01-foundations-of-accounting` The Foundations of Accounting: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-recording-business-transactions` Recording Business Transactions: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-adjusting-process` The Adjusting Process: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-income-statement` The Income Statement: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-balance-sheet` The Balance Sheet: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-statement-of-cash-flows` The Statement of Cash Flows: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-inventory-and-cost-management` Inventory and Cost Management: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-receivables-and-payables` Receivables and Payables: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-long-lived-assets` Long Lived Assets: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-financial-statement-analysis` Financial Statement Analysis: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-management-accounting-foundations` Management Accounting Foundations: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-interpreting-the-financial-story` Interpreting the Financial Story: 5/5 written, 5 audio, 5 hand-reviewed

**Finance**

- `m01-foundations-of-financial-systems` Foundations of Financial Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-time-value-of-money` Time Value of Money: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-interest-rates-and-bonds` Interest Rates and Bonds: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-quantifying-risk-and-return` Quantifying Risk and Return: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-power-of-diversification` The Power of Diversification: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-principles-of-equity-valuation` Principles of Equity Valuation: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-capital-budgeting-decisions` Capital Budgeting Decisions: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-corporate-capital-structure` Corporate Capital Structure: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-financial-markets-and-institutions` Financial Markets and Institutions: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-efficiency-and-behavioral-finance` Efficiency and Behavioral Finance: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-personal-finance-foundations` Personal Finance Foundations: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-financial-thinking` Capstone Financial Thinking: 5/5 written, 5 audio, 5 hand-reviewed

**Business Management**

- `m01-foundations-of-management` Foundations of Management: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-organizational-structure` Organizational Structure: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-strategic-management` Strategic Management: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-business-models-and-value` Business Models and Value: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-operations-and-process-management` Operations and Process Management: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-marketing-management` Marketing Management: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-human-resource-management` Human Resource Management: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-leadership-and-team-dynamics` Leadership and Team Dynamics: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-managerial-decision-making` Managerial Decision Making: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-organizational-culture-and-change` Organizational Culture and Change: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-ethics-governance-and-responsibility` Ethics Governance and Responsibility: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-integrated-organizational-management` Integrated Organizational Management: 5/5 written, 5 audio, 5 hand-reviewed

**Ancient Civilizations**

- `m01-foundations-of-ancient-history` Foundations of Ancient History: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-mesopotamia-and-the-fertile-crescent` Mesopotamia and the Fertile Crescent: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-gift-of-the-nile` The Gift of the Nile: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-indus-valley-civilization` The Indus Valley Civilization: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-early-dynastic-china` Early Dynastic China: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-world-of-the-greek-city-states` The World of the Greek City States: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-persian-empire` The Persian Empire: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-roman-republic` The Roman Republic: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-roman-empire` The Roman Empire: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-ancient-india-beyond-the-indus` Ancient India Beyond the Indus: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-civilizations-of-the-ancient-americas` Civilizations of the Ancient Americas: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-comparative-history-and-legacy` Comparative History and Legacy: 5/5 written, 5 audio, 5 hand-reviewed

**Ethics**

- `m01-nature-of-ethics` The Nature of Ethics: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-relativism-and-universalism` Relativism and Universalism: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-divine-command-and-natural-law` Divine Command and Natural Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-kantian-ethics-and-deontology` Kantian Ethics and Deontology: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-consequentialism-and-utilitarianism` Consequentialism and Utilitarianism: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-virtue-ethics` Virtue Ethics: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-contractualism-and-fairness` Contractualism and Fairness: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-applied-ethics-of-life` Applied Ethics of Life: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-animals-and-the-environment` Animals and the Environment: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-justice-and-global-poverty` Justice and Global Poverty: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-ethics-of-emerging-technology` Ethics of Emerging Technology: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-in-moral-reasoning` Capstone in Moral Reasoning: 5/5 written, 5 audio, 5 hand-reviewed

**Literature**

- `m01-foundations-of-literary-analysis` Foundations of Literary Analysis: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-epic-tradition` The Epic Tradition: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-greek-drama-and-performance` Greek Drama and Performance: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-classical-and-medieval-masterworks` Classical and Medieval Masterworks: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-renaissance-drama-and-shakespeare` Renaissance Drama and Shakespeare: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-rise-of-the-novel` The Rise of the Novel: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-romanticism-and-the-self` Romanticism and the Self: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-nineteenth-century-social-novel` The Nineteenth Century Social Novel: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-modernism-and-the-fragmented-mind` Modernism and the Fragmented Mind: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-twentieth-century-world-literature` Twentieth Century World Literature: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-poetry-across-the-ages` Poetry Across the Ages: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-in-literary-theory` Capstone in Literary Theory: 5/5 written, 5 audio, 5 hand-reviewed

**Art History**

- `m01-visual-analysis-and-foundations` Visual Analysis and Foundations: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-prehistoric-art-and-origins` Prehistoric Art and Origins: 4/4 written, 4 audio, 4 hand-reviewed
- `m03-ancient-egypt-and-mesopotamia` Ancient Egypt and Mesopotamia: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-greek-art-and-idealism` Greek Art and Idealism: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-roman-art-and-engineering` Roman Art and Engineering: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-byzantine-and-medieval-art` Byzantine and Medieval Art: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-renaissance-revolution` The Renaissance Revolution: 6/6 written, 6 audio, 6 hand-reviewed
- `m08-baroque-and-dutch-painting` Baroque and Dutch Painting: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-long-nineteenth-century` The Long Nineteenth Century: 4/4 written, 4 audio, 4 hand-reviewed
- `m10-impressionism-and-post-impressionism` Impressionism and Post-Impressionism: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-modern-and-contemporary-art` Modern and Contemporary Art: 6/6 written, 6 audio, 6 hand-reviewed
- `m12-capstone-art-and-society` Capstone: Art and Society: 4/4 written, 4 audio, 4 hand-reviewed

**Music Theory**

- `m01-sound-and-pitch` Sound and Pitch: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-scales-and-keys` Scales and Keys: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-intervals` Intervals: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-rhythm-and-meter` Rhythm and Meter: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-chords` Chords: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-harmony-and-function` Harmony and Function: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-voice-leading` Voice Leading: 4/4 written, 4 audio, 4 hand-reviewed
- `m08-melody-and-phrase` Melody and Phrase: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-form` Form: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-modes-and-other-systems` Modes and Other Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-twentieth-century-approaches` Twentieth Century Approaches: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone` Capstone: 5/5 written, 5 audio, 5 hand-reviewed

**Rhetoric & Writing**

- `m01-rhetorical-situation` The Rhetorical Situation: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-three-appeals` The Three Appeals: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-five-canons` The Five Canons: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-toulmin-model` The Toulmin Model: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-evidence-and-sources` Evidence And Sources: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-clarity-and-style` Clarity And Style: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-paragraphs-and-organization` Paragraphs And Organization: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-writing-for-different-audiences` Writing For Different Audiences: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-persuasive-writing-techniques` Persuasive Writing Techniques: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-revision-and-feedback` Revision And Feedback: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-speaking-and-presenting` Speaking And Presenting: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-project` Capstone Project: 4/4 written, 4 audio, 4 hand-reviewed

**Latin**

- `m01-latin-alphabet-and-pronunciation` Latin Alphabet and Pronunciation: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-nouns-cases-and-first-declension` Nouns, Cases, and First Declension: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-second-declension-and-adjective-agreement` Second Declension and Adjective Agreement: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-present-tense-verbs-and-conjugations` Present Tense Verbs and Conjugations: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-third-declension-nouns-and-irregular` Third Declension Nouns and Irregular Patterns: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-imperfect-future-and-perfect-tenses` Imperfect Future and Perfect Tenses: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-pronouns-and-demonstratives` Pronouns and Demonstratives: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-infinitives-indirect-statement` Infinitives Indirect Statement and Subordinate Clauses: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-participles-and-the-ablative-absolute` Participles and the Ablative Absolute: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-subjunctive-mood-clauses-and-conditionals` The Subjunctive Mood Clauses and Conditionals: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-reading-latin-prose-in-original-context` Reading Latin Prose in Original Context: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-latins-legacy-in-english-law-and-church` Latins Legacy in English Law and Church: 5/5 written, 5 audio, 5 hand-reviewed

**Koine Greek**

- `m01-alphabet-and-pronunciation` The Alphabet and Pronunciation: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-first-and-second-declension-nouns` First and Second Declension Nouns: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-present-and-imperfect-tenses` Present and Imperfect Tenses: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-aorist-and-future-tenses` The Aorist and Future Tenses: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-third-declension-nouns-and-adjectives` Third Declension Nouns and Adjectives: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-pronouns-and-prepositions` Pronouns and Prepositions: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-middle-and-passive-voices` Middle and Passive Voices: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-participles-and-common-constructions` Participles and Common Constructions: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-subjunctive-and-imperative-moods` The Subjunctive and Imperative Moods: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-relative-clauses-and-advanced-syntax` Relative Clauses and Advanced Syntax: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-reading-short-passages-from-john` Reading Short Passages from John: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-impact-and-exegetical-tools` Impact and Exegetical Tools: 5/5 written, 5 audio, 5 hand-reviewed

**Biblical Hebrew**

- `m01-consonants-and-transliteration` The Consonants and Transliteration: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-vowels-pointing-and-syllabification` Vowels, Pointing, and Syllabification: 6/6 written, 6 audio, 6 hand-reviewed
- `m03-nouns-gender-number-and-articles` Nouns, Gender, Number, and Articles: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-adjectives-and-noun-phrases` Adjectives and Noun Phrases: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-qal-stem-perfect-and-imperfect` The Qal Stem Perfect and Imperfect: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-derived-verbal-stems-overview` Derived Verbal Stems Overview: 6/6 written, 6 audio, 6 hand-reviewed
- `m07-pronouns-and-pronominal-suffixes` Pronouns and Pronominal Suffixes: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-prepositions-and-the-construct-chain` Prepositions and the Construct Chain: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-waw-consecutive-and-narrative-time` The Waw-Consecutive and Narrative Time: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-clause-types-and-word-order` Clause Types and Word Order: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-reading-genesis-one-in-transliteration` Reading Genesis One in Transliteration: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-grammar-lexicons-and-reference-tools` Grammar, Lexicons, and Reference Tools: 5/5 written, 5 audio, 5 hand-reviewed

**Christian Apologetics**

- `m01-what-apologetics-is` What Apologetics Is: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-arguments-for-gods-existence` Arguments for God's Existence: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-moral-argument-and-evil` The Moral Argument and Evil: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-reliability-of-the-new-testament` Reliability of the New Testament: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-resurrection-of-jesus` The Resurrection of Jesus: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-miracles-and-natural-law` Miracles and Natural Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-science-and-faith` Science and Faith: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-religious-experience-and-pluralism` Religious Experience and Pluralism: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-christian-ethics-and-public-life` Christian Ethics and Public Life: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-responding-to-objections` Responding to Objections: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-apologetics-in-history` Apologetics in History: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-argument-evaluation-and-charity` Argument Evaluation and Charity: 5/5 written, 5 audio, 5 hand-reviewed

**World Religions**

- `m01-defining-and-studying-religion` Defining and Studying Religion: 4/4 written, 4 audio, 4 hand-reviewed
- `m02-foundations-of-hinduism` Foundations of Hinduism: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-buddhist-core-and-traditions` Buddhist Core and Traditions: 6/6 written, 6 audio, 6 hand-reviewed
- `m04-sacred-history-and-practices-of-judaism` Sacred History and Practices of Judaism: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-core-beliefs-and-history-of-christianity` Core Beliefs and History of Christianity: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-islamic-faith-and-life` Islamic Faith and Life: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-foundations-of-sikhism` Foundations of Sikhism: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-chinese-religious-traditions` Chinese Religious Traditions: 4/4 written, 4 audio, 4 hand-reviewed
- `m09-indigenous-sacred-traditions` Indigenous Sacred Traditions: 4/4 written, 4 audio, 4 hand-reviewed
- `m10-secular-worldviews-and-new-religious` Secular Worldviews and New Religious Movements: 4/4 written, 4 audio, 4 hand-reviewed
- `m11-religion-and-society` Religion and Society: 4/4 written, 4 audio, 4 hand-reviewed
- `m12-comparative-religion-and-global-dialogue` Comparative Religion and Global Dialogue: 4/4 written, 4 audio, 4 hand-reviewed

**Engineering Basics**

- `m01-foundations-of-engineering` Foundations of Engineering: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-units-and-dimensional-analysis` Units and Dimensional Analysis: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-statics-and-force-equilibrium` Statics and Force Equilibrium: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-materials-and-mechanics` Materials and Mechanics: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-beams-and-structural-systems` Beams and Structural Systems: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-fluid-mechanics-foundations` Fluid Mechanics Foundations: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-thermodynamics-and-heat-transfer` Thermodynamics and Heat Transfer: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-dynamics-and-motion` Dynamics and Motion: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-fundamentals-of-electrical-engineering` Fundamentals of Electrical Engineering: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-engineering-design-process` The Engineering Design Process: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-safety-reliability-and-risk` Safety, Reliability, and Risk: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-system-engineering-capstone` System Engineering Capstone: 5/5 written, 5 audio, 5 hand-reviewed

**Electronics**

- `m01-electric-charge-current-and-voltage` Electric Charge, Current, and Voltage: 5/5 written, 5 audio, 5 hand-reviewed
- `m02-resistance-and-ohms-law` Resistance and Ohm's Law: 5/5 written, 5 audio, 5 hand-reviewed
- `m03-kirchhoffs-circuit-laws` Kirchhoff's Circuit Laws: 5/5 written, 5 audio, 5 hand-reviewed
- `m04-capacitors-and-inductors` Capacitors and Inductors: 5/5 written, 5 audio, 5 hand-reviewed
- `m05-alternating-current-fundamentals` Alternating Current Fundamentals: 5/5 written, 5 audio, 5 hand-reviewed
- `m06-semiconductor-diodes` Semiconductor Diodes: 5/5 written, 5 audio, 5 hand-reviewed
- `m07-transistors-for-switching-and-amplification` Transistors for Switching and Amplification: 5/5 written, 5 audio, 5 hand-reviewed
- `m08-operational-amplifier-foundations` Operational Amplifier Foundations: 5/5 written, 5 audio, 5 hand-reviewed
- `m09-digital-electronics-and-logic-gates` Digital Electronics and Logic Gates: 5/5 written, 5 audio, 5 hand-reviewed
- `m10-sensors-and-signal-processing` Sensors and Signal Processing: 5/5 written, 5 audio, 5 hand-reviewed
- `m11-power-electronics-and-energy-storage` Power Electronics and Energy Storage: 5/5 written, 5 audio, 5 hand-reviewed
- `m12-capstone-device-deconstruction` Capstone Device Deconstruction: 5/5 written, 5 audio, 5 hand-reviewed
<!-- /STATUS-TABLE -->

## How to resume

Everything is resumable. Finished lessons are skipped and audio re-renders only when text changes.
See `pipeline/README.md` for details.

```sh
cd ~/Downloads/subject-mastery-build
P="$SM_REPO/pipeline"
W=~/Downloads/subject-mastery-build/work            # local mirror (Drive can stall reads)
cp "$P"/*.py $W/pipeline/ && python3 -B $W/pipeline/sync_content.py pull
cd $W && SM_CONTENT_DIR=$W/content python3 -B pipeline/write_lessons.py --wait-hours 12   # next lessons
SM_CONTENT_DIR=$W/content python3 -B pipeline/write_lessons.py --rereview-weak             # stronger 2nd review
SM_CONTENT_DIR=$W/content python3 -B pipeline/check_quotes.py                              # Bible quotes vs KJV/WEB/ASV
SM_CONTENT_DIR=$W/content python3 -B pipeline/tts.py                                       # audio
SM_CONTENT_DIR=$W/content python3 -B pipeline/build.py                                     # dist/
python3 -B pipeline/sync_content.py push                                                   # mirror -> repo
```

Free quotas reset daily. Gemini resets at midnight Pacific; Groq and OpenRouter use rolling windows.
`python3 pipeline/llm.py state` shows which models are cooling down and why.

## Outlines (hand-reviewed)

All four outlines were generated by Gemini (`gemini-3.5-flash` for Economics and Biology,
`gemini-3-flash-preview` for World History and Theology). Each was then reviewed and edited by
hand on 2026-10-02. The edit is recorded in `archive/2026-10-02_hand_edit_outlines.py`, and the
untouched LLM outlines are in `~/Downloads/subject-mastery-build/logs/content-outline-llm-original/`.
Main changes:

- **Economics:** lesson 1 widened to "the economic way of thinking" (models, the margin,
  positive/normative). Comparative advantage moved out of module 1, which now has
  "Specialization, Trade and Markets", so it is not taught twice. Elasticity applications were
  moved before utility. Environmental policy now follows negative externalities. Exchange
  rates moved to the international module. A "Financial Markets" lesson was added. Behavioral
  economics is no longer duplicated in the capstone, which has "Institutions and Economic
  Development" instead.
- **Biology:** macromolecules were split into two lessons. Cytoskeleton/junctions, cell
  signaling, cell-cycle control and cancer were added. Respiratory and circulatory systems were
  split apart.
- **World History:** "West vs East" classical modules were regrouped (Mediterranean and Persia;
  Asia, Africa and the Americas). Added: Judaism and the rise of Christianity, classical Asian
  religions and philosophies, Japan/Korea/Southeast Asia, the medieval church and Crusades,
  Renaissance Europe, conquest of the Americas, industrial society and ideologies, and Qing
  decline and the Opium Wars, so the story is not Europe-only and not religion-blind.
- **Theology:** reordered to follow the SOURCES.md suggested path. Added: Paul's life and
  mission, the Rule of Faith and early controversies, Reformation-era confessions, grace,
  election and free will (Augustine/Pelagius, Calvinist/Arminian), sanctification, resurrection
  and new creation, medieval church and scholasticism, and the problem of evil (moved out of the
  doctrine of creation). "Justification across the traditions" now includes Orthodox theosis.

Totals: Economics 12 modules / 61 lessons, Biology 12 / 61, World History 12 / 63,
Theology 12 / 65 (250 lessons).

## Voice choice (2026-10-02)

The A/B test ran on two finished lessons with `tts.py compare`. Intelligibility was measured by
transcribing each render with Groq's free Whisper large-v3 and computing the word error rate
against the script.

| Voice | Theology lesson WER | Economics lesson WER | Render speed |
|---|---|---|---|
| en_US-ryan-high | 3.5% | 1.6% | 2.8 to 3.9x realtime (about 2 min per lesson) |
| **en_US-lessac-medium** | **2.8%** | **1.5%** | **20 to 29x realtime (about 15 s per lesson)** |

**Chosen: `en_US-lessac-medium`.** It was at least as intelligible on both lessons and renders
about 7x faster. That is what makes a few hundred lessons practical on this 8 GB Mac. A human
has not yet listened to compare naturalness. ryan-high may sound richer, and `--voice
en_US-ryan-high` re-renders everything if Daniel prefers it. Pace is `length_scale 1.15`, which
measured about 160 words per minute including pauses. The player's rate control can go faster.

## Quality notes: what the automation gets wrong

Claude read all 250 lessons in full on 2026-10-02 and corrected 211 of them. Most fixes are small (a date, a
number, a missing caveat), but many are real errors a learner would have absorbed. Every fix is listed below with
the reason. The patterns:

- **Groq gpt-oss drafts reviewed by Groq Qwen were the worst.** They had wrong prehistoric
  dates, invented attributions to named scholars, anachronisms (clay tablets before writing,
  Neolithic watermills), and Bible verses misquoted or misattributed. One theology lesson
  attributed "I and my Father are one" to the Father and cited "Mark thirty-one". It was deleted
  and regenerated.
- **A reviewer can make a lesson worse.** gpt-oss "corrected" the textbook definition of
  opportunity cost into a wrong one, and the reviser applied it. The prompts now tell reviewers
  to flag only certain errors and tell revisers that the editor can be wrong.
- **Flash-lite reviewers pass everything** (0 issues), so lite and Qwen reviews count as
  "weak". `write_lessons.py --rereview-weak` gives those lessons a second review later.
- Routing since 12:15: drafts come from Gemini (full flash, then flash-lite), reviews from a
  different model family (gpt-oss for Gemini drafts, full Gemini for others), and revisions
  from Gemini.
- **The late flash-lite drafts were no better.** Modules 11 and 12 (drafted by Gemini flash-lite, reviewed by
  OpenRouter nemotron or Gemini flash) still needed fixes in nearly every lesson. Examples: an arithmetic slip
  (a 40-point rise called "40 percent"), the July 1914 crisis in the wrong order, "most scholars use" the
  minimal-facts method (it is one apologist's method), Nuremberg credited with prosecuting genocide, Quakers
  called Anabaptists, Luther credited with Calvin's view of the intermediate state, and a garbled "incense to
  anvil the emperor". Recurring kinds: invented precision (rates, death tolls given as one number), one school
  or tradition caricatured, schools named for views they do not hold, and one-sided claims without the main
  counter-view.
- **Bible paraphrases labelled as a translation** were the most common theology fault: about 18 passages in 11 lessons.
  `check_quotes.py` verifies every quoted passage word for word against the real KJV/WEB/ASV text from
  ebible.org, and its NOQUOTE check now flags any sentence that names a translation plus a verse (or says
  "says", "writes" and so on) without quotation marks. Paraphrases that name no translation are still not
  checked.
- **Spelled-out years.** `write_lessons.py` turns "in fifteen forty-six" into "1546" when it saves a lesson.
  Older lessons were normalized in one pass on 2026-10-02 (16 files; the speech text, and therefore the audio,
  is identical). `tts.py` now reads "June 28, 1914" as "June twenty-eighth".

<!-- HAND-EDITS -->
### Hand edits (0)



<details><summary>All hand-reviewed lessons (0), read in full by Claude (dates and method in docs/EXPERT_REVIEW.md); --rereview-weak skips these</summary>



</details>
<!-- /HAND-EDITS -->

## Known issues and next steps

<!-- NEXT-STEPS -->
**Done:** 4 subjects, 48 modules, 250 lessons, all with text and audio. `build.py` produces `dist/` and
re-validates it, and `check_quotes.py` passes. See the table at the top for the numbers.

**Not done, or not verified:**

1. **No human has listened to the audio.** The voice was chosen on measured intelligibility (Whisper WER) and
   speed, not on taste. Before launch, someone should listen to a few lessons per subject. Check names
   (Kenyatta, Cerularius, al-Ghazali), Bible references, and the overall pace. To switch voices, run
   `tts.py --voice en_US-ryan-high --force`, which would take 8 hours or more on this Mac.
2. **The review was done by Claude, not by a subject expert.** It caught many errors, but subtle ones surely
   remain. Ask an expert to spot-check before the subjects are promoted. The priorities are Theology (fairness
   to each tradition, orthodoxy) and History (numbers, death tolls, dates).
3. **The automated reviews were weak.** Most were done by flash-lite or a free OpenRouter model. `--rereview-weak`
   now skips every lesson because all 250 are hand-reviewed. To get a second machine pass anyway, empty
   `logs/hand_reviewed.txt`. The point would be for a strong model to re-check for anything Claude missed. Treat
   its suggestions as flags to verify, never as auto-edits.
4. **Bible quotations:** the 45 quoted passages are exact. Unquoted allusions with a reference ("Paul writes in
   Romans 8 that...") are paraphrase by design and are not checked.
5. **Free-tier limits:** GitHub Models returns a stub and is skipped. Gemini daily quotas and 503s were the main
   pacing limit. Writing all 250 lessons took about six and a half hours of wall time (11:04 to 17:29), much of it waiting on quotas.
6. **Google Drive stalls:** reads of this folder sometimes block for minutes. Long runs therefore use the local
   mirror in `~/Downloads/subject-mastery-build/work`, and `sync_content.py push` copies the results back.
   Run `sync_content.py status` before editing in either place.
7. **Not deployed.** `dist/` is in `~/Downloads/subject-mastery-build/dist`. The orchestrator or the web builder
   decides when to publish it.

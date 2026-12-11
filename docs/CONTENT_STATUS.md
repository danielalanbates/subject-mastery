# Content status

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved. · help@batesai.org · https://batesai.org

_Updated 2026-12-09 for v0.5.0. Sixteen subjects are available, 1,032 pages, every page recorded in Hadley and Trevor (the default and second voices, see docs/VOICE.md). John (Piper) is a legacy voice covering the first twelve subjects. Mathematics grew from 12 to 18 modules with 36 new pages (Haiku review pass, provenance records `expert_review`). Easton and Harper are installed and active in pipeline/voices.json but have no library recordings yet. The Hand-reviewed column for subjects before v0.5.0 is carried over from the 2026-11-30 table: its review log (build/logs/hand_reviewed.txt) is not in this workspace. Every written lesson has a review record in its subject's provenance.json; dates, method and results are in docs/EXPERT_REVIEW.md._

## Planned subjects in progress (2026-12-11)

All 28 planned subjects have a spec (`pipeline/subjects_planned.py`) and an outline (`content/<subject>/subject.json`, 12 modules each). They stay `planned` in the catalog and are not in the site build until every lesson is written, validated, reviewed and narrated (AGENTS.md). Written lessons are drafted by free models, then reviewed and revised by a second model; none of them has had expert or human review yet.

| Subject | Modules | Lessons written | Hand-reviewed | Hadley | Trevor |
|---|---|---|---|---|---|
| Logic | 12 | 35/60 | 0 | 0 | 0 |
| Artificial Intelligence | 12 | 35/60 | 0 | 0 | 0 |
| Geology | 12 | 35/60 | 0 | 0 | 0 |
| Environmental Science | 12 | 35/60 | 0 | 0 | 0 |
| Medicine Basics | 12 | 34/59 | 0 | 0 | 0 |
| Nutrition | 12 | 35/60 | 0 | 0 | 0 |
| Public Health | 12 | 35/60 | 0 | 0 | 0 |
| Sociology | 12 | 36/61 | 0 | 0 | 0 |
| Political Science | 12 | 34/57 | 0 | 0 | 0 |
| Law Basics | 12 | 35/60 | 0 | 0 | 0 |
| Geography | 12 | 35/60 | 0 | 0 | 0 |
| Linguistics | 12 | 34/59 | 0 | 0 | 0 |
| Accounting | 12 | 35/60 | 0 | 0 | 0 |
| Finance | 12 | 35/60 | 0 | 0 | 0 |
| Business Management | 12 | 36/61 | 0 | 0 | 0 |
| Ancient Civilizations | 12 | 35/60 | 0 | 0 | 0 |
| Ethics | 12 | 35/60 | 0 | 0 | 0 |
| Literature | 12 | 35/60 | 0 | 0 | 0 |
| Art History | 12 | 35/59 | 0 | 0 | 0 |
| Music Theory | 12 | 34/59 | 0 | 0 | 0 |
| Rhetoric & Writing | 12 | 35/59 | 0 | 0 | 0 |
| Latin | 12 | 31/60 | 0 | 0 | 0 |
| Koine Greek | 12 | 30/60 | 0 | 0 | 0 |
| Biblical Hebrew | 12 | 32/62 | 0 | 0 | 0 |
| Christian Apologetics | 12 | 30/60 | 0 | 0 | 0 |
| World Religions | 12 | 30/55 | 0 | 0 | 0 |
| Engineering Basics | 12 | 30/60 | 0 | 0 | 0 |
| Electronics | 12 | 30/60 | 0 | 0 | 0 |
| **All 28** | 336 | 946/1671 | 0 | 0 | 0 |

Run: `write_lessons.py` in the local mirror `build/work-content` (module-major order, resumable, quota waits up to 24 h). Push to the repo with `SM_WORK_CONTENT=<mirror> python3 pipeline/sync_content.py push <subject ids>`.

<!-- STATUS-TABLE -->
| Subject | Modules | Lessons written | With audio | Hadley | Trevor | Easton | Harper | John | Audio minutes | Hand-reviewed | Draft models |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Economics | 12 | 61/61 | 61 | 61 | 61 | 0 | 0 | 61 | 355 | 61 | gemini:gemini-3.5-flash-lite (55), groq:openai/gpt-oss-120b (3), gemini:gemini-3.5-flash (2), gemini:gemini-3-flash-preview (1) |
| Biology | 12 | 61/61 | 61 | 61 | 61 | 0 | 0 | 61 | 362 | 61 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3-flash-preview (5), gemini:gemini-3.1-flash-lite (4), groq:openai/gpt-oss-120b (1), gemini:gemini-3.6-flash (1) |
| World History | 12 | 63/63 | 63 | 63 | 63 | 0 | 0 | 63 | 387 | 63 | gemini:gemini-3.5-flash-lite (47), gemini:gemini-3.1-flash-lite (10), groq:openai/gpt-oss-120b (4), gemini:gemini-3.5-flash (2) |
| Biblical Studies & Theology | 12 | 65/65 | 65 | 65 | 65 | 0 | 0 | 65 | 372 | 65 | gemini:gemini-3.5-flash-lite (53), gemini:gemini-3.1-flash-lite (7), groq:openai/gpt-oss-120b (3), gemini:gemini-3-flash-preview (1), gemini:gemini-3.5-flash (1) |
| Mathematics | 18 | 102/102 | 102 | 102 | 102 | 0 | 0 | 66 | 569 | 102 | gemini:gemini-3.5-flash-lite (56), gemini:gemini-3.1-flash-lite (13), gemini:gemini-3-flash-preview (9), gemini:gemini-3.6-flash (8), gemini:gemini-2.5-flash (8), gemini:gemini-3.8-flash (6), gemini:gemini-3.7-flash (2) |
| Psychology | 12 | 68/68 | 68 | 68 | 68 | 0 | 0 | 68 | 374 | 68 | gemini:gemini-3.1-flash-lite (68) |
| US History | 12 | 66/66 | 66 | 66 | 66 | 0 | 0 | 66 | 377 | 66 | gemini:gemini-3.1-flash-lite (66) |
| Chemistry | 12 | 63/63 | 63 | 63 | 63 | 0 | 0 | 63 | 336 | 63 | gemini:gemini-3.1-flash-lite (63) |
| Computer Science | 12 | 60/60 | 60 | 60 | 60 | 0 | 0 | 60 | 314 | 60 | gemini:gemini-3.1-flash-lite (60) |
| Church History | 12 | 66/66 | 66 | 66 | 66 | 0 | 0 | 66 | 361 | 66 | gemini:gemini-3.1-flash-lite (66) |
| Calculus | 12 | 59/59 | 59 | 59 | 59 | 0 | 0 | 59 | 339 | 59 | gemini:gemini-3.5-flash-lite (45), gemini:gemini-3-flash-preview (8), gemini:gemini-3.6-flash (3), gemini:gemini-2.5-flash (1), gemini:gemini-3.8-flash (1), gemini:gemini-3.7-flash (1) |
| Physics | 12 | 58/58 | 58 | 58 | 58 | 0 | 0 | 58 | 322 | 58 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3.5-flash (4), gemini:gemini-2.5-flash (3), gemini:gemini-3-flash-preview (1) |
| Statistics | 12 | 60/60 | 60 | 60 | 60 | 0 | 0 | 0 | 345 | 60 | gemini:gemini-3.5-flash-lite (26), gemini:gemini-3.1-flash-lite (11), gemini:gemini-3.6-flash (9), gemini:gemini-2.5-flash (7), gemini:gemini-3-flash-preview (5), groq:openai/gpt-oss-120b (2) |
| Philosophy | 12 | 60/60 | 60 | 60 | 60 | 0 | 0 | 0 | 328 | 60 | gemini:gemini-3.1-flash-lite (50), gemini:gemini-3.5-flash-lite (10) |
| Astronomy | 12 | 60/60 | 60 | 60 | 60 | 0 | 0 | 0 | 309 | 60 | gemini:gemini-3.5-flash-lite (60) |
| Anatomy & Physiology | 12 | 60/60 | 60 | 60 | 60 | 0 | 0 | 0 | 351 | 60 | gemini:gemini-3.5-flash-lite (50), gemini:gemini-3.1-flash-lite (10) |
| **All** | 198 | 1032/1032 | 1032 | 1032 | 1032 | 0 | 0 | 756 | 5802 | 1032 | |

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

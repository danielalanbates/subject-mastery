<!-- Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved. help@batesai.org -->
# Depth Expansion Plan: from survey catalog to full degree coverage

Date: 2026-12-30 (updated 2027-01-01). Status: mathematics m92 complete (456 lessons, 57 modules, past the 450 upper target) and m82 upper-division deepening at 128 narrated lessons across 16 modules (wave 1: m01-m04 group theory, rings/fields, advanced linear algebra, metric spaces/topology; wave 2: m05-m08 axiomatic geometry, combinatorics/coding, real analysis, probability; wave 3: m09-m12 ODE, complex analysis, number theory, functional analysis; wave 4: m13-m16 PDE, differential geometry, algebraic topology, measure/Fourier; Hadley voice, hear-back pass); both levels remain planned until complete. Contract module ids must match m<NN>-slug, so the upper-division deepening node is m82 (not "u92") and entry deepening will be m83. Entry-level deepening opened as planned node m83 (wave 1: m01-m04 arithmetic, algebra foundations, geometry foundations, data/probability foundations; wave 2: m05-m08 functions/graphing, polynomials/factoring, exponential-logarithmic, trigonometry foundations; wave 3: m09-m12 systems/conics, sequences/series, counting/probability depth, proof/logic; wave 4: m13-m16 sets/relations/functions, combinatorics depth, graph theory intro, number theory intro; wave 5: m17-m20 complex numbers intro, vectors/matrices intro, limits/continuity intro, probability distributions depth; wave 6: m21-m24 derivatives intro, integrals intro, differential equations intro, discrete structures applications; 192 lessons narrated, Hadley voice, hear-back pass). Physics master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 Lagrangian/Hamiltonian mechanics, graduate electromagnetism, statistical mechanics, quantum mechanics; wave 2: m05-m08 quantum field theory, general relativity, condensed matter advanced, nonlinear dynamics/chaos; wave 3: m09-m12 quantum information/open systems, particle physics/cosmology, plasma/astrophysics advanced, optics/AMO advanced; 96 lessons narrated, Hadley voice, hear-back pass). Chemistry master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 physical organic, organometallic, computational, materials/solid-state; wave 2: m05-m08 inorganic synthesis/spectroscopy, electrochemistry, polymer science, chemical kinetics; wave 3: m09-m12 organic synthesis strategy, supramolecular, green/sustainable, analytical separations; wave 4: m13-m16 asymmetric catalysis frontiers, chemical biology, atmospheric chemistry, nuclear/radiochemistry; 128 lessons narrated, Hadley voice, hear-back pass). Biology master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 molecular biology, cell biology, genetics/genomics, physiology; wave 2: m05-m08 developmental biology, neuroscience, microbiology/virology, ecology/evolution advanced; 64 lessons narrated, Hadley voice, hear-back pass; wave 3: m09-m12 plant biology advanced, marine biology, biochemistry advanced, immunology advanced; 32 lessons written 2027-01-01 and self-reviewed, narration still needed; wave 4: m13-m16 systems biology and networks, structural biology and biophysics, cancer biology, synthetic biology and bioengineering; 32 lessons written 2027-01-01, independently re-read, narration still needed). Next: biology waves 5+ or acceptance that the sixteen-module survey is covered at depth. Computer science master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 advanced algorithms, programming languages, distributed systems, databases and data systems; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 2: m05-m08 machine learning systems, computer architecture, operating systems, security; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 3: m09-m12 computer vision and graphics, language modeling and NLP, robotics, quantum computing; 32 lessons written 2027-01-01, independently re-read, narration still needed). Statistics master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 statistical inference, generalized models, stochastic processes, nonparametric and empirical processes; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 2: m05-m08 survey sampling, multiple testing, Bayesian nonparametrics, sequential Monte Carlo; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 3: m09-m12 spatial statistics, statistical genetics, network statistics, financial statistics; 32 lessons written 2027-01-01, independently re-read, narration still needed). Economics master's deepening opened as planned node m92-masters-deepening (wave 1: m01-m04 microeconomic theory, macroeconomic theory, econometrics, financial economics; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 2: m05-m08 international trade, urban and spatial economics, environmental and resource economics, political economy; 32 lessons written 2027-01-01, independently re-read, narration still needed; wave 3: m09-m12 development mechanisms, health economics, education economics, behavioral and field economics; 32 lessons written 2027-01-01, independently re-read, narration still needed). Next: economics waves 4+, statistics waves 4+, computer science wave 4; biology, chemistry, physics deepening waves continue thereafter. chemistry and physics second-pass waves interleaved; then advanced and intro levels per subject. The per-level publish rule still gates the live site until each level's full lesson set is complete under the publish contract.

## Why

The published catalog (v0.29.0) has 44 subjects x 3 levels x 30 lessons.
Thirty 10-minute lessons per subject-level is a survey, not a degree: a
master's degree is roughly 450 contact hours, the current master's level
delivers about 4-5 audio hours. The end goal is every lesson needed to
learn every degree's content. Daniel's sizing: 10-20x the current lesson
count.

## Targets

| Level | Now | Target | New lessons (44 subjects) |
|---|---|---|---|
| Master's (m9x) | 30/subject | 300-450/subject | 11,900-18,500 |
| Upper-division (u9x) | 30/subject | 200-300/subject | 7,500-11,900 |
| Entry (e9x) | 30/subject | 120-200/subject | 4,000-7,500 |
| Total | 3,960 | | ~23,400-37,900 |

At roughly 150-180 finished narrations per day (render + repair), the
master's tier alone is 70-120 days of continuous rendering. This is a
long-running program, published wave by wave; each wave is independently
useful and reversible.

## Lesson-size and structure rules (unchanged contract)

- 600-1000 prose words per lesson (about 10 minutes of audio at 1x);
  Key ideas: 3-6 bullets. Lesson IDs are permanent once created.
- Depth comes from more lessons, not longer ones: each current survey
  lesson and each module topic splits into a sequence of lessons that
  each teach one idea completely (definitions, then proofs/examples,
  then applications, then consolidation).
- New depth levels are new planned level nodes (m92, u92, e92, ...),
  one per subject expansion wave. A level flips to available only when
  every lesson in it has a current narration (existing 30/30 rule,
  applied per level).

## Notation: display math + spoken math

Math and symbol-heavy subjects were written without notation because
the narration pipeline stripped it. That ends with dual representation:

- Lesson markdown keeps real math: `$...$` inline, `$$...$$` display.
  The web player renders it with KaTeX (web/js/markdown.js).
- The narration normaliser (pipeline/tts.py, profile 2+) verbalises
  math before synthesis: fractions become "a over b", integrals become
  "the integral from zero to one of f of x d x", Greek letters and
  operators get spoken words. Rules fire only on math constructs, so
  no existing recording's text hash changes.
- Authors still write for the ear around the math: every formula is
  introduced and explained in prose, so audio alone remains coherent
  and the screen shows what the voice is saying.

## Hosting limits

- Cloudflare Pages allows 25,000 files per deployment. The two audio
  projects currently hold 9,192 files. Master's expansion at 10x adds
  ~12,000 files; the full program exceeds the Pages file limit.
- Plan: split audio hosting by level (more *-audio projects) before
  the limit binds, or migrate audio objects to Cloudflare R2 with the
  player resolving URLs from the catalog. Decide at master's wave 3,
  when projections are exact. (Audio size is not the constraint:
  20,000 lessons x ~2.7 MB = ~54 GB, well within either service.)

## Wave order

1. Mathematics master's pilot (this plan): measure-theory deepening
   module, 8 lessons, notation support proven end to end.
2. Mathematics master's full expansion (hardest subject first; its
   conventions become the template for physics, chemistry, economics).
3. Other STEM master's levels (physics, chemistry, biology, computer
   science, statistics...), then humanities/social sciences, then
   professional subjects (business, education, nursing...).
4. Upper-division, then entry, same order.
5. Degree-program mapping pass: once depth exists, map lesson
   sequences to named degree requirements (MBA, MSN, MSW, MS in CS,
   etc.) so "every master's degree" becomes checkable.

## Quality gates per wave (unchanged)

- tools/verify.sh green (contract, provenance, privacy scan).
- Every lesson narrated, duration at most 600 s, ASR check passed.
- Publish flips only at 100% narration for the level.
- Independent re-read of new lesson text before narration (the thin
  keyword-prose style of the survey catalog must not repeat: full
  sentences, worked examples, real proofs/explanations).

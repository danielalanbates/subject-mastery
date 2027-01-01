# Program Synthesis from Examples

Program synthesis searches program space for code meeting a specification, whether input output examples, logical constraints, or grammars restricting the search vocabulary. This lesson develops enumerative synthesis over domain specific languages with observational equivalence pruning, constraint based synthesis encoding problems as SAT and SMT queries, and neural guided search combining learned priors with verification. Students finish by explaining why synthesis succeeds in narrow domains while general programming resists, and how a verified synthesized program differs from a plausible generated one.

Enumerative synthesis grows programs from building blocks in size order, pruning candidates that behave identically on examples through observational equivalence signatures. Domain specific languages restrict grammars to operations the target domain needs, such as string transformations or tensor manipulations, shrinking search combinatorially. FlashFill synthesized spreadsheet string edits from examples for hundreds of millions of users through version space algebras over per example edit programs. The pattern generalizes: synthesis works where the DSL is small, examples are abundant, and correctness on examples correlates with intent. Equivalence on given examples is sound pruning relative to those examples, though pruned programs may still diverge on unseen inputs the specification never exercised.

Constraint based synthesis encodes existence of a program meeting specification as satisfiability. Syntax guided synthesis competitions standardize grammar plus specification formats, with solvers searching through CEGIS loops: candidate generation from constraints, counterexample checking, refinement. SMT solvers discharge arithmetic and bitvector conditions that enumeration handles clumsily. Sketching languages let programmers hole in partial implementations, with solver filling holes against assertions. Each encoding trades solver burden against enumeration burden depending on specification shape.

Neural guidance reshapes search order without replacing verification. Models trained on code corpora rank candidates and propose completions, while symbolic checkers reject anything failing specifications. Library learning across tasks compresses recurring idioms into new DSL primitives, accelerating subsequent synthesis like abstraction learning in humans. Hallucinated programs failing specifications are filtered by construction, unlike open ended code generation. The frontier is specification quality: examples underdetermine intent, and synthesis faithfully produces programs meeting stated examples while missing unstated requirements, the same underspecification hazard as machine learning generally.

Superoptimization applies synthesis inside compilers. Stochastic search over instruction sequences, guided by input output equivalence checks against SMT verification, finds shorter basic blocks than peephole rules discover. Massively parallel synthesis campaigns improved cryptographic kernels and compression routines where every cycle is monetizable, with formal equivalence proofs attached to each optimized block. The pattern generalizes: synthesis pays where specifications are mechanical, verification is decidable, and search budgets buy measurable performance rather than speculative generality.

Students should explain observational equivalence pruning collapsing enumerative search spaces. Students should trace CEGIS loops refining candidates against counterexamples iteratively. Students should contrast DSL restricted enumeration against general purpose synthesis attempts. Students should explain neural ranking combined with symbolic verification filtering hallucination. Students should explain superoptimization synthesis producing verified compiler improvements.

Students should check that equivalent subprograms prune search trees safely. Students should verify that counterexamples eliminate candidate families efficiently. Students should confirm that DSL size dominates synthesis feasibility predictions. Students should recheck specification completeness against unintended program acceptance. Students should examine library learning compression across synthesis tasks. Students should test whether neural priors reduce search time measurably. Students should sanity check synthesized programs against held out specification cases.

Students should apply these mechanisms to a data cleaning automation proposal. They should separate specification adequacy from search capability in synthesis failures. They should verify predictions against held out transformation cases. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram enumerative search with observational equivalence classes. They should calculate version space size from stated DSL productions. Finally, they should explain why narrow domains synthesize while general programming resists.

## Key ideas

- DSL restriction makes enumerative synthesis tractable.
- Observational equivalence prunes redundant candidates.
- CEGIS loops refine candidates against counterexamples.
- Constraint encodings delegate search to SMT solvers.
- Verification filters generated programs against specifications.

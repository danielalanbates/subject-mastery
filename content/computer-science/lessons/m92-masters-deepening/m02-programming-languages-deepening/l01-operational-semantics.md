# Operational Semantics and Reduction

Operational semantics defines programming language meaning by watching programs run: small step relations rewrite configurations one transition at a time, while big step relations judge whole evaluations from final results. This lesson develops how structural operational semantics rules compose into deterministic interpreters, how substitution and congruence govern rewriting under binders, and where both styles strain against effects, concurrency, and divergence. Students finish by explaining why two semantics for the same language can disagree about observable behavior, and how a rewriting system becomes a proof tool rather than only a definition.

Small step semantics specifies transitions between configurations, typically an expression paired with an environment or store. Inference rules decompose compound expressions into subexpression steps governed by congruence rules, then apply computation rules such as beta reduction substituting arguments for bound variables. Determinism theorems prove at most one successor per configuration for well formed languages, turning the relation into an abstract machine. Divergence appears naturally as infinite transition sequences, which big step systems must special case with separate divergence judgments.

Big step semantics judges evaluation as a relation between initial expressions and final values. Rules compose premises for subexpressions into conclusions for whole programs, mirroring recursive interpreters line by line. The style reads cleanly for terminating computation but cannot express intermediate states, so step counting, profiling, and partial evaluation arguments become awkward. Equivalence proofs between styles expose exactly this gap, relating big step derivability to finite small step sequences reaching values. Language designers choose per question: interpreters favor big step, compilers and concurrency favor small step.

Binders complicate rewriting fundamentally. Naïve substitution captures free variables incorrectly when substituted terms carry conflicting names, motivating de Bruijn indices, nominal techniques, and logical relations over raw names. Capture avoiding substitution lemmas prove alpha equivalence respects reduction, a boring sounding result that underwrites every correct compiler transformation. Congruence closures under lambda abstraction require reasoning up to renaming, where modern proof assistants mechanize freshness conditions. Semantics done carelessly produces languages whose optimizers silently change meaning.

Abstract machines turn semantic rules into executable transition systems. The CEK machine evaluates expressions with explicit continuations and environments, each step consuming one redex and updating control stacks in patterns compilers later optimize directly. Pushdown abstract machines generalize stack discipline to higher order programs, while defunctionalization converts continuations into data structures with traceable cost models. Semantics thus doubles as compiler architecture: the machine states a compiler maintains are exactly the configurations the small step relation defines, and optimizations correspond to proven simulation relations between machines.

Students should derive small step transitions through congruence and computation rules compositionally. Students should contrast big step evaluation judgments against step indexed transition sequences. Students should explain divergence representation problems distinguishing the two semantics styles. Students should trace capture avoiding substitution requirements under binders. Students should explain abstract machine configurations as compiler state definitions.

Students should check that deterministic languages admit unique successors per configuration. Students should verify that big step derivability matches terminating small step sequences. Students should confirm that naive substitution captures variables in crafted counterexamples. Students should recheck congruence closure validity under abstraction. Students should examine alpha equivalence preservation across reductions. Students should test whether step counts predict evaluation cost models. Students should sanity check semantic equivalence proofs against interpreter traces.

Students should apply these mechanisms to a language extension design. They should separate definitional style choices from observable behavior differences in extension semantics. They should verify predictions against interpreter implementations. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram small step reduction of a nested application term. They should calculate big step derivations for a small arithmetic program. Finally, they should explain why substitution without capture avoidance breaks semantics.

## Key ideas

- Small step relations rewrite one transition at a time.
- Big step judgments relate whole evaluations to values.
- Determinism turns transition relations into abstract machines.
- Divergence needs explicit treatment in big step styles.
- Capture avoidance underwrites correct compiler transformations.

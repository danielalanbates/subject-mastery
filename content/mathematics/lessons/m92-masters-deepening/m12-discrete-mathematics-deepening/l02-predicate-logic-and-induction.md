# Predicate Logic, Quantifiers, and Induction

Predicate logic adds variables, quantifiers $\forall$ and $\exists$, and relations. Negation pushes through quantifiers by swapping them; scope and binding govern meaning. Mathematical induction — strong, structural, well-ordering — is the proof principle for statements over $\mathbb{N}$ and recursively defined structures. This lesson develops first-order language and induction methods.

A formula like $\forall x \exists y\, R(x, y)$ quantifies over a domain; free variables are those not bound. Negation rules: $\neg \forall x \phi \equiv \exists x \neg \phi$; $\neg \exists x \phi \equiv \forall x \neg \phi$; implication distributes restrictions: $\forall x (\phi(x) \to \psi) \equiv (\exists x \phi(x)) \to \psi$ when $x$ not free in $\psi$. Prenex normal form pulls quantifiers out front. Validity is undecidable in general — Church-Turing — but first-order deduction is complete: Gödel completeness says semantically valid formulas are provable, with resolution and tableaux as mechanized proof systems. Skolemization eliminates existentials by functions for satisfiability checking at the cost of equivalence becoming equisatisfiability.

Induction principles. Ordinary induction: $P(0)$ and $P(n) \to P(n+1)$ give $\forall n P(n)$. Strong induction assumes all smaller cases. Well-ordering of $\mathbb{N}$ is equivalent to induction and proves every nonempty set has a least element — descent arguments live here, infinite descent proving irrationality variants. Structural induction handles recursively defined sets: trees, formulas, lists — prove for constructors from induction hypotheses on components. Course-of-values and binary recursion variants are strong induction in engineering dress.

Definability and expressiveness: first-order logic cannot express finiteness, well-ordering, or reachability in graphs — compactness and Ehrenfeucht-Fraïssé arguments prove these limits. Monadic second-order logic on trees regains decidable theories (Büchi) powering automata verification. Descriptive complexity classifies computable problems by logics expressing them: Fagin's theorem, NP equals existential second-order logic on finite structures.

Induction also proves correctness of recursive algorithms: loop invariants are induction hypotheses over iteration counts, Floyd-Hoare logic turns programs into predicate transformers, termination measures are well-founded relations descending to minima. Structural induction over syntax trees proves compiler correctness and type soundness — preservation and progress, Tait's method — while well-founded recursion defines functions on ordered structures beyond $\mathbb{N}$: accessibility predicates in type theory. The principle is one: define by recursion on structure, prove by induction on the same structure.

Definability limits sharpen with automata connections. Büchi's theorem: monadic second-order logic over words and trees is exactly regular languages — decidable, automata-constructible, the theory behind Rabin automata for temporal logic verification. Presburger arithmetic — first-order additive number theory — is decidable though hard; Peano arithmetic is not, Gödel's incompleteness living exactly at the expressive boundary induction cannot cross from inside. Students should file quantifier manipulations here as engineering skills: specification negation, invariant strengthening, and Skolem forms are daily formal-methods tasks.

Well-founded induction in proof assistants is structural induction mechanized: accessibility predicates generate induction principles for relations without syntactic constructors, sized types and guarded recursion tame coinduction for streams and infinite trees. The mathematical principle is unchanged; the engineering is in convincing kernels that recursion terminates.

Automated theorem proving operationalizes all of it: resolution provers refute negated goals by clause saturation, superposition extends them to equality reasoning, SMT solvers combine theories — arithmetic, arrays, bitvectors — behind decision procedures that discharge verification conditions from real codebases.

For practice, students should negate $\forall \varepsilon > 0\, \exists \delta > 0\, \forall x\, (|x - a| < \delta \to |f(x) - f(a)| < \varepsilon)$ into its discontinuity form, tracking quantifier swaps. They should prove $\sum_{k=1}^{n} k = n(n+1)/2$ by induction, then prove every integer $\geq 2$ has a prime divisor by strong induction. Finally, they should prove by structural induction that every full binary tree with $n$ internal nodes has $n + 1$ leaves.

## Key ideas
- Quantifier negation swaps $\forall/\exists$; scope and binding determine meaning.
- First-order validity is undecidable but complete; Skolemization preserves satisfiability.
- Induction forms: ordinary, strong, well-ordering descent, structural.
- First-order limits: finiteness and reachability inexpressible; second-order and automata recover decidable fragments.
- Descriptive complexity ties logics to complexity classes.

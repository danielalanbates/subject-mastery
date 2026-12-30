# Relations, Functions, and Equivalence

Relations on sets — reflexive, symmetric, transitive combinations — define equivalence partitions and partial orders. Functions are special relations with existence and uniqueness; bijections, injections, surjections, and composition organize set theory. This lesson builds relations theory and infinite cardinality comparison.

A binary relation $R \subseteq A \times A$ is reflexive when $xRx$ always; symmetric when $xRy \Rightarrow yRx$; transitive when chains close. Equivalence relations are all three; equivalence classes partition $A$, and $\mathbb{Z}$ modulo $n$ and congruence of reals are the models. Partial orders are reflexive, antisymmetric, transitive: divisibility on $\mathbb{N}$, inclusion on power sets, product orders. Hasse diagrams draw covers transitive-reduced. Well-orderings are total orders where every nonempty subset has a least element — $\mathbb{N}$ is the model, and every well-ordered set has order type an ordinal.

Functions $f : A \to B$ assign unique outputs. Injective means distinct inputs give distinct outputs; surjective means every output hit; bijective means both, with inverses. Composition respects types. Cantor's theorem: no surjection from a set onto its power set — diagonalization again — so cardinalities strictly grow: $|A| < |\mathcal{P}(A)|$. Countable infinities: $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ countable by explicit bijections and pairing functions; $\mathbb{R}$ uncountable by Cantor diagonal. Cardinal arithmetic: $|A \times A| = |A|$ for infinite $A$ (Schroeder-Bernstein), continuum hypotheses and independence with ZFC — Gödel and Cohen — mark the theory's depth limits.

Recurrence and recursion define functions on $\mathbb{N}$ and structures: primitive recursion, Ackermann growth beyond primitive, Turing computability as the outer boundary. Fixed points of monotone operators on complete lattices — Knaster-Tarski — give semantics to recursive definitions and program logics, least fixed points as limits of iteration from bottom.

Order theory extends beyond partial orders: lattices where meets and joins always exist — Boolean lattices, distributive lattices of order ideals — Birkhoff's representation identifies finite distributive lattices with order ideals of their join-irreducibles. Topology enters: closed sets of ideals, Scott topology on domains, continuous lattices in denotational semantics where functions are least fixed points of monotone operators on complete lattices. Tarski's theorem guarantees fixed points for monotone self-maps of complete lattices, the semantic foundation of recursive program equations and logic programming minimal models.

Cardinal arithmetic completes the picture with its independence phenomena. Continuum hypothesis — no cardinal strictly between countable and continuum — is independent of ZFC: assumed in some models, refuted in others, forcing modern set theory's multiverse debates. Martin's axiom and forcing axioms push toward saturation principles with measurable consequences for topology and functional analysis. Students need not resolve foundations; they need the operational core: diagonalization, Schroeder-Bernstein comparisons, and well-ordering recursion as tools, with independence noted as the boundary where axioms must be chosen, not discovered.

Partial orders also support greedy algorithms' correctness: schedule theory by Dilworth decompositions, patience sorting pile counts equaling longest-increasing-subsequence lengths by Mirsky's theorem, poset dimension measuring embedding into few total orders. Lattice programming — dataflow analysis in compilers — is Knaster-Tarski fixed points iterating over product lattices at compile time.

Categorically, functions are morphisms and relations are spans generalized; limits and colimits organize constructions from products to quotients uniformly. Students meeting category theory in other modules will find this lesson's bijections and products as its elementary chapter.

For practice, students should prove equivalence classes of an equivalence relation partition the set, and that congruence modulo $6$ on $\mathbb{Z}$ has six classes with representatives $0$ through $5$. They should prove no surjection $f : A \to \mathcal{P}(A)$ exists by diagonalizing against $D = \{a : a \notin f(a)\}$. Finally, they should show $\mathbb{Q}$ is countable by enumerating fractions by increasing numerator-plus-denominator shells, and explain why the same enumeration fails for $\mathbb{R}$.

## Key ideas
- Relations by reflexivity, symmetry, transitivity; equivalences partition, orders stratify.
- Well-orderings are the total orders with least elements.
- Injective, surjective, bijective functions compose; Cantor's theorem grows cardinals.
- Countable versus uncountable: pairing enumerations versus diagonalization.
- Monotone fixed points give semantics to recursive definitions.

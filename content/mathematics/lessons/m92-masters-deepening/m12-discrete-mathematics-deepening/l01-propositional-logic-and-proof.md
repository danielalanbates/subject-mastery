# Propositional Logic and Proof Methods

Propositional logic formalizes compound statements built from atoms by connectives: negation, conjunction, disjunction, implication, biconditional. Truth tables decide validity; natural deduction and proof strategies — direct, contrapositive, contradiction, cases — turn semantics into arguments. This lesson builds the propositional calculus and the proof repertoire.

Formulas are built inductively: atoms are formulas; if $\phi, \psi$ are, so are $\neg \phi$, $\phi \wedge \psi$, $\phi \vee \psi$, $\phi \to \psi$, $\phi \leftrightarrow \psi$. Semantics assign truth values; implication $\phi \to \psi$ is false only when $\phi$ true and $\psi$ false — the vacuous truth behind every "if" in mathematics. Tautologies hold under all assignments; contradictions none. Logical equivalence is sameness of truth function: De Morgan laws, distributivity, double negation, contraposition $(\phi \to \psi) \equiv (\neg \psi \to \neg \phi)$. Argument validity: conclusion follows when every valuation making premises true makes conclusion true — a finite check by truth table for propositional arguments, exponential but decidable.

Normal forms compute. Disjunctive normal form lists satisfying assignments; conjunctive normal form clauses; satisfiability of CNF is SAT, NP-complete in general (Cook-Levin), with modern solvers handling industrial instances by clause learning. Propositional completeness: every valid propositional argument has a formal deduction — Hilbert and natural deduction systems are sound and complete for this fragment, unlike first-order logic where completeness is Gödel's deeper theorem.

Proof methods from implication patterns. Direct proof: assume hypothesis, derive conclusion. Contrapositive: prove $\neg \psi \to \neg \phi$. Contradiction: assume negation of conclusion, derive absurdity. Cases: split by decidable dichotomy. Existence via counting: pigeonhole arguments prove existence without construction. Diagonalization, Cantor's: enumerate alleged list, build diagonal object differing everywhere — transposed to logic, Gödel numbering and uncomputability. Each pattern is a truth-table identity made practical.

Boolean algebra is propositional logic algebraized: atoms with operations $\wedge$, $\vee$, negations satisfying lattice laws, distributive, complemented — Huntington's postulates. Switching circuits realize formulas as hardware: series contacts are conjunctions, parallel contacts disjunctions, relays negation, Shannon's thesis identifying Boolean algebra with relay networks. Karnaugh maps and Quine-McCluskey minimization compress formulas by consensus identities, logic synthesis in every chip design flow. Propositional temporal logic extends atoms to time-indexed truth for reactive systems verification; linear-time properties like $\Box$ (always) and $\Diamond$ (eventually) turn logic into specification language for concurrent programs.

Proof assistants mechanize deduction: Lean, Coq, Isabelle formalize mathematics in typed lambda calculi where proofs are programs and checking is computation. The propositional fragment's completeness becomes decidable typechecking; Curry-Howard correspondence identifies implication with function types, conjunction with products, disjunction with sums. Students meeting formalized mathematics should recognize this lesson's truth tables grown into dependent type theory — the semantics changed, the proof patterns survived verbatim.

Many-valued and fuzzy logics relax bivalence for engineering control and approximate reasoning, three-valued Kleene logic serving partiality in program semantics: undefined computations receive the middle value, and monotonicity in information order replaces classical consequence. Students should note the pattern — each relaxation of this lesson's logic answers a domain where classical truth is the wrong model.

Two applications cement the vocabulary. Digital verification checks circuits and protocols against propositional specifications exhaustively or symbolically, SAT solvers deciding the formulas above at industrial scale. Database query containment reduces to implication checks between conjunctive queries, the same truth-table semantics at data scale, with chase procedures extending them to dependencies.

For practice, students should verify $(\phi \to \psi) \leftrightarrow (\neg \phi \vee \psi)$ by truth table and prove contraposition valid. They should put $(P \wedge Q) \to R$ into CNF and DNF and identify satisfying assignments. Finally, they should prove by contradiction that $\sqrt{2}$ is irrational in outline: assume $p/q$ in lowest terms, parity forces both even, contradiction.

## Key ideas
- Formulas from atoms by connectives; implication is false only true-to-false.
- Tautologies, equivalence laws, and truth-table validity decide propositional arguments.
- CNF satisfiability is SAT; propositional completeness is decidable and syntactic.
- Proof patterns: direct, contrapositive, contradiction, cases, pigeonhole, diagonalization.
- Diagonal arguments scale from irrationality to uncomputability.

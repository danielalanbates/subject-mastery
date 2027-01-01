# Abstract Interpretation and Static Analysis

Abstract interpretation executes programs over abstract domains that overapproximate concrete behavior, trading precision for guaranteed termination of analysis, and soundly capturing every possible run in summary form. This lesson develops how Galois connections relate abstract elements to sets of concrete states, how widening accelerates fixpoint convergence at the cost of precision, and how analyzers like Astrée proved absence of runtime errors in flight control code. Students finish by explaining why an analysis can be sound yet useless, and how precision loss concentrates at joins, widening points, and abstraction choices.

An abstract domain replaces concrete values with summaries: intervals for ranges, signs for polarities, octagons for pairwise differences. Concretization maps each abstract element to the set of concrete states it represents, and sound transfer functions overapproximate each operation so no concrete behavior escapes. Galois connections formalize the correspondence through abstraction and concretization functions that are adjoint, giving a lattice where joins combine summaries soundly. Polyhedra track linear inequality constraints for relational precision, at exponential worst case facets that production analyzers manage through constraint selection heuristics.

Fixpoint iteration computes invariant summaries by iterating transfer functions from bottom until stabilization. Monotonicity on complete lattices guarantees least fixpoints exist, while infinite height domains demand widening operators that jump to overapproximations ensuring termination. Widening is the precision pressure valve: delayed widening iterates several steps concretely before extrapolating, retaining more precision. Narrowing afterwards descends from widened invariants back toward tighter summaries when descending chains stabilize. Analyzer tuning largely consists of widening point placement and domain selection per variable class.

Astrée demonstrated industrial credibility by proving absence of runtime errors in Airbus flight control C code, including floating point overflow, through abstract interpretation at scale. Academia prototype analyzers routinely overapproximate so coarsely that results drown in false alarms, which is why domain engineering, trace partitioning by program history, and value numbering refinements matter commercially. Soundness remains absolute: false alarms are acceptable, missed errors are contract violations. Verification budgets therefore measure alarm triage cost alongside proof success rates when adopting analyzers.

Precision engineering targets where abstraction loses the most. Context sensitivity analyzes calls separately per calling context, separating summaries that merged contexts blur into uselessness. Demand driven analysis queries only facts relevant to a property, exploring backward slices instead of whole program invariants. Shape analysis for heap structures abstracts linked data through materialization rules that handle pointer manipulations soundly at performance cost. Each refinement follows the same economics: spend analysis budget exactly where joins and loops destroy decision relevant precision.

Students should explain Galois connections relating abstract summaries to concrete state sets. Students should trace fixpoint iteration with widening ensuring termination on infinite domains. Students should contrast interval precision against polyhedral relational tracking costs. Students should explain soundness contracts permitting false alarms while forbidding missed errors. Students should explain context sensitivity separating call site summaries for precision.

Students should check that transfer functions overapproximate every concrete operation. Students should verify that widening guarantees fixpoint termination in iterations. Students should confirm that narrowing recovers precision after widening jumps. Students should recheck trace partitioning separating program histories. Students should examine domain selection effects on alarm counts. Students should test whether relational domains justify exponential costs on targeted variables. Students should sanity check analyzer alarms against confirming counterexamples where possible.

Students should apply these mechanisms to a safety review of embedded control code. They should separate soundness guarantees from alarm burden in adoption decisions. They should verify predictions against analyzer runs and manual inspection sampling. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram abstract domain concretization for intervals over program states. They should calculate widening points needed for a loop invariant. Finally, they should explain why sound analysis still alarms falsely.

## Key ideas

- Abstract domains summarize concrete states soundly.
- Galois connections formalize abstraction correspondence.
- Widening guarantees termination where iteration diverges.
- Relational domains buy precision at exponential cost risk.
- Soundness forbids missed errors, tolerates false alarms.

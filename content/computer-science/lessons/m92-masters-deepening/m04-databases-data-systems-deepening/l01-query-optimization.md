# Query Optimization and Cost Based Planning

Query optimizers choose execution plans by estimating costs of join orders, access paths, and operators against statistics collected from data, and estimation errors routinely dominate performance more than hardware differences. This lesson develops how histograms and sketches estimate selectivities for predicates, how dynamic programming over join subsets finds near optimal orders under cost models, and how adaptive execution reoptimizes when estimates miss badly at runtime. Students finish by explaining why adding an index can slow a query down, and how one bad cardinality estimate cascades through a join tree.

Statistics summarize distributions compactly. Histograms partition value ranges into buckets with frequencies and bounds, estimating predicate selectivity for range and equality conditions. Multi column independence assumptions multiply selectivities for correlated predicates the optimizer cannot see jointly, underestimating compound filters by orders of magnitude on real schemas. Sketches and samples complement histograms for skew heavy columns, while extended statistics for functional dependencies capture correlation explicitly where schema knowledge exists. Statistics maintenance windows and analyze triggers decide whether estimates describe today's data or last month's.

Join order search exploits dynamic programming over subsets. Selinger style enumeration builds optimal subplans for increasing table subsets, pricing join algorithms from hash through merge to nested loop with their memory and sorting costs. Heuristic prunings including interest restriction and left deep preference keep search tractable for dozens of tables where exhaustive subsets explode. Cost models convert operator executions into comparable units calibrated per hardware generation. Plan cache invalidation on statistics updates trades recompilation overhead against stale plan risk explicitly.

Adaptive execution repairs estimation failures in flight. Runtime cardinality feedback reoptimizes remaining join subtrees when actual intermediate sizes diverge from estimates, an approach production systems implement through adaptive query execution stages. Cardinality correction through feedback loops across repeated executions updates statistics organically. Worst case optimal join algorithms bound intermediate explosion for cyclic queries that pairwise joins materialize disastrously. Optimizer quality is therefore measured end to end on production workloads, never on benchmark synthetic distributions alone.

Parameterized plans add a generalization tension. Bind variables let one prepared plan serve many literal values, but selectivity depends on the actual constant, so a plan optimal for a rare value can be catastrophic for a common one. Generic plans with runtime checks switch between generic and custom executions when parameter selectivity crosses thresholds, a compromise production drivers now implement transparently. Histogram maintenance on skewed columns interacts similarly: plans cached against yesterday's distribution mislead until statistics refresh triggers replanning, which is why plan cache invalidation policies belong in optimizer tuning documents.

Students should explain histogram selectivity estimation for range and equality predicates. Students should trace subset dynamic programming through join order enumeration. Students should contrast independence assumptions against correlated predicate estimation errors. Students should explain adaptive reoptimization correcting cardinality misses at runtime. Students should explain generic versus custom plan tradeoffs for parameterized queries.

Students should check that histogram buckets approximate skewed distributions measurably. Students should verify that subset enumeration finds cheaper orders than greedy heuristics. Students should confirm that correlated predicates break independence estimates badly. Students should recheck cost model calibration against hardware execution times. Students should examine runtime feedback correcting intermediate cardinality estimates. Students should test whether index addition changes chosen plans through cost tradeoffs. Students should sanity check plan estimates against actual execution statistics.

Students should apply these mechanisms to a production query timeout investigation. They should separate statistics staleness from missing index causes in plan pathology. They should verify predictions against cardinality diagnostics and execution profiles. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram subset dynamic programming for a four table join. They should calculate selectivity estimates from a stated histogram. Finally, they should explain how one estimation error cascades through join plans.

## Key ideas

- Statistics drive every selectivity and cost estimate.
- Join order search prices subsets against operator costs.
- Independence assumptions fail badly on correlated columns.
- Adaptive execution repairs estimates that miss at runtime.
- Plan quality is measured on production workloads end to end.

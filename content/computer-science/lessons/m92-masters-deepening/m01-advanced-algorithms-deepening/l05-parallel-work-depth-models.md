# Parallel Algorithm Models and Work Depth

Parallel complexity separates total work from critical path depth, asking how much computation a problem needs overall versus how little time it must take on unlimited processors. This lesson develops work depth accounting for recursive divide and conquer algorithms, the Brent scheduling principle relating processors to time, and barrier results showing which problems resist parallel speedup at all. Students finish by explaining why sorting parallelizes beautifully while greedy sequential decisions can strand processors idle, and how depth predicts scaling ceilings before any hardware is purchased.

Work counts total operations across all processors, while depth counts operations on the longest dependency chain. Merge sort achieves work n log n with depth logarithmic squared through parallel merges, while addition achieves linear work with logarithmic depth through carry lookahead trees. Brent's theorem converts greedy schedules into time bounds from work and available processors, making depth the floor for time on any schedule. Speedup saturates at work divided by depth processors, the precise statement behind Amdahl style diminishing returns in parallel algorithm design.

Models formalize the accounting. The PRAM family assumes shared memory with synchronized processors, costed variants charging contention for simultaneous accesses. MapReduce and its descendants restrict communication to sort based shuffles, trading model simplicity for cluster practicality. GPU execution follows the SIMT model where thread warps execute in lockstep, making divergence along branches a depth tax. Each model hides different real costs, and work depth predictions transfer qualitatively while constants belong to hardware measurement.

Barrier results mark intrinsically sequential territory. The P complete problems under log space reductions include circuit value and Horn formula satisfiability, conjectured outside NC polylog depth classes unless NC equals P. Greedy maximal independent set stays sequential in its classic form, requiring randomized parallel substitutes with different guarantees. Prefix computations parallelize cleanly, while pointer chasing and dependent iteration chains resist. Recognizing barrier structure early prevents wasted engineering on speedups complexity theory forbids.

Hardware reality reasserts itself through memory bandwidth. The roofline model bounds attainable performance by arithmetic intensity: operations per byte moved, so streaming kernels saturate memory long before compute limits regardless of depth accounting. GPU kernels consequently chase data reuse through shared memory tiling while launch overhead penalizes fine grained parallelism that work depth models reward. Cluster frameworks add shuffle serialization costs that depth analyses omit, which is why measured scaling curves bend below Brent predictions at large processor counts even for embarrassingly parallel stages.

Students should define work depth and processor saturation from Brent scheduling bounds. Students should trace parallel merge depth against total sorting work accounting. Students should contrast PRAM shared memory abstractions against MapReduce shuffle restrictions. Students should explain P completeness barriers limiting parallel speedup conjecturally. Students should explain roofline bandwidth bounds overriding depth predictions on hardware.

Students should check that depth floors achievable time regardless of processor count. Students should verify that greedy schedules achieve Brent time bounds empirically. Students should confirm that SIMD divergence taxes execution depth in lockstep models. Students should recheck circuit value sequentiality against parallel attempts. Students should examine carry lookahead depth against ripple addition chains. Students should test whether shuffle costs dominate model predictions at cluster scale. Students should sanity check speedup saturation against work depth processor ceilings.

Students should apply these mechanisms to a data pipeline parallelization plan. They should separate work reduction opportunities from depth bottlenecks in scaling forecasts. They should verify predictions against processor scaling measurements. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram work depth trees for parallel merge and prefix sum. They should calculate saturation processors from stated work and depth values. Finally, they should explain why depth, not work, caps speedup.

## Key ideas

- Work totals operations while depth chains dependencies.
- Brent schedules convert work depth and processors into time.
- Models hide different communication costs behind abstractions.
- P complete problems conjecture sequential barriers.
- Depth predicts scaling ceilings before hardware purchase.

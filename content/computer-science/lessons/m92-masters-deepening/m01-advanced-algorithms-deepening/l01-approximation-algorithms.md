# Approximation Algorithms and Hardness of Approximation

Many central optimization problems admit no efficient exact algorithm unless P equals NP, so approximation theory asks a sharper question: how close to optimal can a polynomial time algorithm guarantee to get, and where do the barriers provably lie. This lesson develops how approximation ratios formalize guarantees, how greedy and LP rounding strategies achieve them for covering and scheduling problems, and how PCP theorem based hardness results pin down the best possible ratios. Students finish by explaining why a factor of two for vertex cover is easy and improving it is a research frontier, and why some problems resist approximation beyond tiny margins.

An approximation algorithm returns a solution whose cost lies within a proven factor of optimal on every input. Vertex cover by maximal matching achieves factor two: each matched edge forces at least one endpoint into the cover, and the matched edges are disjoint, so the cover has at most twice the optimal endpoints. Set cover greedy chooses sets by cost per newly covered element and guarantees a logarithmic factor tied to the harmonic numbers, essentially optimal unless P equals NP by Feige's hardness result. Scheduling, facility location, and traveling salesman variants each carry their own characteristic ratios, from PTAS schemes whose accuracy improves polynomially at exponential cost to constant factor methods that run fast.

LP rounding converts linear programming relaxations into algorithms. The LP optimum lower bounds the integer optimum, and randomized rounding selects elements with probability equal to fractional values, repairing violations while controlling expected cost. Primal dual methods grow dual variables until complementary slackness constructs feasible primal solutions directly. Semidefinite programming strengthened relaxations for problems like Max Cut, where the Goemans Williamson random hyperplane rounding achieves the famous 0.878 factor, unmatched by any algorithm under complexity assumptions derived from the Unique Games Conjecture. Relaxation strength thus decides algorithm quality before rounding begins.

Hardness of approximation rests on the PCP theorem and gap amplification techniques. PCP claims with probabilistic verification push the boundary between satisfiable instances and instances where at most a constant fraction of clauses can be satisfied, converting NP hardness into inapproximability for Max Three SAT and beyond. The reduction chain from Max Three SAT through Max Cut to vertex cover in general graphs shows why factor improvements stall at known constants. Inapproximability results are conditional on P not equal NP, and occasionally on stronger assumptions, which is why approximation frontiers move slowly and map assumptions explicitly.

Students should define approximation ratio guarantees against optimal cost on worst case inputs. Students should trace maximal matching factor two analysis for vertex cover. Students should explain LP rounding with randomized selection and repair controlling expected cost. Students should attribute inapproximability barriers to PCP gap amplification reductions.

Students should check that disjoint matched edges force optimal covers to pay per edge. Students should verify that greedy set cover cost tracks harmonic guarantees empirically. Students should confirm that fractional LP optima lower bound integer costs. Students should recheck Max Cut hyperplane rounding achieving its constant factor. Students should examine PCP verifier randomness against query complexity tradeoffs. Students should test whether improved ratios would collapse assumed separations. Students should sanity check approximation guarantees on small exhaustive instances.

Students should apply these mechanisms to a large logistics optimization. They should separate instances where exact methods remain feasible from those needing guaranteed approximations. They should verify predictions against lower bounds from relaxations. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram maximal matching vertex cover with its factor two counting argument. They should calculate greedy set cover cost against harmonic bounds on a small instance. Finally, they should explain why better ratios require stronger complexity assumptions to break.

## Key ideas

- Approximation ratios guarantee cost against optimal on every input.
- Matching and greedy arguments prove classic factor bounds.
- LP and SDP rounding turn relaxations into algorithms.
- PCP results pin hardness barriers for many problems.
- Stronger relaxations decide achievable approximation quality.

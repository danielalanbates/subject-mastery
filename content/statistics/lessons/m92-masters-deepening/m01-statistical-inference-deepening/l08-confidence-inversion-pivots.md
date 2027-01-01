# Confidence by Inversion and Pivotal Quantities

Confidence intervals arise by inverting hypothesis tests: parameter values failing rejection at level alpha form the interval, guaranteeing coverage by construction wherever tests are exact. This lesson develops pivotal quantities whose distributions are parameter free enabling exact inversion, test inversion with nuisance parameters handled through profiling and supremum methods, and confidence distributions attempting posterior like readings of frequentist intervals. Students finish by explaining why every confidence interval is secretly a family of tests, and where inversion breaks under discrete data and boundary parameters.

A pivot is a function of data and parameter whose distribution is free of unknowns. Student t statistics pivot normal means with unknown variance, F ratios pivot variance comparisons, and probability integral transforms pivot continuous distributions toward uniformity. Inversion solves pivot inequalities for the parameter, yielding intervals with exact coverage at every parameter value simultaneously. Two sided intervals allocate tail probabilities while equal tailed and shortest variants distribute error differently with different length properties. Pivotal construction is the gold standard where available, which is regrettably rare outside transformation models.

Test inversion generalizes beyond pivots. Accepting parameter values whose tests fail to reject at level alpha defines confidence sets automatically with coverage inherited from test size. Nuisance parameters force choices: profiling maximizes over nuisance values giving approximate inversion, supremum methods guarantee coverage conservatively at length cost, and conditional approaches eliminate nuisance through ancillaries. Berger Boos adjustments refine supremum conservatism by bounded nuisance searches. Likelihood ratio inversion is profile inversion under ratio statistics, connecting this lesson to Wilks theory where calibrations are asymptotic rather than exact.

Discrete data breaks exactness into conservatism. Binomial intervals by test inversion must cover at least nominal levels, with Clopper Pearson guaranteed coverage purchased by wider intervals than Wilson score alternatives achieving average coverage closer to nominal. Randomized intervals restore exactness by splitting atoms with auxiliary randomness, a theoretical device practice replaces with mid p adjustments. Boundary parameters produce one sided intervals degenerating to half lines, coverage holding while information content varies. Confidence distributions attempt to read intervals as posterior distributions over parameters, useful heuristically yet lacking probability semantics frequentist intervals never claimed.

Simultaneous confidence multiplies inversion questions. Scheffé projections invert F tests to cover all linear contrasts simultaneously, paying width for family wise protection across infinitely many statements. Bonferroni and Holm adjustments invert multiplicity corrected tests coordinate wise, trading width against family error control conventions. Selective inference after data driven model selection breaks naive inversion entirely, since intervals must condition on selection events that used the same data, a modern correction literature now formalizes through polyhedral conditioning.

Students should derive confidence sets by inverting acceptance regions of tests. Students should trace pivotal quantities solving inequalities into exact intervals. Students should contrast profiling against supremum nuisance parameter inversion. Students should explain discrete conservatism in exact binomial intervals. Students should explain simultaneous inversion protecting families of confidence statements.

Students should check that inverted acceptance regions match test rejection boundaries. Students should verify that pivotal distributions are parameter free by construction. Students should confirm that profile inversion preserves asymptotic coverage. Students should recheck supremum methods guaranteeing coverage conservatively. Students should examine randomized intervals restoring exactness at atoms. Students should test whether score intervals improve average coverage over exact intervals. Students should sanity check coverage by simulation across parameter grids.

Students should apply these mechanisms to a small sample proportion report. They should separate exact coverage guarantees from interval width costs. They should verify predictions against simulated coverage at boundary proportions. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram test inversion from acceptance regions to confidence sets. They should calculate Clopper Pearson bounds from stated counts. Finally, they should explain why intervals inherit guarantees from tests.

## Key ideas

- Inversion turns test acceptance regions into confidence sets.
- Pivots with parameter free distributions invert exactly.
- Profiling handles nuisance parameters approximately.
- Supremum inversion guarantees coverage conservatively.
- Discrete data forces exactness into conservatism tradeoffs.

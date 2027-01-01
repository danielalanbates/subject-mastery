# Kernel Density Estimation Theory

Kernel density estimators smooth empirical distributions with bandwidth controlled kernels, trading bias against variance through rates that curse dimensionality provably. This lesson develops bias expansions showing second order kernels eliminating first order bias terms, bandwidth selection by cross validation and plug in rules estimating curvature functionals, and boundary corrections preventing density leakage outside support. Students finish by explaining why optimal bandwidths shrink slowly with sample size, and how dimension raises smoothing costs exponentially.

Kernel estimator averages kernel shaped bumps centered at observations, normalized by bandwidth h controlling smoothing width. Bias expansion for symmetric second order kernels shows leading bias proportional to h squared times density second derivative, while variance scales inversely with n h times kernel energy. Mean integrated squared error minimization balances the terms, optimal h decaying as n to minus one fifth in one dimension with branch constants depending on curvature integrals and kernel moments. Higher order kernels cancel more bias terms at negative density costs requiring reflection corrections. Boundary regions suffer asymmetric kernel truncation bias until reflection or boundary kernels restore uniformity.

Bandwidth selection operationalizes the tradeoff. Plug in rules estimate curvature functionals from pilot estimates, requiring preliminary bandwidths and normal reference fallbacks. Least squares cross validation minimizes estimated integrated squared error directly from data with variability in selected bandwidths that practitioners smooth through biased cross validation variants. Rule of thumb normal scale selectors anchor defaults in unimodal cases while oversmoothing multimodal structure the estimator exists to reveal. Adaptive bandwidths varying with pilot density address heterogeneous smoothness, Abramson bandwidths widening in sparse regions and narrowing where data concentrate.

Dimensionality curse quantifies costs. Optimal rates degrade as dimension grows, kernel estimators in ten dimensions requiring astronomically larger samples for one dimensional accuracy. Dimension reduction through projection pursuit, sufficient dimension reduction for regression targets, and manifold adapted kernels respond structurally rather than computationally. Conditional density and regression versions inherit curse amplified by conditioning dimension. Modern nonparametric practice therefore pairs kernels with dimension reduction assumptions stated in methods, never presenting raw high dimensional kernel estimates as assumption free.

Kernel regression adapts smoothing to conditional means. Nadaraya Watson estimators average responses with weights from covariate kernels, suffering boundary and design density bias that local linear fitting removes through slope estimation at each point. Local polynomial orders trade bias orders against variance inflation, with local linear the default balancing both. Bandwidth selection by leave one out cross validation targets prediction error rather than density curvature, practitioner guidance that diverges from density plug in rules where conditional variance varies strongly across covariate space.

Students should derive bias variance expansions for kernel estimators from kernel moments. Students should compute optimal bandwidth rates from integrated squared error minimization. Students should contrast plug in selectors against cross validation bandwidth choices. Students should explain boundary leakage corrections in density estimation. Students should contrast local constant bias against local linear boundary behavior in kernel regression.

Students should check that second order kernels cancel first order bias terms. Students should verify that variance scales inversely with bandwidth times sample size. Students should confirm that cross validation bandwidths track curvature functionals. Students should recheck reflection corrections at support boundaries. Students should examine adaptive bandwidths widening in sparse regions. Students should test whether higher order kernels produce negative density estimates. Students should sanity check integrated estimates against histogram benchmarks.

Students should apply these mechanisms to a species abundance density mapping study. They should separate bandwidth bias from sampling variance in map uncertainties. They should verify predictions against cross validated bandwidths and boundary treatments. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram kernel bumps over sample points at two bandwidths. They should calculate optimal bandwidth scaling from stated sample sizes. Finally, they should explain why smoothing rates degrade with dimension.

## Key ideas

- Kernels smooth samples with bandwidth controlling resolution.
- Bias variance balance sets optimal bandwidth rates.
- Plug in and cross validation selectors estimate curvature costs.
- Boundary leakage needs reflection or boundary kernels.
- Dimension curses smoothing exponentially without structure.

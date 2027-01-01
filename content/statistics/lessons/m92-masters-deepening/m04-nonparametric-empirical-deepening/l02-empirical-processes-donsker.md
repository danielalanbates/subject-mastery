# Empirical Processes and Donsker Theory

Empirical process theory studies supremum deviations between empirical distributions and truths uniformly over function classes, with Donsker classes guaranteeing weak convergence to Gaussian processes that underpin M estimation asymptotics. This lesson develops Glivenko Cantelli uniform laws from bracketing entropy conditions, Donsker central limit theorems in function spaces with tightness requirements, and maximal inequalities controlling suprema through covering numbers. Students finish by explaining why uniform convergence over infinitely many functions can still hold, and how entropy integrals decide it.

Glivenko Cantelli classes converge uniformly in probability under entropy conditions measuring class complexity. Bracketing numbers count upper lower envelope pairs approximating functions within L1 brackets, polynomial growth rates ensuring uniform laws through finite subclass approximations. VC dimension bounds bracketing for indicator classes arising in classification and thresholding problems. Uniformity over functions converts pointwise laws into results about data driven function selection, the foundation when estimators choose among infinite candidates. Indicators of half lines converge uniformly by monotonicity alone, the classical empirical distribution result.

Donsker classes strengthen convergence to weak convergence in l infinity of function space toward Brownian bridges indexed by functions. Tightness plus finite dimensional convergence characterizes the limit, chaining arguments controlling increments through entropy integrals in generic chaining bounds of Talagrand. Uniform entropy integrals fail for classes too rich, where empirical processes escape tightness and supremum deviations explode, the mathematical form of overfitting. M estimators, minimum distance fits, and machine learning empirical risk minimizers inherit asymptotics exactly when their criterion classes are Donsker. Cross fitting in modern causal inference exists largely to circumvent Donsker restrictions kernel and forest learners violate.

Maximal inequalities quantify suprema before limit theory. Symmetrization replaces centered empirical processes by Rademacher averages conditionally, decoupling complexity from distribution specifics. Contraction lemmas pass Lipschitz transformations through Rademacher complexities without inflation beyond Lipschitz constants. Dudley entropy integrals bound expected suprema by chaining increments across scales, technology behind learning theory generalization bounds. Multiplier bootstraps and empirical process central limit variants extend the toolkit computationally, Gaussian multiplier processes simulating suprema distributions for inference after model selection.

U statistics and von Mises functionals inherit the theory directly. Symmetric kernels averaged over distinct observation tuples form U statistics whose projections onto single observations drive asymptotic normality through Hájek projections. Degenerate U statistics of order two converge instead to weighted chi squared chaos limits, theory behind independence tests and variance component score tests. Functional delta methods transfer empirical process convergence through Hadamard differentiable maps, turning Donsker inputs into estimator limit distributions for quantiles, correlations, and smooth functionals generally.

Students should derive uniform laws from bracketing entropy growth conditions. Students should trace Donsker tightness plus finite dimensional limits characterizing Gaussian processes. Students should explain symmetrization converting empirical suprema to Rademacher averages. Students should apply Dudley entropy integrals bounding expected suprema through chaining. Students should explain Hajek projections driving U statistic asymptotic normality.

Students should check that bracketing numbers grow polynomially for Glivenko Cantelli classes. Students should verify that VC classes satisfy uniform entropy conditions. Students should confirm that Donsker failures manifest as non tight empirical processes. Students should recheck symmetrization inequalities conditionally on samples. Students should examine chaining scale contributions to supremum bounds. Students should test whether learner classes violate Donsker conditions in causal applications. Students should sanity check supremum deviations against simulated empirical processes.

Students should apply these mechanisms to a machine learning risk minimization audit. They should separate function class complexity from sample size effects in generalization gaps. They should verify predictions against complexity dependent bounds and held out errors. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram bracketing approximations for a function class. They should calculate entropy integrals for stated covering growth rates. Finally, they should explain why uniform convergence survives infinite classes under entropy control.

## Key ideas

- Entropy conditions decide uniform laws over function classes.
- Bracketing numbers measure class complexity through envelopes.
- Donsker classes converge to Gaussian processes weakly.
- Symmetrization converts suprema to Rademacher averages.
- Chaining bounds suprema through multiscale entropy integrals.

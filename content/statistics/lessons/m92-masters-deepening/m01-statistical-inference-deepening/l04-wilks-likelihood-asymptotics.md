# Wilks Theorem and Likelihood Ratio Asymptotics

Wilks theorem states that twice the log likelihood ratio for testing nested hypotheses converges to chi squared with degrees of freedom equal to restriction count, giving one calibration for tests across parametric models. This lesson develops regularity conditions excluding boundary parameters and singular information, Bartlett corrections improving finite sample calibration, and profile likelihood intervals inverting the theorem for confidence regions. Students finish by explaining why the same chi squared cutoff serves logistic regression and variance component testing alike, and when that universality fails.

Likelihood ratio statistics compare maximized log likelihoods between full and restricted models. Taylor expansion around the true parameter plus central limit and delta method machinery shows the quadratic form converges to chi squared under smoothness, identifiability, and interior optima. Degrees of freedom count independent restrictions because the quadratic approximation lives in that dimensional subspace. Wald and score tests are asymptotically equivalent corollaries, each rearranging the same quadratic geometry with different evaluation points. Finite sample behavior separates them: Wald tests can misbehave under parameterization changes while likelihood ratios remain invariant, a documented reason software prefers ratio tests for nonlinear restrictions.

Bartlett corrections accelerate convergence by scaling statistics toward their chi squared means. Expected values of the statistic expand in inverse sample size terms derivable from likelihood cumulants, and dividing by the correction factor achieves higher order accuracy. F approximations in linear models are exact finite sample relatives under normality, showing the theorem improving rather than merely approximating in flagship cases. Boundary parameters break the expansion: variance components tested at zero produce mixtures of chi squared distributions because half the probability mass piles at the boundary. Confidence regions from inverting ratio statistics inherit these caveats wherever null values sit on boundaries.

Profile likelihood extends intervals beyond quadratic approximations. Inverting ratio tests parameter by parameter traces regions where nuisance parameters maximize likelihood freely, capturing asymmetric sampling distributions that Wald intervals symmetrize away. Reparameterization invariance makes profile intervals equivariant where Wald intervals are not. Signed root adjustments refine normal approximations to ratio statistics for scalar parameters. Applied practice calibrates ratio cutoffs by simulation when regularity doubts arise, treating Wilks as default whose failures diagnostics must earn.

Parametric bootstrap calibration operationalizes the theorem's doubts. Simulating datasets from fitted restricted models and recomputing ratio statistics builds empirical null distributions wherever asymptotics are suspect, at computing costs modern pipelines absorb routinely. Edge cases including singular information, weak identification, and nuisance parameters present only under alternatives show up as bootstrap distributions visibly departing from chi squared shapes. Analysts therefore treat Wilks calibration as the null hypothesis of test construction itself, retained when simulation, Bartlett corrections, and sample sizes agree.

Students should derive chi squared limits from quadratic expansions of log likelihood ratios. Students should trace degrees of freedom to independent restriction counts geometrically. Students should explain boundary mixtures replacing chi squared at parameter edges. Students should contrast profile inversion against Wald symmetric intervals under invariance. Students should explain parametric bootstrap calibrating ratio tests beyond asymptotics.

Students should check that interior optima and positive information verify regularity conditions. Students should verify that Bartlett factors improve small sample calibration empirically. Students should confirm that boundary tests produce chi squared mixtures. Students should recheck Wald instability under reparameterization in examples. Students should examine signed root refinements improving scalar calibrations. Students should test whether simulated ratio distributions match chi squared limits. Students should sanity check interval coverage against nominal levels by simulation.

Students should apply these mechanisms to a variance component significance test. They should separate boundary mixture corrections from standard chi squared calibration. They should verify predictions against simulated null distributions. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram quadratic approximation of log likelihood around restricted maxima. They should calculate ratio statistic degrees of freedom from restriction counts. Finally, they should explain why one cutoff calibrates many likelihood ratio tests.

## Key ideas

- Likelihood ratio statistics converge to chi squared under regularity.
- Degrees of freedom count independent restrictions.
- Bartlett corrections sharpen finite sample calibration.
- Boundary parameters mix chi squared distributions.
- Profile inversion builds invariant asymmetric intervals.

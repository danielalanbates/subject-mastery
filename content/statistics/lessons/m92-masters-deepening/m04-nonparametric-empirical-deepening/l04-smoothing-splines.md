# Smoothing Splines and Penalized Splines

Smoothing splines fit functions minimizing residual sum squares plus roughness penalties on integrated squared second derivatives, with smoothing parameters chosen by generalized cross validation balancing fit against wiggliness. This lesson develops Reinsch algorithmic solutions through banded linear systems, effective degrees of freedom from hat matrix traces quantifying fit complexity, and natural cubic spline bases reducing computation to knot dimension. Students finish by explaining why the smoothing spline interpolates in the limit of zero penalty, and how GCV approximates leave one out error efficiently.

The smoothing spline criterion penalizes curvature integrated over the domain, seeking functions in Sobolev spaces balancing fidelity against smoothness. Optimal solutions are natural cubic splines with knots at observed x values, a representer theorem result reducing infinite dimensional optimization to finite coefficient solving. Reinsch algorithms exploit banded structure in the penalized normal equations, computing fits in linear time for thousands of observations. Roughness penalty matrices derive from integrated squared second derivatives of the spline basis, positive semidefinite forms whose null space contains linear functions.

Effective degrees of freedom measure realized complexity under smoothing. Trace of the hat matrix mapping observations to fitted values counts equivalent parameters, interpolating to n as penalty vanishes and toward two for linear fits as penalty grows. Generalized cross validation estimates leave one out prediction error from hat matrix traces without refitting per omission, using trace of I minus hat squared denominators. GCV occasionally undersmooths at flat minima, remedied by restricted maximum likelihood treating smoothing parameters as variance ratios in mixed models. Gamma parameters in mixed model formulations expose random effect interpretations of spline coefficients as integrated Brownian motion priors.

Penalized regression splines replace exact solutions with basis expansions at chosen knots. B spline bases with difference penalties approximate smoothing splines at fraction of computation for large samples, penalty orders controlling null spaces and shrinkage targets. mgcv style REML selection automates smoothing parameters through marginal likelihoods, robust practice for generalized additive models extending responses beyond Gaussian. Knot placement and count become modeling choices whose sensitivity analysts report through basis dimension checks raising dimensions until estimates stabilize. Penalized smoothness thereby converts nonparametric regression into tuned semiparametric inference with honest complexity accounting.

Smoothing spline ANOVA decomposes multivariable fits additively. Partial spline models assign parametric effects to some components and penalized smooths to others, tensor product penalties extending the decomposition across interaction surfaces. Identifiability constraints center smooth components so main effects and interactions separate interpretably. Generalized additive models institutionalize the decomposition for non Gaussian responses through penalized IRLS where each smooth carries its own smoothing parameter selected jointly by REML.

Students should derive smoothing spline solutions as natural cubic splines at data knots. Students should trace effective degrees of freedom from hat matrix traces. Students should explain GCV leave one out approximation through trace denominators. Students should contrast exact smoothing splines against penalized B spline approximations. Students should explain additive decompositions separating main effects from interactions.

Students should check that penalty null spaces contain linear functions unpenalized. Students should verify that hat traces interpolate between linear and saturated fits. Students should confirm that GCV minima track leave one out errors. Students should recheck REML smoothing selection against GCV choices. Students should examine mixed model interpretations of spline coefficients. Students should test whether knot counts beyond stability thresholds change estimates. Students should sanity check fitted curves against local kernel alternatives.

Students should apply these mechanisms to a dose response curve estimation. They should separate smoothing parameter uncertainty from sampling variance in interval widths. They should verify predictions against cross validated fits at multiple penalties. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram penalized criterion tradeoffs across smoothing parameters. They should calculate effective degrees of freedom from hat matrix traces. Finally, they should explain why interpolation emerges as penalty vanishes.

## Key ideas

- Roughness penalties balance fit against curvature.
- Smoothing splines are natural cubics at data knots.
- Effective degrees of freedom count realized complexity.
- GCV approximates leave one out error through traces.
- Penalized bases approximate exact splines scalably.

# Exponential Families and Completeness

Exponential families write densities with sufficient statistics appearing linearly in exponents multiplied by natural parameters, unifying conjugacy, completeness, and convex duality in one algebraic frame. This lesson develops canonical parameterizations and cumulant generating functions linking means to derivatives, completeness of minimal sufficient statistics in full rank families, and Pitman Koopman Darmois restrictions showing why regular families with fixed dimension summaries are essentially exponential. Students finish by explaining why normal, Poisson, and gamma models share one inference technology, and when that technology breaks.

A regular exponential family writes density as exp of theta transpose T x minus kappa theta times base measure. Natural parameters theta live in an open set, the log normalizer kappa is convex, and its gradient gives the mean of T while its Hessian gives the covariance. Score equations equate observed sufficient averages to gradients, yielding moment matching automatically at maxima interior points. Random sample sufficient statistics are sums of individual T values, so dimension stays fixed as sample size grows, the regularity Pitman Koopman Darmois demands. Logistic regression illustrates the frame beyond sampling: canonical link functions are gradients of log normalizers for Bernoulli responses.

Completeness follows from analytic properties of moment generating functions in full rank exponential families. If an unbiased estimator of zero based on the complete sufficient statistic existed, moment uniqueness forces it almost surely zero, certifying completeness. Lehmann Scheffé then applies directly, which is why exponential family exercises chain factorization, completeness, and UMVU conclusions in sequence. Conjugate priors also fall out algebraically: prior densities in the same exponential form multiply likelihoods into posterior members of the family, with hyperparameters updated by sufficient sums. Beta binomial, gamma Poisson, and normal normal conjugacy are instances of one multiplication rule.

Boundary behavior breaks regularity instructively. Open parameter sets exclude endpoint uniform families whose sufficient statistics grow with sample size through maxima, violating fixed dimension summaries. Location families under regularity still fit after transformation, while scale families with support depending on parameters leave the regular class entirely. Curved exponential families constrain natural parameters to lower dimensional manifolds, where completeness of sufficient pairs can fail and UMVU existence becomes delicate. Diagnostic practice checks regularity conditions before invoking exponential family theorems, especially support dependence on parameters that invalidates factorization manipulations.

Variance functions carry the family into regression territory. For each mean value the family specifies a variance function V mu whose shape determines quasi likelihood estimating equations even when full distributions are misspecified. Canonical links equate linear predictors to natural parameters, while non canonical links separate mean modeling from distributional assumptions for robustness. Saddlepoint approximations extend exponential family calculations to tail probabilities with relative error accuracy, tools actuarial and reliability analysts use when normal approximations mislead in extremes.

Students should write densities in canonical exponential form identifying natural parameters and normalizers. Students should derive mean covariance duality from log normalizer derivatives. Students should prove completeness through moment uniqueness in full rank families. Students should explain conjugate prior multiplication within exponential families. Students should explain variance functions driving quasi likelihood estimating equations.

Students should check that natural parameter sets remain open in regular cases. Students should verify that score equations match observed sufficient averages. Students should confirm that Hessian covariances stay positive definite interior. Students should recheck support independence from parameters in regularity conditions. Students should examine curved family completeness failures concretely. Students should test whether conjugate updates match posterior computations. Students should sanity check family membership against fixed dimension sufficiency growth.

Students should apply these mechanisms to a new response distribution modeling choice. They should separate exponential family convenience from support regularity failures in model selection. They should verify predictions against likelihood computations in canonical form. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram normalizer convexity linking means and covariances. They should calculate conjugate updates for a Poisson gamma pair. Finally, they should explain why fixed dimension sufficiency forces exponential form.

## Key ideas

- Natural parameters multiply sufficient statistics in exponents.
- Log normalizer derivatives give means and covariances.
- Full rank families have complete sufficient statistics.
- Conjugacy is multiplication within the same family.
- Support depending on parameters breaks regularity assumptions.

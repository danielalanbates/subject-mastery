# Maximum Likelihood Estimation

The maximum likelihood estimator chooses the parameter that makes the observed data most probable. For a density family $f_\theta$, with likelihood $L(\theta) = \prod_i f_\theta(X_i)$ and log-likelihood $\ell(\theta) = \sum_i \log f_\theta(X_i)$, the MLE maximizes $L$ or $\ell$ over $\theta$. This lesson develops MLE computation, invariance, and asymptotic theory.

Canonical computations build fluency. For normal samples with unknown mean and variance, the MLEs are $\bar{X}_n$ and the divisor-$n$ sample variance — biased but consistent. For exponential samples with rate $\lambda$, the MLE is $1 / \bar{X}_n$. For Bernoulli trials, the MLE of $p$ is the sample proportion. Score equations $\ell'(\theta) = 0$ solve most regular problems; boundary maxima and non-differentiable likelihoods need direct analysis. Exponential families — normal, Poisson, gamma, binomial, beta — have likelihoods whose sufficient statistics are sums of canonical statistics, and MLEs solve moment-matching equations $\text{observed mean of } T = \mathbb{E}_\theta[T]$.

Invariance is the signature property: if $\hat{\theta}$ is the MLE of $\theta$ and $\phi = g(\theta)$ is a reparametrization, then $g(\hat{\theta})$ is the MLE of $\phi$. Method-of-moments estimators lack this coherence. Fisher information $I(\theta) = \mathbb{E}_\theta[(\ell'(\theta))^2] = -\mathbb{E}_\theta[\ell''(\theta)]$ measures curvature: the Cramér-Rao bound says every unbiased estimator has variance at least $I(\theta)^{-1} / n$, and MLEs asymptotically attain it. Observed information $-\ell''(\hat{\theta})$ estimates curvature from the realized sample.

Asymptotics crown the method. Under regularity — differentiability in quadratic mean, support independent of $\theta$, finite information — the MLE is consistent and asymptotically normal:

$$\sqrt{n} (\hat{\theta}_n - \theta) \xrightarrow{d} N(0, I(\theta)^{-1}).$$

Wald intervals $\hat{\theta} \pm z_{\alpha/2} \sqrt{I(\hat{\theta})^{-1} / n}$ and likelihood-ratio tests $\Lambda = 2(\ell(\hat{\theta}) - \ell(\theta_0)) \to \chi^2$ follow. Maximum likelihood also fails instructively: unbounded likelihoods at degenerate parameters, nonexistent MLEs such as the normal location problem in mixture models with collapsing variance, and inconsistency in incidental-parameter problems with dimension growing with $n$ — the Neyman-Scott counterexample. Penalized likelihood and Firth corrections repair small-sample bias; EM algorithms compute MLEs with latent variables by alternating expectation and maximization.

Computation deserves equal billing with theory. Direct maximization by Newton iterations on the score, Fisher scoring replacing observed by expected information, and EM for latent variable models cover most practice; automatic differentiation now supplies exact gradients and Hessians for likelihoods written as programs, with Hamiltonian Monte Carlo exploring the same geometry for Bayes. Profile likelihood eliminates nuisance parameters by maximizing over them at each target value, producing intervals with better small-sample behavior than Wald intervals when likelihoods are skewed. Penalization toward priors — ridge-like shrinkage in likelihood language — trades the MLE's variance for stability, the bridge to the Bayesian lesson that follows.

Standard errors from observed information complete the computational picture: the inverse Hessian at the optimum estimates the covariance matrix, delta-method standard errors transport them through reparametrizations, and profile intervals read crossings of the log-likelihood curve directly. When Hessians are singular or maxima sit at boundaries, asymptotics change character — mixtures of chi-squares replace chi-squares, and bootstrap calibrations become the honest route.

For practice, students should derive the MLE for the uniform distribution on $[0, \theta]$ — it is the sample maximum, at the boundary, and is superefficient, a standard warning that regularity excludes $\theta$-dependent support. They should compute Fisher information for the Poisson mean and verify the sample mean attains Cramér-Rao. Finally, they should show invariance concretely: from the exponential MLE $\hat{\lambda} = 1 / \bar{X}$, derive the MLE of the mean $1 / \lambda$ and verify it equals $\bar{X}$.

## Key ideas
- MLE maximizes the likelihood; score equations and exponential-family moment matching compute it.
- Invariance under reparametrization distinguishes MLE from method of moments.
- Fisher information gives the Cramér-Rao bound and asymptotic variance.
- Asymptotic normality with variance $I^{-1}/n$ under regularity conditions; Wald and likelihood-ratio procedures follow.
- Boundary, mixture-degeneracy, and incidental-parameter failures mark the method's limits; EM computes latent-variable cases.

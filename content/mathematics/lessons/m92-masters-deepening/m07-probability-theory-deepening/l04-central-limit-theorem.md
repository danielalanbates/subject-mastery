# The Central Limit Theorem

Sums of many small independent contributions become Gaussian. The central limit theorem states that standardized sample means converge in distribution to the standard normal law, regardless of the underlying distribution's shape, provided the variance is finite. This lesson states the theorem precisely, sketches the characteristic-function proof, and develops the error theory that makes it usable: Berry-Esseen bounds, Edgeworth corrections, and large-deviation context.

Setup: $X_1, X_2, \dots$ independent and identically distributed with mean $\mu$ and variance $\sigma^2 \in (0, \infty)$. Let $S_n = X_1 + \cdots + X_n$. The Lindeberg-Levy central limit theorem states

$$\frac{S_n - n\mu}{\sigma \sqrt{n}} \xrightarrow{d} N(0, 1),$$

convergence in distribution to standard normal. Equivalently $\bar{X}_n$ is approximately normal with mean $\mu$ and variance $\sigma^2 / n$. The theorem explains the ubiquity of the normal law: measurement errors, sample means, sums of multinomial counts, and diffusion approximations are all standardized sums. The Lindeberg-Feller generalization replaces identical distributions with triangular arrays under the Lindeberg condition preventing any single term from dominating — the precise "many small contributions" hypothesis.

The characteristic-function proof is short enough to present. Standardize to mean zero and variance one. The standardized sum's characteristic function is $\varphi(t / \sqrt{n})^n$, where $\varphi$ is the common characteristic function. Taylor expansion at zero, $\varphi(u) = 1 - u^2 / 2 + o(u^2)$, gives $\varphi(t / \sqrt{n})^n \to e^{-t^2 / 2}$ pointwise, and Levy's continuity theorem converts pointwise convergence of characteristic functions to convergence in distribution. Every step uses only finite variance through the second-order Taylor term. Martingale and Stein's method proofs give rates and generality that characteristic functions hide.

Rates matter for practice. Berry-Esseen bounds the Kolmogorov distance between the standardized sum's distribution function and $\Phi$, the normal distribution function, by $C \mathbb{E}|X_1 - \mu|^3 / (\sigma^3 \sqrt{n})$ when the third absolute moment is finite: error of order one over root n, with explicit although non-sharp constants. Edgeworth expansions add correction terms involving skewness $\kappa_3 / (6 \sqrt{n}) (1 - x^2) \phi(x)$ and improve accuracy to order one over n. For lattice distributions the expansion carries oscillatory terms from the continuity correction in the local limit theorem. Students should know which refinement their application needs: confidence intervals need Berry-Esseen honesty; density approximations to one over n accuracy need Edgeworth.

Large deviations are the other tail regime. Cramér's theorem describes $\mathbb{P}(\bar{X}_n \approx a)$ for $a$ far from $\mu$ decaying exponentially in $n$ with rate given by the Legendre transform of the log moment generating function. Moderate deviations interpolate between central limit scaling and large deviations. The central limit theorem is a local statement about fluctuations of order $\sqrt{n}$; rare-event probabilities live outside it and need exponential tilting. Insurance ruin probabilities, queueing overflow, and hypothesis testing error exponents all live in the large-deviation regime.

Student's t-statistics are this lesson plus Slutsky's theorem with estimated variance replacing known $\sigma$: self-normalized sums converge to the same normal law when the sample variance is consistent. Bootstrap methods re-center and resample to estimate the error the central limit theorem leaves behind, effectively simulating the Edgeworth correction distribution-free. In high dimensions the classical theorem degrades — maxima of sums, not sums themselves, dominate — and modern high-dimensional probability replaces Gaussian limits with Gaussian approximation bounds in supremum norms over rectangles, the theory behind large-scale multiple testing.

For practice, students should verify the characteristic function computation for standardized Bernoulli sums and identify the limit $e^{-t^2/2}$. They should compute a Berry-Esseen bound order for exponential samples with $n = 1000$ and comment on whether normal approximation at the 0.01 level is justified. Finally, they should derive a confidence interval for a population mean from the central limit theorem and compute the sample size needed for margin of error $0.05$ at $\sigma = 3$.

## Key ideas
- Central limit theorem: standardized sums converge in distribution to $N(0,1)$ under finite variance.
- Lindeberg condition generalizes to non-identical summands with no dominant term.
- Characteristic functions prove the theorem via Taylor expansion and Levy continuity.
- Berry-Esseen gives one-over-root-n error bounds; Edgeworth adds skewness corrections.
- Large deviations govern far tails exponentially, outside central limit scaling.

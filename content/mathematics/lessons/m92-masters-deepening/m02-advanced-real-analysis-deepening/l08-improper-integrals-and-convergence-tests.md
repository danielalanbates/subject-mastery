# Improper Integrals and Convergence Tests

Proper integrals live on bounded intervals with bounded integrands. Improper integrals remove one or both restrictions by taking limits, and the central question becomes convergence: does the limiting value exist finitely? This lesson builds the theory of improper integrals of the first and second kind and proves the comparison and limit tests that decide convergence in practice.

An improper integral of the first kind has an unbounded interval: $\int_a^{\infty} f(x) \, dx$ is defined as the limit of $\int_a^R f(x) \, dx$ as $R \to \infty$, when the limit exists finitely. An improper integral of the second kind has an unbounded integrand near a finite endpoint: $\int_a^b f(x) \, dx$ with $f$ blowing up at $b$ is the limit of integrals over $[a, b - \varepsilon]$ as $\varepsilon \to 0^+$. Both kinds converge or diverge; divergence to infinity and oscillatory non-existence are both failures, and students should distinguish them. The integral $\int_1^{\infty} \frac{\sin x}{x} \, dx$ converges conditionally — the limit exists though absolute convergence fails — while $\int_1^{\infty} \frac{1}{x} \, dx$ diverges to infinity and $\int_1^{\infty} \sin x \, dx$ has no limit at all.

The comparison test is the workhorse. For nonnegative $f$ and $g$ locally integrable, if $f \leq g$ on the relevant region and $\int g$ converges, then $\int f$ converges. The limit comparison test relaxes pointwise domination to asymptotic proportionality: if $f(x) / g(x)$ tends to a positive finite limit, the two integrals share their fate. The $p$-integral calibrates everything:

$$\int_1^{\infty} \frac{1}{x^p} \, dx \text{ converges} \iff p > 1, \qquad \int_0^1 \frac{1}{x^p} \, dx \text{ converges} \iff p < 1.$$

Memorize the two thresholds and most convergence questions become comparisons against them. Near infinity, decay faster than $1/x$ is needed; near zero, blow-up slower than $1/x$ is tolerated. The singularity $x^{-1/2}$ at zero is integrable; the tail $x^{-2}$ at infinity is integrable; the borderline $1/x$ fails at both ends, logarithmically.

Absolute versus conditional convergence must be kept separate. If $\int |f|$ converges, then $\int f$ converges — this is the dominating idea from Lebesgue theory in Riemann clothing. The converse fails: $\int_1^{\infty} \frac{\sin x}{x} \, dx$ converges by integration by parts, which exploits cancellation, while $\int_1^{\infty} \frac{|\sin x|}{x} \, dx$ diverges by comparison on intervals where sine is bounded below. Dirichlet's test generalizes the integration-by-parts argument: if $f$ decreases monotonically to zero at infinity and the accumulated integral of $g$ stays bounded, then $\int f g$ converges. In Lebesgue theory these conditionally convergent integrals simply do not exist as integrals; they remain improper Riemann integrals, a distinction the measure module already flagged.

Two classical computations reward the machinery. The Gaussian integral evaluates by a polar trick: squaring the integral converts it to a double integral over the plane, polar coordinates give $\int_0^{\infty} e^{-r^2} \cdot r \, dr$ times an angular factor, and the value is $\sqrt{\pi}$:

$$\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}.$$

The gamma function $\Gamma(s) = \int_0^{\infty} t^{s-1} e^{-t} \, dt$ converges for $s > 0$ by comparison near zero against $t^{s-1}$ and near infinity against exponential decay, satisfies $\Gamma(s+1) = s \Gamma(s)$ by parts, and extends the factorial: $\Gamma(n) = (n-1)!$ for positive integers.

For practice, students should classify $\int_2^{\infty} \frac{dx}{x (\ln x)^2}$ by substituting $u = \ln x$ and recognizing a $p$-integral with $p = 2$, hence convergent. They should test $\int_0^1 \frac{dx}{\sqrt{x}}$ and $\int_0^1 \frac{dx}{x}$ against the second-kind threshold. Finally, they should prove $\int_1^{\infty} \frac{\sin x}{x} \, dx$ converges by integration by parts, writing it as a boundary term plus an absolutely convergent integral, and confirm absolute divergence by restricting to intervals where $|\sin x| \geq 1/2$.

## Key ideas
- Improper integrals are limits of proper integrals; convergence must be established, not assumed.
- First kind: unbounded interval. Second kind: unbounded integrand at a finite endpoint.
- $p$-integrals calibrate both ends: tails need $p > 1$, endpoint blow-ups need $p < 1$.
- Comparison and limit comparison decide most cases; Dirichlet's test handles oscillation and conditional convergence.
- Absolute convergence implies convergence, not conversely; conditional cases live outside Lebesgue integration.

# The Lebesgue Integral Construction

The integral is defined in three steps, each forced by the previous one. First, simple functions get an explicit formula. Second, nonnegative measurable functions inherit the integral by approximation. Third, signed functions are handled by splitting into positive and negative parts. Nothing is swept under a limiting rug: at each step we check that the definition does not depend on choices made along the way.

For a nonnegative simple function $\varphi = \sum_k a_k \mathbf{1}_{A_k}$ with disjoint measurable sets $A_k$, the integral is

$$\int_X \varphi \, d\mu = \sum_k a_k \, \mu(A_k).$$

The formula is weighted area: each height $a_k$ contributes in proportion to the measure of the region where the function takes that height. Two checks matter. The value does not depend on how the simple function is written, because refining a representation subdivides the sets and additivity of the measure gives the same sum. And the integral is monotone and linear on simple functions, both by direct computation with common refinements.

For a nonnegative measurable function $f$, choose simple functions $\varphi_n$ increasing to $f$, as constructed in the previous lesson, and define

$$\int_X f \, d\mu = \lim_{n \to \infty} \int_X \varphi_n \, d\mu = \sup_n \int_X \varphi_n \, d\mu.$$

The limit exists because the integrals increase and are bounded above by any fixed approximating integral. Independence of the approximating sequence is the one real theorem here: if $\varphi_n$ and $\psi_n$ both increase to $f$, interlace them through $\theta_n = \min(\varphi_n, \psi_n)$, which is still simple and still increases to $f$, and monotonicity forces both limits to equal the limit along $\theta_n$. The integral is therefore well defined, nonnegative, monotone, and linear for nonnegative functions, with linearity proved by approximating sums and using the simple case plus limiting.

A signed measurable function writes as $f = f^+ - f^-$, and we set $\int f = \int f^+ - \int f^-$ whenever at least one of the two terms is finite, with the convention that infinity minus a finite number is infinity. The function is called integrable when both terms are finite, equivalently when $\int |f| < \infty$. Integrability of $f$ is the same as integrability of the absolute value of $f$, which is the criterion analysis uses constantly: to test a function, integrate its absolute value. Linearity extends to all integrable functions, and monotonicity holds with the obvious care about infinities.

Homogeneity deserves one explicit sentence because it is used silently everywhere. For a nonnegative constant, the integral of the scaled function is the constant times the integral, even when the integral is infinite. For negative scalars the positive and negative parts swap roles, and the absolute value of the constant appears instead. The triangle inequality for integrals says that the absolute value of the integral is at most the integral of the absolute value. It follows by applying monotonicity with the negative part and the positive part as bounds, or more directly from the estimate that the absolute difference of two nonnegative integrals is at most their sum.

A first genuine computation shows the machinery earning its keep. Let $f$ be the indicator of a measurable set $E$. Then $f$ is already simple, so $\int_E 1 \, d\mu = \mu(E)$: measure is integration of one. More interestingly, let $f(x) = 1/x$ on $(0,1]$. Truncating at height $n$ gives simple approximations whose integrals are the areas under the truncated curve; those areas grow like $\log n$ and diverge, so $f$ is not integrable on $(0,1]$, matching the calculus intuition that the improper integral diverges. The same truncation argument on $[1, \infty)$ for $f(x) = 1/x^2$ gives bounded partial integrals converging to one, proving integrability and computing the value. These are the first integrals where the limit is taken inside the definition rather than as an improper Riemann limit, and the next lesson shows why that order is powerful.

For practice, students should compute $\int_0^1 x \, dx$ by dyadic simple approximation and verify convergence to one half. They should prove that a nonnegative simple function has integral zero only when it is zero almost everywhere. And they should show that if $f$ is integrable and $g$ agrees with $f$ almost everywhere, then $g$ is integrable with the same integral, a fact whose proof previews the almost-everywhere language used from here on.

## Key ideas
- Simple functions integrate by the finite formula $\int \varphi = \sum_k a_k \mu(A_k)$.
- Nonnegative measurable functions integrate by increasing simple approximation; the value is independent of the sequence.
- Signed functions split as $f = f^+ - f^-$; integrability means $\int |f| < \infty$.
- Measure is the integral of an indicator: $\int \mathbf{1}_E = \mu(E)$.
- Linearity, monotonicity, and the triangle inequality hold for the Lebesgue integral.

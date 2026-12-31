# Uniform Convergence and Series of Functions

Pointwise convergence of functions is too weak to preserve the properties analysis cares about: limits of continuous functions can be discontinuous, integrals of limits need not equal limits of integrals, and derivatives need not converge to the derivative of the limit. Uniform convergence is the strengthening that repairs all three failures at once. This lesson defines it, proves the preservation theorems, and applies them to series of functions and power series.

Recall the definition: $f_n$ converges uniformly to $f$ on a set $S$ when the largest error goes to zero,

$$\sup_{x \in S} |f_n(x) - f(x)| \longrightarrow 0.$$

Equivalently, for every $\varepsilon > 0$ there is $N$ such that for all $n \geq N$ and all $x \in S$, $|f_n(x) - f(x)| < \varepsilon$. The single $N$ working for the whole set is the point — uniform convergence means the convergence is simultaneous everywhere, not merely eventual at each point separately.

Three preservation theorems justify the concept. First, a uniform limit of continuous functions is continuous: the three-epsilon argument approximates $f$ uniformly by a continuous $f_n$, uses continuity of $f_n$ at the point, and lets the errors sum. Second, uniform convergence commutes with Riemann integration on $[a,b]$:

$$\lim_{n \to \infty} \int_a^b f_n(x) \, dx = \int_a^b \lim_{n \to \infty} f_n(x) \, dx,$$

because the integral of the error is at most $(b-a)$ times the supremum error. Third, if $f_n$ are differentiable, $f_n'$ converge uniformly to $g$, and the $f_n(a)$ converge, then the limit function is differentiable with derivative $g$. The third theorem needs uniform convergence of the derivatives, not of the functions themselves — a distinction students must not blur.

The Weierstrass M-test is the workhorse for series. If there are constants $M_k$ with $|u_k(x)| \leq M_k$ on $S$ for all $x$, and $\sum_k M_k$ converges, then $\sum_k u_k(x)$ converges uniformly on $S$, indeed absolutely and uniformly. The proof compares tails with tails of the numerical majorant series. A uniform limit of partial sums is continuous when each term is continuous, and termwise integration is legal. Power series are the flagship application.

A power series centered at $a$ has the form

$$\sum_{k=0}^{\infty} c_k (x - a)^k.$$

There is a radius of convergence $R$ in $[0, \infty]$ such that the series converges absolutely for $|x - a| < R$ and diverges for $|x - a| > R$. Inside the open interval of convergence the sum is infinitely differentiable, derivatives are given by termwise differentiation, and the series may be integrated term by term. The radius is computed by the ratio or root test applied to $|c_k|$. Taylor series are power series whose coefficients are derivatives at the center divided by factorials: $c_k = \frac{f^{(k)}(a)}{k!}$, converging to $f$ exactly when the remainder in Taylor's theorem tends to zero.

The boundary points $x = a \pm R$ are genuinely individual questions: the series may converge, diverge, or converge conditionally at each endpoint, and Abel's theorem relates endpoint convergence to continuity up to the boundary. Students should expect to test endpoints separately every time. Examples fix the landscape. The geometric series $\sum x^k$ has radius one, diverges at $x = 1$, and converges conditionally nowhere on the boundary except trivially. The alternating harmonic series $\sum (-1)^k / k$ has radius one and converges at both endpoints by the alternating series test. The exponential series $\sum x^k / k!$ has infinite radius by the ratio test, since successive terms shrink by the factor $|x|/(k+1)$.

Uniform convergence on compact subsets of the convergence interval is automatic for power series: on any closed subinterval strictly inside, coefficient bounds give a convergent geometric majorant. That is why termwise operations are safe inside the radius and delicate at the edge. The same M-test logic certifies Fourier series uniform convergence under smoothness hypotheses, a preview of the harmonic analysis sequence.

For practice, students should prove $f_n(x) = x^n$ converges uniformly on $[0, a]$ for $a < 1$ and not on $[0,1]$, computing the supremum error in each case. They should apply the M-test to $\sum \sin(kx)/k^2$ on the whole real line and conclude the sum is continuous and termwise integrable. Finally, they should find the radius of convergence of $\sum x^k / 2^k$ and analyze both endpoints separately.

## Key ideas
- Uniform convergence means supremum error tends to zero: one threshold works for the whole set.
- Uniform limits preserve continuity; uniform convergence commutes with integration.
- Differentiating the limit requires uniform convergence of the derivatives.
- Weierstrass M-test: a convergent numerical majorant gives absolute uniform convergence of a series.
- Power series converge absolutely inside their radius, are smooth there, and support termwise calculus; endpoints are separate questions.

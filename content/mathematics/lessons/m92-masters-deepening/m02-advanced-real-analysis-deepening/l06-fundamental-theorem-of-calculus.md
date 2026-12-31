# The Fundamental Theorem of Calculus

Differentiation and integration look like inverse operations, and the fundamental theorem makes that precise in two directions. The first part says that accumulating the values of a continuous function produces an antiderivative. The second part says that any antiderivative evaluates an integral by subtraction of endpoint values. Together they convert integration problems into algebra for those with antiderivatives, and they justify the entire computational apparatus of calculus.

Fix a continuous function $f$ on $[a,b]$ and define its accumulation function

$$F(x) = \int_a^x f(t) \, dt, \qquad a \leq x \leq b.$$

The first fundamental theorem states that $F$ is differentiable and $F'(x) = f(x)$ for every $x$. The proof is a squeeze: the difference quotient $\frac{F(x+h) - F(x)}{h}$ is the average of $f$ over a short interval, and continuity forces that average toward $f(x)$ as $h \to 0$. Precisely, $m_h \leq \frac{F(x+h)-F(x)}{h} \leq M_h$ where $m_h$ and $M_h$ are the minimum and maximum of $f$ on the short interval, and both tend to $f(x)$ by continuity. For $h < 0$ the inequalities swap but the squeeze is identical. In Lebesgue terms, the same conclusion holds at almost every point for locally integrable $f$, with $F'(x) = f(x)$ at every Lebesgue point; the classical statement assumes continuity to get it everywhere.

The second fundamental theorem follows by uniqueness of antiderivatives. If $G$ is any differentiable function with $G' = f$ on $[a,b]$, then $G - F$ has derivative zero everywhere, hence is constant by the mean value theorem, hence $G(b) - G(a) = F(b) - F(a)$. Therefore

$$\int_a^b f(x) \, dx = G(b) - G(a) \qquad \text{whenever } G' = f.$$

Integration becomes endpoint evaluation. This is the theorem students use daily; the first part is the one that explains why differentiation and integration are inverse operations at all, and why the constant of integration is unavoidable — antiderivatives differ by constants, exactly the kernel of differentiation.

Three computational corollaries deserve explicit statement. Substitution is the chain rule read through the second theorem: if $u = g(x)$ is differentiable, then $\int f(g(x)) g'(x) \, dx = \int f(u) \, du$ with adjusted limits. Integration by parts is the product rule read similarly:

$$\int_a^b u \, dv = \left[ u v \right]_a^b - \int_a^b v \, du.$$

Partial fractions decomposes rational integrands into pieces with known antiderivatives, completing the classical integration toolkit for rational functions. Each formula is a differentiation rule run in reverse, which is why fluency in differentiation rules is prerequisite fluency.

Improper integrals extend the second theorem to unbounded intervals and unbounded integrands by limits. If $\int_a^R f$ converges as $R \to \infty$, the improper integral is that limit, and if $G$ is an antiderivative with $\lim_{R \to \infty} G(R)$ existing, the value is that limit minus $G(a)$. The next lesson develops convergence tests; the gamma function and Gaussian integral computations there are this theorem at work.

A subtle example shows the hypotheses mattering. The function $F(x) = x^2 \sin(1/x^2)$ for $x \neq 0$ and $F(0) = 0$ is differentiable everywhere, but its derivative is not Riemann integrable near zero because it oscillates with growing amplitude. The second theorem fails because the derivative is not integrable in the Riemann sense, even though it is Lebesgue integrable after absolute-value considerations fail too — the derivative is not Lebesgue integrable near zero either, since its absolute value blows up nonintegrably. Antiderivative existence is strictly weaker than integrability of the derivative. This is the kind of pathology the Lebesgue theory later resolves by changing the integral, not the derivative.

For practice, students should verify the first theorem directly for $f(x) = 1/x$ on $[1,2]$ by computing $F(x) = \ln x$ from the integral definition and differentiating. They should evaluate $\int_0^1 x e^x \, dx$ by parts, obtaining the value $1$. Finally, they should compute $\int_1^{\infty} e^{-x} \, dx$ as an improper integral, showing the antiderivative $-e^{-x}$ tends to zero at infinity and the value is $1/e$.

## Key ideas
- First theorem: the accumulation function of a continuous integrand differentiates back to the integrand.
- Second theorem: $\int_a^b f = G(b) - G(a)$ for any antiderivative $G$; proof by uniqueness up to constants.
- Substitution is the chain rule reversed; integration by parts is the product rule reversed.
- Improper integrals are limits of proper integrals, evaluated by limits of antiderivatives.
- Antiderivative of a derivative need not be integrable; hypotheses like continuity are load-bearing.

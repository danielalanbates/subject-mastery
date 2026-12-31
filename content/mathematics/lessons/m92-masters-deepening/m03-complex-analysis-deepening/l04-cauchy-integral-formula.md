# The Cauchy Integral Formula

Cauchy's integral formula says a holomorphic function is completely determined by its values on any surrounding contour. It is the single most consequential formula in complex analysis: analyticity, infinite differentiability, power series expansions, and the identity theorem all flow from it.

Let $f$ be holomorphic on and inside a closed contour $\gamma$, and let $a$ be a point inside. Then

$$f(a) = \frac{1}{2\pi i} \oint_{\gamma} \frac{f(z)}{z - a} \, dz.$$

The proof deforms the contour to a small circle around $a$ using Cauchy's theorem — the integrand is holomorphic in the region between the two contours — and then estimates the small circle integral: $\frac{f(z)}{z - a} = \frac{f(a)}{z - a} + \frac{f(z) - f(a)}{z - a}$, the first term integrates to $2\pi i f(a)$, and the second tends to zero as the radius shrinks by continuity of $f$. The kernel $\frac{1}{2\pi i (z - a)}$ is a reproducing kernel: integration against it reproduces the value at $a$.

Differentiating under the integral sign inside the formula gives derivatives of every order:

$$f^{(n)}(a) = \frac{n!}{2\pi i} \oint_{\gamma} \frac{f(z)}{(z - a)^{n+1}} \, dz.$$

Infinite differentiability is now a corollary: the right side makes sense for every $n$ as long as $f$ is holomorphic in a neighborhood of $a$. No real-variable analogue exists — real differentiable functions can fail to be twice differentiable, while complex differentiable once implies analytic. Expanding the kernel in a geometric series around the center of a disk produces the Taylor expansion of $f$ automatically, proving that holomorphic implies analytic with radius at least the distance to the boundary of the domain.

The maximum modulus principle follows by estimation. If $|f|$ attains a local maximum at an interior point $a$, the integral formula on small circles gives $|f(a)| \leq |f(a)|$ with equality only when $|f|$ is constant nearby; openness and connectedness then give constancy on the whole domain. In particular, a nonconstant holomorphic function on a bounded domain need not attain its supremum inside — the maximum escapes to the boundary, exactly as the extreme value theorem would later need compactness to guarantee in the real case. Entire nonconstant functions are unbounded near infinity, setting up Liouville's theorem.

Liouville's theorem states that a bounded entire function is constant. The proof estimates derivatives by the integral formula on circles of radius $R$: $|f^{(n)}(0)| \leq \frac{n! \, M}{R^n}$ where $M$ bounds $|f|$; letting $R \to \infty$ kills every derivative of positive order. The fundamental theorem of algebra is the famous corollary: a nonconstant polynomial $p$ has a root, because otherwise $1/p$ would be entire and bounded — tending to zero at infinity — hence constant, forcing $p$ constant.

Estimates from the formula also yield Cauchy estimates with teeth: bounds on a function on a large disk bound all derivatives at the center with factorial precision. These estimates power the theory of entire functions of exponential type, approximation theory, and the proof that power series have the largest possible radius dictated by singularities. Students should internalize the estimate $|f^{(n)}(a)| \leq \frac{n! M}{r^n}$ as the quantitative form of holomorphic rigidity.

For practice, students should compute $f(0)$ for $f(z) = e^z$ using the formula on the unit circle, evaluating the integral by parametrizing. They should derive $f'(a) = \frac{1}{2\pi i} \oint \frac{f(z)}{(z-a)^2} dz$ by differentiating under the integral sign and justifying the exchange. Finally, they should prove the fundamental theorem of algebra via Liouville, writing out the boundedness argument for $1/p$ carefully.

## Key ideas
- Cauchy formula: $f(a) = \frac{1}{2\pi i} \oint \frac{f(z)}{z - a} dz$; boundary values determine interior values.
- Differentiating under the integral gives all derivatives: holomorphic implies infinitely differentiable and analytic.
- Maximum modulus: interior maxima force constancy; suprema escape to the boundary.
- Liouville: bounded entire functions are constant, by Cauchy estimates on large circles.
- Corollary: every nonconstant complex polynomial has a root.

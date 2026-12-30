# Contour Integrals and Cauchy's Theorem

Integration along a path in the complex plane is defined by parametrizing the path. For a piecewise smooth curve $\gamma(t) = x(t) + i y(t)$, the contour integral of a continuous $f$ is

$$\int_{\gamma} f(z) \, dz = \int_a^b f(\gamma(t)) \, \gamma'(t) \, dt,$$

computed as a complex line integral. Parametrize a line segment, a circular arc, or a piecewise path and the same formula applies piece by piece. The integral depends on the path, not just the endpoints, unless $f$ has the special property that Cauchy's theorem identifies.

Cauchy's theorem states that if $f$ is holomorphic on an open set containing a closed contour and its interior, and the contour is a simple closed curve over which the winding is well behaved, then

$$\oint_{\gamma} f(z) \, dz = 0.$$

The standard sufficient hypotheses are: $f$ holomorphic on a simply connected open set, or holomorphic on and inside a nice closed contour. The proof reduces to Green's theorem in the plane applied to the real and imaginary parts, where the Cauchy-Riemann equations make the boundary integrand a perfect differential. Goursat's proof avoids assuming continuous second derivatives and is the modern standard, but the content is the same: the integral around a closed loop vanishes because the equations say the form is closed.

The consequences transform computation. Homotopy invariance: deforming a path within a region where $f$ is holomorphic does not change the integral, as long as endpoints stay fixed. Path independence: $\int_{\gamma} f$ between two points depends only on the endpoints, so an antiderivative exists on simply connected domains where $f$ is holomorphic. Define $F(z) = \int_{z_0}^{z} f(\zeta) \, d\zeta$ along any path; path independence makes $F$ well defined, and differentiating gives $F' = f$. This is the fundamental theorem of calculus in complex form, and it holds with no continuity assumption on $f'$ beyond holomorphicity itself.

When the domain is not simply connected, holes matter. On the punctured plane, the function $1/z$ has integral $2\pi i$ around the unit circle, computed directly: parametrizing $z = e^{it}$ gives $\int_0^{2\pi} \frac{ie^{it}}{e^{it}} dt = 2\pi i$. The loop cannot be contracted without crossing the singularity at zero, Cauchy's theorem does not apply, and the residue is born. The winding number $\frac{1}{2\pi i} \oint_{\gamma} \frac{dz}{z - a}$ counts how many times $\gamma$ wraps around $a$, and the general Cauchy theorem says the integral of a holomorphic function over $\gamma$ is $2\pi i$ times the sum of residues at enclosed singularities weighted by winding numbers. The residue theorem, two lessons ahead, is this statement made computational.

Contour integration also evaluates real integrals that elementary methods cannot. Integrals of rational functions and transforms of functions like $\int_{-\infty}^{\infty} \frac{dx}{x^2 + 1} = \pi$ are computed by closing a contour in a half-plane and shrinking contributions, a technique whose every step is Cauchy's theorem plus decay estimates. Jordan's lemma supplies the estimates for integrals involving exponentials. Students should see contour integration as the first place in the curriculum where a purely complex theorem pays cash in real analysis problems.

For practice, students should compute $\int_{\gamma} z \, dz$ along the unit circle counterclockwise by parametrization, obtaining zero, and contrast with $\int_{\gamma} \frac{dz}{z} = 2\pi i$ on the same contour. They should verify path independence of $e^z$ by exhibiting the antiderivative $e^z$. Finally, they should show that for $f$ holomorphic on $\mathbb{C}$ minus the origin with a pole of order two at zero, the integral around the unit circle is $2\pi i$ times the coefficient of $z^{-1}$ in its Laurent expansion — computing the residue in a case where the function value blows up fastest.

## Key ideas
- Contour integral: $\int_{\gamma} f(z)\,dz$ by parametrizing the path.
- Cauchy's theorem: the integral around a closed contour inside a holomorphic domain is zero.
- Path independence on simply connected domains yields complex antiderivatives.
- $\oint dz/z = 2\pi i$ around the unit circle; holes and winding numbers are measured by residues.
- Contour methods evaluate real integrals elementary calculus cannot reach.

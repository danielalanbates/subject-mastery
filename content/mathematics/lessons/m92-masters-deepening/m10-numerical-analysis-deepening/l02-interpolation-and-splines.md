# Interpolation and Splines

Given values $f(x_i)$ at nodes $x_0, \dots, x_n$, interpolation builds a function through them. The unique degree-$n$ polynomial is Lagrange and Newton forms; equispaced nodes oscillate wildly (Runge's phenomenon), Chebyshev nodes fix it, and splines — piecewise polynomials — trade global exactness for local control. This lesson develops interpolation theory and its error bounds.

Lagrange basis $\ell_j(x) = \prod_{k \neq j} \frac{x - x_k}{x_j - x_k}$ gives $p(x) = \sum_j f(x_j) \ell_j(x)$ directly. Newton's divided differences build $p$ incrementally: adding a node appends one term, nested evaluation is stable and fast. Hermite interpolation matches derivatives too. Error term: $f(x) - p(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!} \prod_k (x - x_k)$ for some $\xi$ — node placement enters through the product, and Chebyshev nodes minimize its maximum on an interval, clustering at endpoints where equispaced polynomials misbehave. Runge's function $1/(1 + 25x^2)$ on equispaced nodes diverges near ends while Chebyshev nodes converge geometrically: node choice is convergence theory, not taste.

Piecewise approaches sidestep global oscillation. Linear interpolation has $O(h^2)$ error; cubic splines — piecewise cubics with continuous first and second derivatives, natural or not-a-knot boundary conditions — achieve $O(h^4)$ with a tridiagonal solve, local support, and shape control suitable for data. B-splines give a stable local basis for spline spaces, the backbone of isogeometric analysis and computer graphics curve design: Bézier curves are Bernstein-basis polynomials with convex hull control points, de Casteljau's algorithm evaluating stably.

Multivariate scattered interpolation hardens: tensor products work on grids, radial basis functions $\sum c_j \phi(\| x - x_j \|)$ handle scattered data at dense-solve cost, with flat-limit and conditioning tradeoffs professionalized in meshfree methods. Spectral methods interpolate at Chebyshev nodes globally for smooth problems, exponential convergence replacing algebraic.

Approximation in the large continues the theme. Piecewise linear finite elements and piecewise polynomial splines are the same idea at different degrees: local bases, sparse systems, convergence rates governed by smoothness and degree. B-spline collocation solves differential equations directly in spline spaces — isogeometric analysis merges CAD geometry (Bézier and NURBS surfaces) with simulation meshes, one basis serving design and analysis. Approximation theory's other direction, best approximation characterizes spaces by widths: Kolmogorov $n$-widths measure optimal linear information, nonlinear widths (wavelets, $n$-term approximation) adapt to singularities where linear methods stall.

Rational interpolation extends reach where polynomials fail: Padé approximants match Taylor coefficients with rational functions, converging in domains with poles that defeat polynomials, and AAA algorithm computes near-best rational approximants adaptively from samples — model reduction and system identification run on it. Loewner-frame and barycentric formulas keep rational interpolation stable in floating point. The pattern across this lesson: local beats global for rough data, spectral beats local for smooth data, rational beats both near poles.

Shape preservation is splines' other virtue: monotone data interpolants that overshoot create negative concentrations and invalid probabilities, and Fritsch-Carlson monotone cubic Hermite interpolation sacrifices a derivative order for guaranteed monotonicity. PCHIP in every scientific library is that compromise standardized. Tension splines and Akima's local slopes offer alternative local compromises between smoothness and fidelity.

For practice, students should construct the Newton interpolant for $e^x$ at nodes $0, 1, 2$ and evaluate the error bound at $x = 1.5$ using the third derivative. They should demonstrate Runge oscillation numerically for $1/(1 + 25x^2)$ at equispaced versus Chebyshev nodes with $n = 10, 20$, reporting maxima. Finally, they should set up the natural cubic spline equations for four data points and explain why the system is tridiagonal.

## Key ideas
- Lagrange and Newton forms give the unique interpolant; error is $f^{(n+1)}$ times the nodal product.
- Equispaced nodes Runge-oscillate; Chebyshev nodes converge geometrically for analytic functions.
- Cubic splines give $O(h^4)$ local interpolation with tridiagonal solves.
- B-splines and Bézier bases stabilize spline computation and design.
- Spectral accuracy needs global smooth structure; splines handle rough data locally.

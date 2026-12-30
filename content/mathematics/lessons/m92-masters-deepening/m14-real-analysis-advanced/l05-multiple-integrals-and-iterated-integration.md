# Multiple Integrals and Iterated Integration

Double integrals over rectangles and general regions compute volumes and masses in higher dimensions. Iterated integrals evaluate them slice by slice, Fubini-Tonelli theorems from measure theory justify order changes, and Jacobian changes of variables reshape regions. This lesson develops multiple Riemann integrals with the care the first measure module promised.

For continuous $f$ on a rectangle $[a, b] \times [c, d]$, $\iint_R f$ is the limit of Riemann sums $\sum f(\xi_i, \eta_j) \Delta A_i$. Iterated representation: $\iint_R f \, dA = \int_a^b \int_c^d f(x, y) \, dy \, dx$ when inner integrals exist continuously — Fubini for continuous functions on rectangles by uniform continuity and Riemann sums. For general regions $D$ between graphs $y = g_1(x)$ to $g_2(x)$, $\iint_D f = \int \int_{g_1(x)}^{g_2(x)} f \, dy \, dx$; swapping order redraws the region description with inverse boundary curves — elementary region gymnastics that decide most textbook problems.

Change of variables: for $C^1$ diffeomorphism $\Phi$ with Jacobian determinant $J$, $\iint_{\Phi(R)} f = \iint_R (f \circ \Phi) |J|$. Polar coordinates $(r, \theta)$ with $J = r$ convert disks to rectangles; cylindrical and spherical coordinates iterate the trick. Improper multiple integrals and absolute convergence questions return to Tonelli's theorem from measure theory: nonnegative integrands iterate unconditionally, signed need $\iint |f| < \infty$.

Triple integrals and iterated volume computations extend mechanically; Dirichlet's formula $\iiint_{x + y + z \leq 1} x^{a-1} y^{b-1} z^{c-1} = \frac{\Gamma(a) \Gamma(b) \Gamma(c)}{\Gamma(a + b + c + 1)}$ over the simplex shows Beta-Gamma algebra in geometric dress. Mass, moments, centroids, and moments of inertia are double and triple integrals with physical weights — center of mass formulas are expectations in disguise, probability measures on regions.

Tonelli's theorem in the Riemann setting needs care: nonnegative Riemann integrable functions on rectangles iterate in either order by uniform approximation, but improper and discontinuous cases route through Lebesgue theory where Tonelli holds unconditionally for measurable nonnegative integrands. Dirichlet regions with curved boundaries test order-swapping skill: describing the same region by vertical slices versus horizontal slices, boundary curves inverted, is the core computational move, with singular integrands at corners testing integrability judgments.

Change of variables in higher dimensions uses $|\det D\Phi|$ as local volume ratio, orientation signs dropped for integrals, kept for forms. Spherical coordinates' Jacobian $r^2 \sin \varphi$ is the same determinant in disguise. Improper integrals over unbounded regions converge absolutely or not by comparison with radial majorants, Gaussian integrals over $\mathbb{R}^n$ factorizing by Tonelli into products of one-dimensional integrals — the measure module's Gamma computations in geometric form. Moment-of-inertia tensors and inertia ellipsoids are second-moment integrals with physical distributions.

Improper region integrals over unbounded domains test comparison discipline: Gaussian decay integrates over all space by Tonelli factorization, polynomial tails converge or diverge by radial $p$-tests generalizing the one-dimensional thresholds. Volume computations by slicing — Cavalieri's principle in Pepin's modern dress — remain the fastest route to moments of revolution solids and cross-sectional areas.  Pappus centroid theorems convert selected volumes and surface areas into line integrals, closing the loop with the next lesson.

For practice, students should evaluate $\iint_R xy \, dA$ over the unit square by iteration in both orders and compare. They should compute the volume under $z = 1 - x^2 - y^2$ over the unit disk by Cartesian iteration, then by polar coordinates, verifying agreement. Finally, they should set up (not fully evaluate) the triple integral for the centroid of the tetrahedron with vertices at the origin and unit points on the axes, bounds in all orders.

## Key ideas
- Double integrals as Riemann-sum limits; iteration slices regions by coordinate graphs.
- Fubini justifies order swaps for continuous and absolutely integrable integrands; Tonelli for nonnegative.
- Jacobian change of variables reshapes regions: polar, cylindrical, spherical are instances.
- Dirichlet's simplex formula links multiple integrals to Gamma functions.
- Mass, centroids, and moments are weighted multiple integrals.

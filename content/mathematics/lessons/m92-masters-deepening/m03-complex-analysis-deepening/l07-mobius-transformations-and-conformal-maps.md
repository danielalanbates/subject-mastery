# Mobius Transformations and Conformal Maps

Holomorphic functions with nonzero derivative are locally rotations scaled — conformal maps preserving angles. The simplest nontrivial conformal maps are the Mobius transformations, fractional linear maps of the Riemann sphere, and they organize the geometry of the complex plane: circles to circles, half-planes to disks, and the moduli of shapes in transformation problems.

A Mobius transformation has the form

$$T(z) = \frac{az + b}{cz + d}, \qquad ad - bc \neq 0,$$

extended to the Riemann sphere $\hat{\mathbb{C}} = \mathbb{C} \cup \{\infty\}$ by $T(\infty) = a/c$ and $T(-d/c) = \infty$. On the sphere these are exactly the conformal automorphisms: bijective, holomorphic with holomorphic inverse, preserving cross-ratios. Every Mobius transformation is a composition of translations, rotations, scalings, and the inversion $z \mapsto 1/z$. The group is $PGL(2, \mathbb{C})$, the projective general linear group, finite-dimensional — six real dimensions — in beautiful contrast to the infinite-dimensional automorphism groups of disks as Riemann surfaces.

Their geometric signature: Mobius transformations map circles and lines (circles through infinity on the sphere) to circles and lines, and preserve angles. Three points determine a transformation uniquely: given distinct $z_1, z_2, z_3$ and target points $w_1, w_2, w_3$, the cross-ratio

$$(z_1, z_2, z_3, z) = \frac{(z - z_1)(z_3 - z_2)}{(z - z_2)(z_3 - z_1)}$$

set equal to the corresponding cross-ratio in $w$ solves for $z$. The Cayley transform $w = \frac{z - i}{z + i}$ maps the upper half-plane conformally onto the unit disk, carrying the real axis to the unit circle; time and frequency domain problems pass between these geometries constantly in signal processing and control theory.

General conformal maps solve boundary value problems. The Riemann mapping theorem asserts that any two proper simply connected open subsets of the sphere differing from the whole sphere are conformally equivalent — in plane terms, every simply connected proper domain is biholomorphic to the unit disk. The map is unique once three boundary normalizations are fixed. Physical content: harmonic functions, steady-state temperatures, and potentials solve Dirichlet problems on a complicated domain by pulling back via the conformal map to the disk or half-plane, where Poisson's formula gives solutions explicitly. Numerical conformal mapping is an industry in aerodynamics and electrostatics for exactly this reason.

Fixed points and dynamics classify the maps. A Mobius transformation has one or two fixed points on the sphere; elliptic, parabolic, and loxodromic types describe orbit behavior under iteration, the seed of holomorphic dynamics. Translation $z \mapsto z + 1$ is parabolic with fixed point at infinity; dilation $z \mapsto 2z$ is loxodromic with fixed points $0$ and $\infty$. Iteration pictures — Julia sets for $z^2 + c$ — generalize this: transcendental and polynomial dynamics grow from the same conformal rigidity.

Students should note what conformality forbids. Nonconstant holomorphic maps are open maps: images of open sets are open, boundaries map to boundaries (for homeomorphic maps), and local injectivity follows from $f'(z_0) \neq 0$ by the inverse function theorem. A holomorphic bijection cannot fold, tear, or branch except at critical points where $f' = 0$, and covering behavior is completely understood by lifting. This rigidity is why complex analysis feels geometric in a way real multivariable calculus does not.

For practice, students should find the Mobius transformation mapping $-1, 0, 1$ to $i, 1, -i$ respectively by equating cross-ratios and solving. They should verify the Cayley transform sends the real axis onto the unit circle minus the point $1$. Finally, they should classify $T(z) = \frac{z + 1}{z - 1}$ by its fixed points and describe its action on the unit disk qualitatively.

## Key ideas
- Mobius transformations $T(z) = \frac{az+b}{cz+d}$ are the conformal automorphisms of the Riemann sphere.
- They map circles and lines to circles and lines, preserve cross-ratios, and three points determine one.
- The Cayley transform swaps upper half-plane and unit disk geometry.
- Riemann's theorem: every proper simply connected planar domain is conformally a disk.
- Holomorphic maps are open and angle-preserving where the derivative is nonzero.

# Harmonic Functions and the Schwarz Lemma

The real and imaginary parts of a holomorphic function are harmonic: each satisfies Laplace's equation $\Delta u = u_{xx} + u_{yy} = 0$. Harmonic functions are the potentials of physics — temperatures in steady state, electrostatic fields in charge-free regions — and their complex characterization gives them mean value properties, maximum principles, and uniqueness theorems with concrete computational content. This lesson develops harmonic functions and proves the Schwarz lemma, the rigidity estimate behind hyperbolic geometry and the Riemann mapping theorem's bounds.

Differentiating the Cauchy-Riemann equations twice and adding gives $\Delta u = 0$ and $\Delta v = 0$: harmonicity is necessary. Conversely, every harmonic function on a simply connected domain is locally the real part of a holomorphic function, its harmonic conjugate obtained by integrating the conjugate differential. Globally on the disk, harmonic conjugates always exist. Poisson's formula for the disk writes the harmonic function as an average of boundary values against the Poisson kernel, and the mean value property states that a harmonic function equals its average over any circle centered at the point, and over any ball:

$$u(a) = \frac{1}{2\pi} \int_0^{2\pi} u(a + r e^{i\theta}) \, d\theta.$$

Maximum principles follow for harmonic functions just as for holomorphic modulus: a nonconstant harmonic function attains neither maximum nor minimum inside a domain. Boundary values therefore control the interior completely — the mathematical content of the Dirichlet problem's uniqueness.

The Schwarz lemma is the quantitative jewel. Let $f$ be holomorphic on the unit disk with $f(0) = 0$ and $|f(z)| \leq 1$ throughout. Then $|f(z)| \leq |z|$ for all $z$ in the disk, and $|f'(0)| \leq 1$. Equality in either conclusion forces $f(z) = e^{i\gamma} z$, a rotation. The proof considers $g(z) = f(z)/z$ with $g(0) = f'(0)$: the singularity at zero is removable, $g$ is holomorphic, and the maximum principle on slightly smaller disks bounds $|g| \leq 1$ inside, giving both conclusions at once. Identity maps are extremal among self-maps of the disk fixing the origin — the disk's rotations are its most expansive self-maps.

Applications cascade. Iterating the lemma underlies the proof of the Riemann mapping theorem by extremal methods: among normalized conformal maps, the extremal one has maximal derivative at the center, and the lemma's rigidity characterizes it. In dynamics, the lemma bounds how fast iterates of a disk self-map fixing a point can spread. In geometric function theory it implies the Koebe quarter theorem's direction: univalent functions on the disk cover at least a quarter-disk under normalization, because the inverse branch cannot compress too aggressively. Pick's lemma generalizes Schwarz to hyperbolic metrics, founding the Schwarz-Pick theorem that holomorphic maps contract the Poincare metric — the bridge from complex analysis to hyperbolic geometry.

A concrete harmonic computation shows the theory earning its keep. The function $u(x, y) = x^3 - 3xy^2$ is the real part of $z^3$, harmonic because $u_{xx} = 6x$ and $u_{yy} = -6x$ cancel. Its conjugate is $v(x, y) = 3x^2 y - y^3$. Temperature distributions, stream functions in fluid flow, and electrostatic potentials all arise this way: choose a holomorphic function whose real part matches boundary data via conformal transplant, read off the physics. Complex variable methods in applied mathematics are, at bottom, this lesson scaled up.

For practice, students should verify $u(x,y) = e^x \cos y$ is harmonic and find its conjugate, recognizing $e^z$. They should prove the mean value property for harmonic functions from the Cauchy integral formula applied to power series terms. Finally, they should apply the Schwarz lemma to show that a holomorphic self-map of the disk with an interior fixed point and derivative of modulus one there is a rotation, and conclude it is a disk automorphism composed appropriately.

## Key ideas
- Real and imaginary parts of holomorphic functions satisfy Laplace's equation $\Delta u = 0$.
- Harmonic functions have the mean value property and obey maximum principles.
- Harmonic conjugates exist locally, and globally on simply connected domains.
- Schwarz lemma: disk self-maps fixing zero contract by $|f(z)| \leq |z|$, extremal only for rotations.
- Schwarz-Pick turns the lemma into hyperbolic contraction, underpinning conformal mapping theory.

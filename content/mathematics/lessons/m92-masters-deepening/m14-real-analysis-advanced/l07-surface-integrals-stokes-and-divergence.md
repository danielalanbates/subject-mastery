# Surface Integrals, Stokes' Theorem, and the Divergence Theorem

In three dimensions, flux integrals over surfaces and circulation along curves are governed by Stokes' theorem and the divergence theorem — Green's theorem's spatial generalizations. This lesson develops surface integrals, both theorems, and their conservation-law meanings.

For a parametrized surface, the vector area element is the cross product of the two partial derivatives, scaled by the parameter area element; orientation comes from the cross product's direction. The flux of a field through the surface is the double integral of the field dotted with that vector area element. Scalar surface integrals use the length of the cross product instead. Graph surfaces have area element given by the square root of one plus the squared gradient length, in practice.

Stokes' theorem: circulation of $\mathbf{F}$ around boundary curve $C$ of oriented surface $S$ equals flux of curl through $S$: $\oint_C \mathbf{F} \cdot d\mathbf{r} = \iint_S (\nabla \times \mathbf{F}) \cdot \mathbf{n} \, dS$. Independence of spanning surface for fixed boundary (when curl flux through closed surfaces vanishes on the region) is the physical content: circulation is a property of the loop's homology class. Kelvin-Stokes in electromagnetism: $\nabla \times \mathbf{E} = -\partial \mathbf{B} / \partial t$ is Faraday's law in differential form.

Divergence theorem: $\iiint_V \nabla \cdot \mathbf{F} \, dV = \iint_{\partial V} \mathbf{F} \cdot \mathbf{n} \, dS$. Sources inside equal flux out — mass conservation, Gauss's law $\nabla \cdot \mathbf{E} = \rho / \epsilon_0$ integrated. Both theorems are instances of the generalized Stokes theorem $\int_M d\omega = \int_{\partial M} \omega$ for differential forms, Green's theorem included: one theorem, all dimensions, orientations bookkeeping.

Differential forms unify all three theorems: for a $k$-form $\omega$ on an $(k+1)$-manifold, $\int_M d\omega = \int_{\partial M} \omega$, with exterior derivative $d$ absorbing curl, divergence, and gradient as components. Stokes' theorem on manifolds with corners, fiber integration, and Cartan's formulas are the working generalizations in geometry and topology. Orientation conventions — outward normal first for divergence, right-hand rule for Stokes — are bookkeeping that forms language makes automatic.

Physical conservation laws are the theorems applied: Maxwell's four equations are two divergence statements (Gauss electric and magnetic) and two Stokes statements (Faraday and Ampère-Maxwell), integral and differential forms equivalent by these theorems. Fluid mass, momentum, and energy balances integrate divergence over control volumes identically. Numerical schemes preserving these structures — mimetic finite differences, finite exterior calculus — discretize the forms so discrete Stokes holds exactly, stability following from structure preservation.

Orientation errors are the standard failure mode: flux signs flip with normal choices, Stokes signs with boundary traversal direction, and consistency between them is the right-hand rule. Checking a computation against a symmetric special case — sphere flux by symmetry, circulation on circles — catches sign errors before they propagate into applications.  Kelvin's circulation theorem in fluid mechanics is Stokes' theorem with the circulation material invariant following fluid particles, vortex stretching quantified by the same surface integrals.  Conservation form PDEs are written in divergence form precisely so these theorems convert local balance laws into global budgets that survive discretization and numerical approximation schemes intact, everywhere and always in practice, and students check signs against symmetric cases before trusting computations.

For practice, students should compute flux of $\mathbf{F} = (x, y, z)$ through the unit sphere both by divergence theorem (volume integral of $3$) and by symmetry of surface integral. They should verify Stokes for $\mathbf{F} = (-y, x, 0)$ around the unit circle in the plane $z = 0$, and around the same circle as boundary of a hemisphere, curl flux agreeing. Finally, they should compute surface area of a sphere zone via scalar surface integral parametrization in spherical coordinates.

## Key ideas
- Flux integrals use $\mathbf{r}_u \times \mathbf{r}_v$ as oriented area element; scalar integrals use its magnitude.
- Stokes: circulation around boundary equals curl flux through any spanning surface.
- Divergence theorem: interior source integral equals boundary flux, conservation in theorem form.
- Generalized Stokes $\int_M d\omega = \int_{\partial M} \omega$ unifies Green, Stokes, divergence, and FTC.
- Maxwell's equations are these theorems with physical fields inserted.

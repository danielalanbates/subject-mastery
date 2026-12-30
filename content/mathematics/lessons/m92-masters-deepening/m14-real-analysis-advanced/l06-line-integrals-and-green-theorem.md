# Line Integrals and Green's Theorem

Line integrals accumulate a field along a curve: work integrals $\int_C \mathbf{F} \cdot d\mathbf{r}$ for vector fields, mass integrals $\int_C f \, ds$ against arc length. Green's theorem converts circulation around a plane region's boundary into a double integral of curl. This lesson develops line integrals, path independence, and Green applications.

For a piecewise $C^1$ curve $\mathbf{r}(t)$, $\int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\mathbf{r}(t)) \cdot \mathbf{r}'(t) dt$; arc length $ds = |\mathbf{r}'(t)| dt$ gives $\int_C f \, ds = \int_a^b f(\mathbf{r}(t)) |\mathbf{r}'(t)| dt$, parametrization-invariant. Work integrals depend on path generally; conservative fields $\mathbf{F} = \nabla \phi$ give path-independent integrals equal to potential differences — gradient fields are curl-free on simply connected domains and conversely, the Poincaré lemma's plane case. Exactness in differential forms language: closed implies exact on stars and disks, cohomology measuring global failure on annuli — circulation around holes is the obstruction, the same $2\pi i$ residues as complex analysis in real dress.

Green's theorem: for $C^1$ field $P, Q$ on a region $D$ with positively oriented boundary $C$, $\oint_C P dx + Q dy = \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA$. Corollaries compute areas $\frac{1}{2} \oint (x dy - y dx)$, fluxes of rotated fields, and moments via line integrals. Green's identities for gradients give divergence theorem in the plane: $\oint \mathbf{F} \cdot \mathbf{n} ds = \iint \nabla \cdot \mathbf{F}$ by swapping field components.

Flux versus circulation duality organizes proofs: rotating a field by ninety degrees exchanges line integral types and Green with divergence. Conservative fields have zero circulation around every loop in simply connected domains; irrotational fields ($\nabla \times \mathbf{F} = 0$) are conservative there — electrostatics' conservative electric field, potential theory's foundation. Flux forms and continuity equations $\nabla \cdot \mathbf{F} = \rho$ complete the physical picture: sources account for boundary flux exactly as Green's theorem dictates.

Path independence deepens with the Poincaré lemma: closed forms are exact on star-shaped domains by explicit homotopy operators integrating along rays, and de Rham cohomology measures the global obstruction on general domains — periods around holes, circulation integrals as pairings. Conservative field existence is $\mathbf{F}$ being a gradient; testing curl-vanishing plus domain topology decides it. Potential theory's Newtonian potentials are Green's theorem applied to singular fields, distribution derivatives at poles accounting for point sources.

Green's identities for scalar fields extend the theorem to second derivatives: $\iint_D (u \Delta v - v \Delta u) = \oint_{\partial D} (u \partial_n v - v \partial_n u) ds$, the workhorse integration-by-parts formula of PDE theory. Eigenvalue problems, energy estimates, and representation formulas for Poisson's equation all run through Green's identities. Line integral computations in complex analysis — the contour integrals of the complex module — are Green's theorem applied to Cauchy-Riemann pairs, winding numbers appearing as circulations of $d\theta$.

Green's theorem proofs by rectangle decomposition teach the method: internal edges cancel by orientation, boundary sums add to the double integral, and piecewise boundaries handle regions with holes by adding negatively oriented inner boundaries — winding and orientation bookkeeping students should execute once by hand on an annulus.

For practice, students should compute $\oint_C x \, dy - y \, dx$ around the unit circle counterclockwise both directly and by Green, verifying $2\pi$. They should test $\mathbf{F} = (2xy, x^2)$ for conservativeness, find its potential, and evaluate work from $(0,0)$ to $(1,1)$ along two paths. Finally, they should compute area enclosed by the astroid $x^{2/3} + y^{2/3} = 1$ in the first quadrant via the line-integral area formula with a parametrization.

## Key ideas
- Work integrals $\int \mathbf{F} \cdot d\mathbf{r}$ and mass integrals $\int f \, ds$ along curves.
- Conservative fields are gradients with path-independent work; closed forms are exact on simply connected domains.
- Green's theorem: boundary circulation equals double integral of curl; flux form gives divergence.
- Area via $\frac{1}{2} \oint (x \, dy - y \, dx)$ is Green's theorem with a linear field.
- Holes obstruct exactness: circulation around components measures cohomology.

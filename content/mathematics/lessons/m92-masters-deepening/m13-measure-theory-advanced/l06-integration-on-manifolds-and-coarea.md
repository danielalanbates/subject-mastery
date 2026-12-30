# Integration on Manifolds and the Coarea Formula

Change of variables for integrals generalizes from diffeomorphisms of $\mathbb{R}^n$ to Lipschitz maps between manifolds of different dimensions. The area formula integrates over images with Jacobian multiplicity; the coarea formula slices integrals by level sets. This lesson states both with their Jacobian weights and applications.

For Lipschitz $f : \mathbb{R}^n \to \mathbb{R}^n$, area formula: $\int_{\mathbb{R}^n} g(f(x)) J_f(x) dx = \int_{\mathbb{R}^n} \sum_{x \in f^{-1}(y)} g(y) dy$... precisely, $\int_A J_f(x) \, dx = \int_{\mathbb{R}^n} \#(A \cap f^{-1}(y)) \, dy$ for measurable $A$, where $J_f = |\det Df|$ almost everywhere by Rademacher's theorem. Counting preimages with multiplicity is the non-injective generalization of the diffeomorphism change of variables from the first measure module. Hausdorff measures $\mathcal{H}^k$ on metric spaces replace Lebesgue measure on $k$-rectifiable sets: surfaces in $\mathbb{R}^3$ integrate against $\mathcal{H}^2$.

For Lipschitz $f : \mathbb{R}^n \to \mathbb{R}^m$ with $n > m$, coarea formula: $\int_{\mathbb{R}^n} g(x) J_f(x) dx = \int_{\mathbb{R}^m} \int_{f^{-1}(y)} g \, d\mathcal{H}^{n - m} dy$, where $J_f = \sqrt{\det(Df \, Df^\top)}$ is the $m$-dimensional Jacobian. Level sets $f^{-1}(y)$ integrated slice by slice reconstruct the whole. Polar coordinates is coarea with $f(x) = |x|$: slices are circles, Jacobian one... precisely slicing by radius gives $\int g = \int_0^\infty \int_{|x| = r} g \, d\mathcal{H}^{n-1} dr$. Slicing theorems in geometric measure theory descend from this formula.

Applications include surface integrals over graphs (area formula with $f(x) = (x, \phi(x))$), Crofton formulas in integral geometry averaging intersections, and Sard's theorem guarantees almost every level is a smooth manifold for smooth $f$. Rectifiable sets and currents extend integration to singular objects: varifolds in geometric variational problems, Plateau's problem solutions as area-minimizing currents with boundaries in Federer-Fleming theory.

Rademacher's theorem is the regularity foundation: Lipschitz functions are differentiable almost everywhere, Jacobians exist almost everywhere, area and coarea formulas hold with almost-everywhere derivatives. Sard's theorem in Lipschitz form quantifies critical values' nullity. Rectifiable currents extend integration to chains with boundaries, Stokes' theorem surviving in Federer-Fleming form for normal currents — Plateau's problem solutions, calibrations certifying minimality by closed forms of comass one.

Hausdorff measure subtleties reward care: $\mathcal{H}^k$ on $k$-rectifiable sets agrees with weighted parametrizations; density theorems tie $\mathcal{H}^k$ ratios to approximate tangent planes almost everywhere. Minkowski content and tube formulas connect to Weyl's tube theorem for smooth submanifolds: volume of tubes is a polynomial in radius with curvature coefficients — heat kernel asymptotics of geometry. Integral geometry's kinematic formulas average intersections over rigid motions, Crofton counting line intersections by perimeter.

Jacobian-weighted formulas also power coarea proofs of isoperimetric inequalities and slicing arguments in geometric measure theory, where level-set areas control volumes through the formula applied with $f$ taken as the signed distance function to a hypersurface, coefficients comparing tube volumes to surface areas.  These formulas are everyday tools in imaging, relativity, and geometric variational problems where level sets carry the geometry.

For practice, students should verify area formula for $f(x) = 2x$ on $\mathbb{R}$ with $A = [0, 1]$: left side $\int_A 2 dx = 2$, right side image $[0, 2]$ counted once. They should derive polar coordinates from coarea with $f(x) = |x|$ on $\mathbb{R}^2$, identifying slice integrals as circle integrals. Finally, they should compute surface area of the graph of $\phi(x) = |x|^2$ over the unit disk by area formula, Jacobian $\sqrt{1 + 4|x|^2}$.

## Key ideas
- Area formula: Jacobian-weighted integrals count preimages with multiplicity for Lipschitz maps.
- Hausdorff measure extends integration to rectifiable sets and surfaces.
- Coarea formula slices integrals by level sets with $m$-dimensional Jacobian weights.
- Polar coordinates, surface areas, Crofton formulas are coarea instances.
- Sard regularity and currents extend the theory to singular variational objects.

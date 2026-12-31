# Power Series and Laurent Expansions

Holomorphic functions are analytic: near every point they equal a convergent power series. This lesson develops complex power series, their radii of convergence, and the Laurent expansion that describes functions in annuli around singularities — the tool that turns singularity behavior into algebra.

A complex power series $\sum_{k=0}^{\infty} c_k (z - a)^k$ converges absolutely in the disk $|z - a| < R$ and diverges outside it, where the radius $R$ is $\frac{1}{\limsup |c_k|^{1/k}}$ by the root test. Inside the disk, termwise differentiation and integration are legal, the sum is holomorphic, and its derivatives are the formally differentiated series. Every holomorphic function on a domain has such an expansion at each interior point, with radius at least the distance to the boundary — this is analyticity, proved from the Cauchy integral formula by expanding the kernel.

Taylor's theorem in the complex plane is thus a representation theorem, not an approximation with error: $f(z) = \sum_k \frac{f^{(k)}(a)}{k!} (z - a)^k$ exactly, inside the largest disk around $a$ where $f$ is holomorphic. The exponential series $\sum z^k / k!$ has infinite radius and defines $e^z$ on the whole plane. The geometric series $\sum z^k$ has radius one and defines $\frac{1}{1 - z}$ inside the unit disk; its analytic continuation to the punctured plane is the rational function, agreeing wherever both make sense. Continuation along different paths can produce different values around singularities — logarithmic and roots are the standard examples — leading to Riemann surfaces, beyond this module's scope but worth naming.

Laurent series describe annular regions. On an annulus $r < |z - a| < R$ where $f$ is holomorphic, $f$ expands uniquely as a two-sided series

$$f(z) = \sum_{k=-\infty}^{\infty} c_k (z - a)^k, \qquad c_k = \frac{1}{2\pi i} \oint \frac{f(\zeta)}{(\zeta - a)^{k+1}} \, d\zeta.$$

The negative-power part is the principal part, and it encodes the singularity at $a$: empty principal part means removable (after defining the value), finitely many negative terms means a pole, infinitely many means essential. The coefficient $c_{-1}$ is the residue, and the integral $\oint f$ around $a$ is $2\pi i c_{-1}$ — residues are contour integrals in algebraic form.

Three model expansions should be fluent knowledge. Near zero, $\frac{1}{z}$ is its own one-term Laurent series with residue one. The function $\frac{\sin z}{z}$ extends holomorphically across zero with value one; its Laurent series there is just its Taylor series $\sum (-1)^k z^{2k} / (2k+1)!$ with no negative terms, certifying the removable singularity. The function $e^{1/z}$ has an essential singularity at zero, since $e^{1/z} = \sum_{k=0}^{\infty} \frac{z^{-k}}{k!}$ has infinitely many negative powers; along the positive real axis it explodes superexponentially, along the negative axis it decays to zero, and Casorati-Weierstrass says its image of any punctured neighborhood of zero is dense in the plane.

Uniqueness of Laurent coefficients on a given annulus mirrors the identity theorem: two expansions of the same function on the same annulus coincide term by term. Changing the annulus changes the expansion — $\frac{1}{1-z}$ expands as a positive-power series inside the unit disk and as a negative-power series $\sum_{k=1}^{\infty} z^{-k}$ outside it. Students should compute both expansions once each to feel that Laurent expansions are local to annuli, not properties of the function alone.

For practice, students should find the radius of convergence of $\sum \frac{z^k}{k!}$ and of $\sum \frac{(z-1)^k}{2^k}$ by the root test. They should write the Laurent expansion of $\frac{1}{z(z-2)}$ valid for $0 < |z| < 2$ and identify the residue at zero. Finally, they should certify from its series that $e^{1/z}$ has an essential singularity at zero and explain, using the two real-axis behaviors, why no finite principal part can describe it.

## Key ideas
- Power series converge in disks; holomorphic functions equal their Taylor series inside the domain.
- Laurent series on annuli split into principal (negative) and regular parts.
- The principal part classifies singularities: empty removable, finite pole, infinite essential.
- The residue is the $z^{-1}$ coefficient and $2\pi i$ times the contour integral.
- Laurent expansions depend on the annulus; the same function expands differently inside and outside.

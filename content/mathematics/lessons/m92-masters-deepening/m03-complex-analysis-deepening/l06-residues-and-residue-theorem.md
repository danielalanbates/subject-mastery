# Residues and the Residue Theorem

The residue theorem turns contour integration into algebra: the integral of a holomorphic function around a closed contour is $2\pi i$ times the sum of its residues at the enclosed singularities, weighted by winding numbers. With it, integrals that resisted elementary methods — real integrals over the line, Fourier transforms, sums of series — become computations with polynomials and partial fractions.

Formally, if $f$ is holomorphic on and inside a contour $\gamma$ except for finitely many isolated singularities $a_1, \dots, a_n$ inside with winding number one, then

$$\oint_{\gamma} f(z) \, dz = 2\pi i \sum_{k=1}^{n} \operatorname{Res}(f; a_k).$$

The proof deforms $\gamma$ to small circles around each singularity and applies the definition of residue as the coefficient of $(z - a_k)^{-1}$. Computing residues uses three standard tools. At a simple pole, $\operatorname{Res} = \lim_{z \to a} (z - a) f(z)$. For a quotient $f = P/Q$ with $Q$ having a simple zero at $a$, the residue is $P(a)/Q'(a)$, l'Hôpital for quotients. At a pole of order $m$, differentiate $(z-a)^m f(z)$ exactly $m-1$ times and divide by $(m-1)!$. At infinity, the residue there is minus the sum of all finite residues when the function decays sufficiently, a bookkeeping identity that often computes a hard residue as the negative sum of easy ones.

The flagship application evaluates real integrals. For $\int_{-\infty}^{\infty} \frac{dx}{x^2 + 1}$, close the contour with a large semicircle in the upper half-plane. The integrand has poles at $z = \pm i$; only $z = i$ is enclosed. Its residue is $\frac{1}{2i}$, the semicircular arc contributes nothing in the limit because the integrand decays like $1/R^2$ while arc length grows like $R$, and the theorem gives $\int_{-\infty}^{\infty} \frac{dx}{x^2+1} = 2\pi i \cdot \frac{1}{2i} = \pi$. Jordan's lemma extends the arc-vanishing argument to integrands with $e^{iz}$ factors decaying in the upper half-plane, unlocking Fourier-type integrals like $\int_{-\infty}^{\infty} \frac{\sin x}{x} dx = \frac{\pi}{2}$.

Keyhole contours handle integrals with branch points, where $\log z$ or fractional powers appear: wrap the contour around a slit, let the two sides of the slit contribute with different phases, and solve for the real integral algebraically. The computation $\int_0^{\infty} \frac{dx}{1 + x^3} = \frac{2\pi}{3\sqrt{3}}$ is the standard workout. These methods are not party tricks; they are how engineers evaluate transform integrals and how physicists check dispersion relations.

Residues also sum series. Expanding $\frac{\pi}{\sin \pi z}$ at its poles $z = n$ for integers $n$ and comparing with partial fraction behavior yields the partial fraction decomposition of the cotangent, and summing residues at finitely many poles against a decaying majorant gives closed forms like $\sum_{k=1}^{\infty} \frac{1}{k^2} = \frac{\pi^2}{6}$, the Basel sum. The argument needs care with convergence, but the pattern — a meromorphic function whose residues encode a series — recurs throughout analytic number theory.

Students should retain the workflow: identify singularities and orders, compute each residue by the simplest applicable tool, verify the contour hypotheses (decay on closing arcs, no singularities on the contour, branch cuts respected), and only then equate. Most errors are hypothesis errors — a pole on the contour, an arc that does not vanish, a branch crossed without accounting. The algebra after the hypotheses is mechanical.

For practice, students should evaluate $\int_{-\infty}^{\infty} \frac{dx}{(x^2 + 1)^2}$ by residues, finding the double pole at $i$ and differentiating $(z-i)^2 f(z)$ as required; the answer is $\pi/2$. They should compute all residues of $\frac{1}{z^4 + 1}$ using the quotient rule $P(a)/Q'(a)$ and verify they sum to zero. Finally, they should outline the keyhole computation of $\int_0^{\infty} \frac{\ln x}{1 + x^2} dx = 0$ and explain why the answer vanishes by the substitution $x \mapsto 1/x$ symmetry instead.

## Key ideas
- Residue theorem: contour integral equals $2\pi i$ times the sum of enclosed residues.
- Residues: limit at simple poles, $P(a)/Q'(a)$ for quotients, derivatives at higher poles, and the residue at infinity shortcut.
- Closing contours in a half-plane evaluates real integrals; Jordan's lemma kills the arc.
- Keyhole contours handle branch-point integrals via phase differences across the slit.
- Residue bookkeeping also sums infinite series, from Basel to cotangent expansions.

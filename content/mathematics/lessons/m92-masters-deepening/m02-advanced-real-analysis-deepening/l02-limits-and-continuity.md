# Limits and Continuity

Continuity is the central regularity notion of analysis, and its definition is a quantified promise about closeness. A function $f$ defined near a point $a$ is continuous at $a$ when arbitrarily small changes in the input near $a$ produce arbitrarily small changes in the output. In epsilon-delta form: for every $\varepsilon > 0$ there exists $\delta > 0$ such that $|x - a| < \delta$ implies $|f(x) - f(a)| < \varepsilon$, whenever $x$ is in the domain:

$$f \text{ continuous at } a \iff \forall \varepsilon > 0 \ \exists \delta > 0 : \ |x - a| < \delta \Rightarrow |f(x) - f(a)| < \varepsilon.$$

The quantifier order again carries the content: $\varepsilon$ is prescribed first, then $\delta$ may be chosen depending on both $\varepsilon$ and the point $a$. That dependence on $a$ is what makes uniform continuity, the subject of the next lesson, a genuinely stronger notion. A function continuous on a set is continuous at every point of the set, with the obvious one-sided modifications at endpoints.

The sequential characterization is the working tool: $f$ is continuous at $a$ if and only if for every sequence $x_n \to a$ in the domain, $f(x_n) \to f(a)$. This converts epsilon-delta proofs into sequence arguments and back. It also explains why limits computed by substitution work: when $x_n$ approaches $a$ through any sequence whatever, the values $f(x_n)$ must approach the same limit. Discontinuities are classified by how this fails. A removable discontinuity is a point where the limit exists but differs from the function value, or the value is undefined. A jump discontinuity is a point where left and right limits exist but differ. An essential discontinuity, as with $\sin(1/x)$ at zero, is a point where no one-sided limit exists at all.

Closure properties make continuity usable. Sums, products, and quotients with nonzero denominator of continuous functions are continuous. Compositions of continuous functions are continuous: if $f$ is continuous at $a$ and $g$ is continuous at $f(a)$, then $g \circ f$ is continuous at $a$. Polynomials and rational functions are continuous on their domains. Exponential, logarithmic, and trigonometric functions are continuous on their natural domains. Maxima and minima of finitely many continuous functions are continuous, a fact used constantly in optimization.

The extreme value theorem promotes continuity on a compact interval to attainment. If $f$ is continuous on $[a, b]$, then $f$ attains a maximum and a minimum on the interval: there exist points where $f$ equals its supremum and infimum over $[a,b]$. The proof finds a sequence where $f$ approaches the supremum, extracts a convergent subsequence by Bolzano-Weierstrass, and uses sequential continuity at the limit point. The theorem fails without compactness: $f(x) = x$ on $(0,1)$ has supremum $1$ never attained, and $f(x) = 1/x$ on $(0,1]$ is unbounded, so no maximum exists. Boundedness is likewise guaranteed on closed bounded intervals, another corollary with daily applications.

Limits at infinity and infinite limits complete the vocabulary. A limit at infinity describes values for very large inputs settling near a finite value. An infinite limit describes values growing beyond every bound near a finite point. Horizontal asymptotes are limits at infinity. Vertical asymptotes are infinite limits at a finite point.

L'Hôpital's rule computes certain indeterminate limits by differentiating numerator and denominator. If both tend to zero, or both blow up appropriately, and the ratio of the derivatives has a limit, then the original ratio has the same limit. The rule is a theorem about the Cauchy mean value theorem, not a formal trick, and its hypotheses must be checked before every use.

For practice, students should prove that squaring is continuous at an arbitrary point by factoring the difference of two squares and bounding one factor near the point. They should classify the discontinuities of $f(x) = \frac{x^2 - 1}{x - 1}$ at $x = 1$ and of the signum function at zero. Finally, they should apply the extreme value theorem to $f(x) = x^3 - 3x$ on $[-2, 2]$, finding the maximum and minimum values and the points where they occur.

## Key ideas
- Continuity at $a$ is the epsilon-delta promise $|x - a| < \delta \Rightarrow |f(x) - f(a)| < \varepsilon$.
- Sequential continuity: $f$ is continuous at $a$ iff $x_n \to a$ implies $f(x_n) \to f(a)$.
- Discontinuities are removable, jump, or essential according to which one-sided limits exist.
- Continuous functions are closed under arithmetic and composition.
- On $[a,b]$ a continuous function attains max and min; both conclusions fail on open or unbounded domains.

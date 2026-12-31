# Uniform Continuity and Compactness

Continuity lets $\delta$ depend on the point. Uniform continuity forbids that dependence: for every $\varepsilon > 0$ there is a single $\delta > 0$ that works at every point of the set simultaneously. The distinction sounds bureaucratic and is in fact where most of the theory's power hides, because uniform statements compose: uniform limits of uniformly continuous functions are uniformly continuous, and that closure is what lets analysis extend functions from dense subsets.

Formally, $f$ is uniformly continuous on a set $S$ when

$$\forall \varepsilon > 0 \ \exists \delta > 0 \ \forall x, y \in S : \ |x - y| < \delta \Rightarrow |f(x) - f(y)| < \varepsilon.$$

Compare the quantifiers with pointwise continuity: there, $\delta$ is chosen after the point $x$ is fixed; here, one $\delta$ serves all points at once. The function $f(x) = 1/x$ on $(0,1)$ is continuous but not uniformly continuous: near zero, points can be arbitrarily close together while their values differ by more than one. The negation of uniform continuity always has this flavor — a fixed $\varepsilon_0$, and pairs of points arbitrarily close with values at least $\varepsilon_0$ apart.

The Heine-Cantor theorem says continuity on a compact set upgrades to uniform continuity for free. On $[a,b]$, and more generally on any compact set, every continuous function is uniformly continuous. The proof covers the interval with small neighborhoods where the function oscillates by less than $\varepsilon$, extracts a finite subcover by compactness, and takes $\delta$ to be half the smallest Lebesgue number of that cover. Compactness is doing real work: on noncompact sets the upgrade fails, as $1/x$ on $(0,1)$ and $x^2$ on $\mathbb{R}$ both show. The function $x^2$ on the whole line is the standard second example — its slope grows without bound, so no single $\delta$ controls the output change everywhere.

Uniform convergence is the companion notion for sequences of functions. Functions $f_n$ converge uniformly to $f$ on $S$ when the errors $\sup_{x \in S} |f_n(x) - f(x)|$ tend to zero:

$$f_n \to f \text{ uniformly} \iff \forall \varepsilon > 0 \ \exists N \ \forall n \geq N \ \forall x \in S : \ |f_n(x) - f(x)| < \varepsilon.$$

Uniform limits preserve continuity, preserve uniform continuity, and commute with Riemann integration. Pointwise convergence preserves none of these in general: the functions $f_n(x) = x^n$ on $[0,1]$ converge pointwise to a discontinuous limit, one at the single point $x = 1$ and zero elsewhere, and each $f_n$ is continuous. The sup-norm distance between $f_n$ and its limit stays equal to one near $x = 1$, which is exactly the failure of uniformity.

Compactness itself deserves a working definition. In $\mathbb{R}$, a set is compact if and only if it is closed and bounded, the Heine-Borel theorem. Sequential compactness — every sequence in the set has a convergent subsequence with limit in the set — is equivalent in metric spaces and is usually the easiest form to apply. Total boundedness, that the set can be covered by finitely many balls of every radius $\varepsilon > 0$, is the third face. The proof that closed and bounded implies sequentially compact is Bolzano-Weierstrass: bisect, choose the half containing infinitely many terms, repeat, and diagonalize a convergent subsequence out of the nested intervals.

Where does this machinery earn its keep? Extending functions by continuity: a uniformly continuous function on a dense subset of a complete space extends uniquely to a continuous function on the whole space, because Cauchy sequences map to Cauchy sequences. That single theorem justifies defining the exponential function by extending from the rationals, or defining integrals of continuous functions on arbitrary compact sets by uniform approximation. It is also why $L^p$ theory works with Cauchy sequences of simple functions.

For practice, students should prove $f(x) = x^2$ is uniformly continuous on $[0,1]$ by bounding $|x^2 - y^2| = |x - y|\,|x + y| \leq 2|x - y|$ there, and show the same estimate fails on $\mathbb{R}$. They should prove $1/x$ is not uniformly continuous on $(0,1)$ using the pairs $x = 1/n$ and $y = 1/(n + 1/n)$ scaled appropriately, or any explicit sequence of close pairs with distant values. Finally, they should show $f_n(x) = x^n$ does not converge uniformly on $[0,1]$ by evaluating the supremum error at $x = 2^{-1/n}$-type points, and contrast with uniform convergence on $[0, a]$ for $a < 1$.

## Key ideas
- Uniform continuity demands one $\delta$ for all points at once; the quantifier order is the definition.
- Heine-Cantor: continuous on a compact set implies uniformly continuous.
- Uniform convergence preserves continuity and integrability; pointwise convergence need not.
- In $\mathbb{R}$, compact means closed and bounded (Heine-Borel), equivalently sequentially compact.
- Uniformly continuous functions on dense sets extend uniquely to continuous functions on the closure.

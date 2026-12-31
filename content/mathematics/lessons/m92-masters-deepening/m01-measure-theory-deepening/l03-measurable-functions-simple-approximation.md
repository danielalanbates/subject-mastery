# Measurable Functions and Simple Approximation

A measurable function is one that respects the sigma-algebras on its domain and codomain. For functions $f : X \to \mathbb{R}$ on a measurable space, we use the Borel sigma-algebra on the codomain, and $f$ is measurable when the preimage of every Borel set is a measurable set in $X$. Equivalent tests are easier to use in practice: it suffices to check preimages of open half-lines $(a, \infty)$, since those generate the Borel sigma-algebra. Continuity implies measurability for Borel sigma-algebras, because continuous preimages of open sets are open, but measurability is far weaker than continuity, and that weakness is the point.

The class of measurable functions is closed under everything analysis does to functions. Sums, products, and quotients of measurable real functions are measurable, wherever the operations are defined. Pointwise limits of measurable functions are measurable, which is the decisive property: limits of continuous functions need not be continuous, but limits of measurable functions stay measurable. More generally, if $f_n$ are measurable and converge pointwise to $f$, then $f$ is measurable; the proof writes $\{f > a\}$ as a countable union of sets built from $\{f_n > a + 1/k\}$, and the sigma-algebra axioms finish the job. Suprema and infima of countable families are measurable for the same reason.

Simple functions are the finite building blocks. A simple function is a measurable function taking only finitely many values. It can be written as a finite sum over its level sets:

$$\varphi = \sum_{k=1}^{m} a_k \mathbf{1}_{A_k},$$

where the $A_k$ are measurable sets partitioning the space and $\mathbf{1}_{A_k}$ is the indicator function of $A_k$, equal to one on $A_k$ and zero off it. Indicators are the atoms: an indicator is measurable exactly when its set is measurable, and every simple function is a linear combination of indicators of measurable sets.

The approximation theorem says every nonnegative measurable function is a pointwise increasing limit of simple functions. The standard approximating sequence is built dyadically. For $f \geq 0$, define $\varphi_n$ to equal $k/2^n$ on the set where $k/2^n \leq f < (k+1)/2^n$ for $k = 0, 1, \dots, n2^n - 1$, and to equal $n$ where $f \geq n$. Each $\varphi_n$ is simple, the sequence increases, and it converges pointwise to $f$. Signed measurable functions are differences of their positive and negative parts, $f = f^+ - f^-$, where $f^+ = \max(f, 0)$ and $f^- = \max(-f, 0)$, so the same approximation applies to each part.

This approximation is not a technical garnish; it is the definition strategy for the integral. If we can integrate simple functions by a finite formula, and if the integral respects increasing limits, then the integral of any nonnegative measurable function is defined by approximation. Everything in the next lesson rests on the theorem proved here.

There is a useful measurability criterion for extended limits. If $f$ is measurable and $f_n$ increases to $f$, monotone convergence for integrals will apply; but even before integrals, students should note the set identity

$$\{ \sup_n f_n > a \} = \bigcup_n \{ f_n > a \},$$

which shows at once why suprema of measurable functions are measurable. Complements give infima. These two identities, plus closure under complements and countable unions, are the entire engine.

For practice, students should prove that the indicator of a set $E$ is measurable if and only if $E$ is measurable, by computing preimages of open half-lines directly. They should also show that if $f$ is measurable and $g$ is continuous, then $g \circ f$ is measurable, and find the error in the claim that the composition of two measurable functions is always measurable. Finally, they should construct the dyadic simple functions for the specific function $f(x) = x$ on $[0,1]$ and verify pointwise convergence by hand.

## Key ideas
- $f$ is measurable when preimages of Borel sets are measurable; checking half-lines $(a, \infty)$ suffices.
- Measurable functions are closed under arithmetic, countable suprema and infima, and pointwise limits.
- A simple function is a finite combination of indicators of measurable sets.
- Every nonnegative measurable function is an increasing limit of simple functions, built dyadically.
- Approximation by simple functions is what makes the Lebesgue integral definable.

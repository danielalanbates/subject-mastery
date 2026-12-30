# Completeness, Suprema, and Cauchy Sequences

Real analysis rests on one property that separates the real numbers from the rationals: completeness. Every nonempty set of real numbers that is bounded above has a least upper bound, called its supremum. The rationals fail this property — the set of rationals whose square is less than two is bounded above but has no least upper bound in the rationals, because its would-be supremum is the irrational square root of two. Everything in this module is downstream of that single axiom.

Formally, let $S$ be a nonempty set of real numbers bounded above. A supremum of $S$ is a real number $s = \sup S$ such that every element of $S$ is at most $s$, and no smaller real number has that property. Equivalently, $s$ is an upper bound and for every $\varepsilon > 0$ there is an element of $S$ greater than $s - \varepsilon$. The infimum is the mirror notion for lower bounds. Two warning examples fix the definitions. The set $\{1 - 1/n : n = 1, 2, \dots\}$ has supremum $1$, which is not a member of the set. The open interval $(0, 1)$ has supremum $1$ and infimum $0$, neither attained. Suprema need not belong to the set, and students should stop expecting them to.

Completeness wears several equivalent faces, and proving the equivalences is the rite of passage of this module. The monotone convergence theorem says every increasing sequence bounded above converges to its supremum. The nested interval property says a decreasing sequence of closed bounded intervals with lengths tending to zero has exactly one common point. The Bolzano-Weierstrass theorem says every bounded sequence has a convergent subsequence. The Cauchy criterion says a sequence is convergent if and only if its terms eventually bunch arbitrarily close together:

$$\forall \varepsilon > 0 \ \exists N \ \forall m, n \geq N : \ |a_m - a_n| < \varepsilon.$$

A sequence satisfying this condition is called a Cauchy sequence. In the real numbers every Cauchy sequence converges; over the rationals this fails, as the decimal approximations to the square root of two show. The completeness axiom implies each of these properties, and each implies the others, which is why textbooks treat them as interchangeable characterizations of $\mathbb{R}$.

Convergence itself gets the epsilon treatment. A sequence $a_n$ converges to a limit $L$ when for every $\varepsilon > 0$ there exists $N$ such that $|a_n - L| < \varepsilon$ for all $n \geq N$:

$$\lim_{n \to \infty} a_n = L \iff \forall \varepsilon > 0 \ \exists N \ \forall n \geq N : \ |a_n - L| < \varepsilon.$$

The quantifier order is the whole content: epsilon is given first, adversarially, and the threshold may depend on it.

Useful algebra of limits follows from these definitions. Sums of convergent sequences converge to the sum of the limits. Products converge to the product of the limits. Quotients converge too, provided the denominator limit is nonzero. Inequalities pass to limits non-strictly: if one sequence is always at most another and both converge, the first limit is at most the second. The squeeze theorem is the practical corollary used most often.

Series enter through partial sums. A series converges exactly when its partial sums form a Cauchy sequence. The canonical tests compare against two benchmarks. The geometric series with ratio $r$ converges for $|r| < 1$, with sum one over one minus $r$. The harmonic series, with terms one over $k$, diverges: grouping its terms in blocks of doubling length shows the partial sums grow without bound. Absolute convergence, meaning convergence after taking absolute values, implies convergence, and for real series it also licenses rearrangement, a privilege conditional convergence does not enjoy.

For practice, students should prove from the supremum axiom that $\sup\{1 - 1/n\} = 1$ by verifying the epsilon characterization directly. They should show that a Cauchy sequence is bounded, and that a convergent sequence is Cauchy, by applying the triangle inequality. Finally, they should use nested intervals to prove that the equation $x^2 = 2$ has a real solution, by bisecting $[1,2]$ twenty times on paper and watching the intervals shrink around the root.

## Key ideas
- Completeness: every nonempty bounded-above set of reals has a least upper bound.
- Monotone convergence, nested intervals, Bolzano-Weierstrass, and the Cauchy criterion are equivalent faces of completeness.
- Convergence is the epsilon guarantee $|a_n - L| < \varepsilon$ eventually, for every $\varepsilon > 0$.
- Limits preserve algebra and non-strict inequalities; the squeeze theorem follows.
- Absolute convergence implies convergence; geometric converges for $|r| < 1$ while harmonic diverges.

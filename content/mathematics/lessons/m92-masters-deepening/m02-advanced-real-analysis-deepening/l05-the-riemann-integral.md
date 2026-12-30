# The Riemann Integral

Before Lebesgue integration rebuilt the integral from simple functions, Riemann built it from partitions. The construction is worth doing carefully once, both because it is still the intuition behind area and because its limitations explain why the Lebesgue theory was needed. This lesson constructs the Riemann integral, proves its basic properties, and states the Lebesgue criterion that characterizes exactly which bounded functions it can integrate.

Fix a bounded function $f$ on $[a, b]$ and a partition $P = \{x_0, x_1, \dots, x_n\}$ of the interval. On each subinterval $[x_{i-1}, x_i]$, let $M_i$ be the supremum of $f$ and $m_i$ the infimum. The upper and lower sums are

$$U(f, P) = \sum_{i=1}^{n} M_i (x_i - x_{i-1}), \qquad L(f, P) = \sum_{i=1}^{n} m_i (x_i - x_{i-1}).$$

Refining a partition can only decrease upper sums and increase lower sums. The function $f$ is Riemann integrable when the infimum of all upper sums equals the supremum of all lower sums; that common value is $\int_a^b f(x) \, dx$. Equivalently, for every $\varepsilon > 0$ there is a partition with $U(f, P) - L(f, P) < \varepsilon$. The intuitive content: the area under the graph can be trapped between staircases from above and below whose gap is arbitrarily small.

Basic properties follow from the sums. Constants integrate to the constant times the length. Linearity holds: sums and constant multiples of integrable functions are integrable, with the expected integral formulas. Monotonicity holds: if $f \leq g$ on $[a,b]$ then $\int f \leq \int g$. Additivity over intervals holds: the integral over $[a,b]$ plus the integral over $[b,c]$ equals the integral over $[a,c]$. A bounded function with only finitely many discontinuities is integrable, because the bad subintervals can be made to contribute arbitrarily little by shrinking them, while away from discontinuities uniform continuity on compact subintervals controls the oscillation.

The characterization is the Lebesgue criterion proved in the measure theory module: a bounded function on $[a,b]$ is Riemann integrable if and only if its set of discontinuities has Lebesgue measure zero. Students should see both directions at least sketched. If discontinuities have measure zero, cover them by open intervals of small total length; outside those intervals, uniform continuity makes oscillation small, and a fine partition away from the bad intervals gives small $U - L$. Conversely, if the discontinuity set has positive measure, every partition has a subinterval where oscillation stays large on a set forcing $U - L$ bounded below. The criterion converts a question about partitions into a question about measure, which is why Riemann theory is best understood after Lebesgue theory.

The comparison sharpens the earlier lesson. The Dirichlet function, one on rationals and zero on irrationals, has $U(f,P) = 1$ and $L(f,P) = 0$ for every partition of $[0,1]$, so it is not Riemann integrable; Lebesgue integrates it to zero. Thomae's function, equal to $1/q$ at a rational $p/q$ in lowest terms and zero at irrationals, is continuous at every irrational, so the criterion gives Riemann integrability, and both theories assign it integral zero. Continuous functions on compact intervals are Riemann integrable by uniform continuity — Heine-Cantor doing quiet work — and monotone functions are integrable because their discontinuities are countable.

Limitations motivate the whole Lebesgue edifice. Riemann integration on $[a,b]$ handles only bounded functions; unbounded integrands like $1/x$ on $(0,1]$ need improper integrals defined as limits, and interchange of limit and integral has no general theorem. Convergence theorems fail: pointwise limits of Riemann integrable functions need not be Riemann integrable, since the limit can be discontinuous on a positive-measure set. Completeness fails: Riemann integrable functions under the sup norm are not complete, there being Cauchy sequences with no integrable limit. Each failure is repaired by the Lebesgue construction.

For practice, students should compute upper and lower sums for $f(x) = x$ on $[0,1]$ with the uniform partition into $n$ parts, obtaining $U = (n+1)/(2n)$ and $L = (n-1)/(2n)$, and conclude integrability with integral one half. They should prove additivity over intervals from the partition definition. Finally, they should apply the Lebesgue criterion to the indicator function of the Cantor set on $[0,1]$: it is discontinuous exactly on the Cantor set, a null set, so it is Riemann integrable with integral zero.

## Key ideas
- Upper and lower sums over partitions trap the area; integrability means their gap can be made arbitrarily small.
- Integrable functions form a vector space closed under the usual inequalities, with additivity over intervals.
- Lebesgue criterion: Riemann integrable iff discontinuities form a null set.
- The Dirichlet function defeats Riemann sums on every partition but integrates to zero in Lebesgue's sense.
- Riemann theory lacks general limit theorems and completeness; Lebesgue theory supplies both.

# Lp Spaces, Hölder, and Minkowski

Integrable functions form a vector space, but analysis needs a scale of spaces, one for each exponent $p$, measuring growth in a correspondingly strict way. The $L^p$ spaces are the central objects of modern analysis: Fourier series live in $L^2$, Sobolev embedding theory climbs between $L^p$ spaces, and probability speaks of $L^p$ norms of random variables. This lesson builds $L^p$ from the integral and proves the two inequalities that make it work.

For $1 \leq p < \infty$, the $L^p$ norm of a measurable function $f$ is

$$\| f \|_p = \left( \int_X |f|^p \, d\mu \right)^{1/p},$$

and $L^p(X, \mu)$ is the space of measurable functions with finite $L^p$ norm, with functions identified when they agree almost everywhere. For $p = \infty$, the essential supremum $\|f\|_\infty$ is the smallest number $M$ such that $|f| \leq M$ almost everywhere. Essential refers to ignoring null sets: changing $f$ on a null set never changes any $L^p$ quantity, so the identification of almost-everywhere-equal functions is forced, not decorative.

Hölder's inequality is the duality engine. For conjugate exponents $p, q$ with $\frac{1}{p} + \frac{1}{q} = 1$, and measurable $f, g$,

$$\int_X |f g| \, d\mu \leq \| f \|_p \, \| g \|_q.$$

The proof reduces by homogeneity to normalized functions with norms one, applies Young's inequality $ab \leq \frac{a^p}{p} + \frac{b^q}{q}$ pointwise to $|f|$ and $|g|$, and integrates. Young's inequality itself is convexity of the exponential function in disguise. The case $p = q = 2$ is Cauchy-Schwarz, and Hölder explains why $L^p$ and $L^q$ pair perfectly: products of an $L^p$ function and an $L^q$ function are always integrable, so each space is the natural dual of the other in the sense of integration pairings.

Minkowski's inequality asserts that $\|\cdot\|_p$ is a genuine norm, in particular satisfying the triangle inequality $\|f + g\|_p \leq \|f\|_p + \|g\|_p$. For $p = 1$ it is the integral triangle inequality. For $1 < p < \infty$ the proof applies Hölder to $|f + g|^p = |f + g| \cdot |f + g|^{p-1}$, treating one factor in $L^p$ and the other in $L^q$, and simplifies. Minkowski is what licenses calling these spaces normed spaces, and hence what lets functional analysis treat them as geometric objects with balls, closeness, and completeness.

Completeness is the Riesz-Fischer theorem: every $L^p$ space, for $1 \leq p \leq \infty$, is complete. A Cauchy sequence in $L^p$ has a subsequence converging almost everywhere to a measurable limit in $L^p$, and the whole sequence then converges to that limit in norm. Completeness is proved by extracting a fast subsequence with summable norms, dominating the tail with a fixed $L^p$ function via monotone convergence, and closing the argument with Fatou. The payoff is that $L^p$ spaces are Banach spaces, the setting in which limit arguments, projections, and spectral theory operate.

On finite measure spaces the scale has a direction: if $\mu(X) < \infty$ and $p \leq q$, then $L^q \subseteq L^p$, with $\|f\|_p \leq \mu(X)^{1/p - 1/q} \|f\|_q$. Higher integrability is stronger when the total mass is finite, because $|f| \leq 1$ is automatically harmless and large values are controlled by the stronger norm. On infinite measure spaces neither inclusion holds: the constant function one is in no $L^p$ over the line, while functions with tall narrow spikes and long low tails show both failures. Students should internalize the finite-measure inclusion, since probability spaces have mass one.

For practice, students should prove Cauchy-Schwarz directly from Hölder with $p = q = 2$ and identify the equality case as proportional functions. They should compute the $\| \cdot \|_p$ norm of $f(x) = x^{-1/2}$ on $(0,1)$ for $p = 1$ and watch it diverge for $p \geq 2$. Finally, they should show that on a probability space, $\|f\|_1 \leq \|f\|_2$, and explain in one sentence why random variables with finite variance have finite mean.

## Key ideas
- $\|f\|_p = \left( \int |f|^p \right)^{1/p}$ for $p < \infty$, and the essential supremum for $p = \infty$.
- Hölder: $\int |fg| \leq \|f\|_p \|g\|_q$ for conjugate exponents; $p = q = 2$ is Cauchy-Schwarz.
- Minkowski gives the triangle inequality, making $L^p$ a normed space.
- Riesz-Fischer: every $L^p$ space is complete.
- On finite measure spaces, $L^q \subseteq L^p$ for $p \leq q$.

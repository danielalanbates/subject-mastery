# Riemann-Stieltjes Integration

Riemann-Stieltjes integration integrates $f$ against a monotone integrator $\alpha$: $\int_a^b f \, d\alpha$ generalizes $\int f \, dx$ (the case $\alpha(x) = x$) and $\int f \, dF$ for distribution functions. This lesson develops the Stieltjes sums, integration by parts, change of variables, and the Lebesgue-Stieltjes measure connection.

For a partition $P$ and points $\xi_i$, Stieltjes sums are $\sum_i f(\xi_i) [\alpha(x_i) - \alpha(x_{i-1})]$. Upper and lower sums for nonnegative $f$ use suprema and infima on subintervals weighted by $\alpha$-increments. $f$ is Stieltjes integrable when upper and lower integrals agree. Continuous $f$ is integrable against any increasing $\alpha$; bounded $f$ is integrable when discontinuities align suitably with $\alpha$'s continuity points. Integration by parts: $\int_a^b f \, d\alpha = f(b) \alpha(b) - f(a) \alpha(a) - \int_a^b \alpha \, df$ when both exist. Change of variables: if $\beta = \alpha \circ \phi$ with $\phi$ increasing, $\int f \, d\beta = \int (f \circ \phi) \, d\alpha$.

The measure $\mu_\alpha([a, b]) = \alpha(b) - \alpha(a)$ for increasing $\alpha$ is the Lebesgue-Stieltjes measure; $\int f \, d\alpha$ is Lebesgue integration against $\mu_\alpha$ when $f$ is measurable — the two theories coincide for measurable integrands, Stieltjes sums handling Riemann-integrable cases elementary. Jumps of $\alpha$ at $c$ contribute atoms: $\mu_\alpha(\{c\}) = \alpha(c) - \alpha(c-)$, discrete mass terms in sums. Probability distribution functions are exactly such integrators with total mass one; expected values are Stieltjes integrals.

Helly selection and weak convergence of measures live here: integrators converging pointwise to $\alpha$ with uniformly bounded total variation pass integrals $\int f \, d\alpha_n \to \int f \, d\alpha$ for continuous $f$ — empirical distributions converging to laws, Lévy's continuity theorem's integration form. Riemann-Stieltjes integrals against $BV$ integrators extend by decomposition $\alpha = \alpha^+ - \alpha^-$ Jordan parts from signed measures.

Mean value theorems for Stieltjes integrals bound integrals by endpoint values times integrator increments when the integrand is monotone or continuous with sign conditions: Bonnet's second mean value theorem factors integrals into endpoint terms times partial integrator ranges, the tool behind Dirichlet test estimates for improper integrals and Fourier coefficient decay. Abel summation by parts is the discrete twin, ubiquitous in analytic number theory estimates for character sums.

Weak convergence of measures cashes out here directly: probability measures with distribution functions converging at continuity points integrate continuous bounded functions convergently — Portmanteau formulations in probability theory are Helly selection plus Stieltjes approximation. Empirical distribution functions $\hat{F}_n$ are Stieltjes integrators of step form; Glivenko-Cantelli uniform convergence plus Helly's theorem yields weak convergence of empirical measures, the foundation of bootstrap consistency.

Lebesgue-Stieltjes theory also grounds probability on the line: distribution functions, quantile transforms, and Stieltjes-Lebesgue integration against laws unify Riemann-sum intuition with measure rigor. Moment problems ask when measures with given Stieltjes moments exist, Hausdorff's totally monotone sequences characterizing moments on $[0,1]$ — determinacy questions passing to Hamburger and Stieltjes moment problems on the line and half-line.  Moment determinacy is the deep form of these questions, deciding when integrals against all polynomials determine the underlying law.  Reading integrator increments as masses makes every formula in this lesson a weighted average with weights that students can interpret physically.

For practice, students should compute $\int_0^1 x \, d\alpha$ for $\alpha(x) = x^2$ by sums, obtaining $1/3$, and verify by parts. They should compute $\int_{[0,1]} f \, d\alpha$ for $\alpha$ with a jump of size $2$ at $1/2$ and $f$ continuous, exhibiting the atom term $2 f(1/2)$ plus the continuous part. Finally, they should prove continuous $f$ is Stieltjes integrable against increasing $\alpha$ using uniform continuity.

## Key ideas
- Stieltjes sums weight $f$-values by integrator increments; upper/lower integrals define integrability.
- Integration by parts and change of variables mirror Riemann theory with $d\alpha$ weights.
- Increasing integrators induce Lebesgue-Stieltjes measures; atoms are jumps.
- Distribution functions are probability integrators; expectations are Stieltjes integrals.
- Helly selection passes integrals to limits under pointwise integrator convergence.

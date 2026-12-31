# Signed Measures, Hahn Decomposition, and Variation

Signed measures take negative values while keeping countable additivity. Hahn decomposition splits space into positive and negative sets; Jordan decomposition writes the measure as difference of mutually singular positive measures; total variation measures size. This lesson develops signed measure theory and its $L^1$ duality consequences.

A signed measure $\nu$ assigns extended reals with countable additivity over disjoint unions and takes at most one of $+\infty$, $-\infty$. Hahn decomposition: there is a partition $X = P \cup N$, $P \cap N = \varnothing$, with $\nu$ nonnegative on subsets of $P$ and nonpositive on subsets of $N$. Proof technique: supremum of $\nu$ over measurable sets is attained... by exhaustion removing positive-mass pieces approaching the supremum, $\sigma$-finiteness circumvented by working where $|\nu|$ finite. Negative set is complement. Uniqueness holds up to null sets of $|\nu|$.

Jordan decomposition: $\nu = \nu^+ - \nu^-$ with $\nu^+(A) = \nu(A \cap P)$, $\nu^-(A) = -\nu(A \cap N)$, mutually singular positive measures. Total variation $|\nu| = \nu^+ + \nu^-$ is a finite positive measure dominating $\nu$: $|\nu(A)| \leq |\nu|(A)$. Complex measures decompose into real and imaginary signed parts, polar decomposition $\nu = h |\nu|$ with $|h| = 1$ Radon-Nikodym density of modulus one: phase functions.

$L^1$ duality: $(L^1)^*$ is $L^\infty$ for $\sigma$-finite spaces — every continuous linear functional on $L^1$ is integration against a bounded measurable $g$, unique almost everywhere. Proof: functional restricts to measures $\nu_g(E) = \varphi(\mathbf{1}_E)$ with $|\nu_g| \leq \| \varphi \| \mu$, density bounded by norm. Signed measures absolutely continuous with bounded densities are exactly dual elements. Riesz representation for $C_c$ gives Radon measures as duals — positive functionals on $C_c(X)$ are regular Borel measures, the distributional completion.

Variation functions: bounded variation $BV$ functions on intervals have derivative measures $Df$ signed with total variation the variation; absolutely continuous iff $Df \ll dx$ with density $f'$; Cantor part singular. Measures of functions bridge back to differentiation lesson.

Signed measure duality extends to $C_0$ and $C(K)$ duals: regular Borel signed measures are exactly dual functionals on $C_0$, complex measures with polar densities — Riesz representation in full. Uniqueness and Jordan decomposition make total variation a norm: signed/complex measures form a Banach space under variation norm, complete by $L^1$-density dominated convergence. Weak convergence of measures — vague, weak, narrow topologies distinguished by test function classes — organizes limit theorems: empirical measures converging weakly is the Donsker theorem's setting, Sanov's large deviations rates are relative entropies $D(\nu \| \mu) = \int \log \frac{d\nu}{d\mu} d\nu$ over measure space.

Variation of functions returns: $|\nu|$ for $Df$ when $f \in BV$; Cantor functions show singular continuous parts with total variation split among absolutely continuous, jump, and Cantor components — Lebesgue decomposition for functions. Helly selection extracts convergent subsequences from bounded variation sequences, compactness for variational problems in $BV$.

Helly's selection theorem merits emphasis: bounded-variation functions on an interval have pointwise convergent subsequences, compactness in $BV$ under weak-star convergence of derivative measures — the extraction engine behind existence proofs for variational problems with $BV$ minimizers, total variation image denoising and edge-preserving regularization included as deployed instances.  Students should practice splitting concrete signed measures by hand until positive and negative supports are read at sight.

For practice, students should compute Hahn and Jordan decompositions of $\nu = \int \sin x \, dx$... precisely, density $\sin x$ against Lebesgue measure on $[0, 2\pi]$, identifying positive and negative intervals. They should prove $|\nu|$ is a measure by realizing variation setwise as supremum over partitions. Finally, they should derive an $L^\infty$ density for the functional $\varphi(f) = \int f(x) x \, dx$ on $L^1([0, 1])$ and compute its norm.

## Key ideas
- Signed measures are countably additive with one-sided finiteness; Hahn splits positive/negative supports.
- Jordan decomposition $\nu = \nu^+ - \nu^-$ with mutually singular parts; total variation dominates.
- Polar decomposition gives modulus-one densities for complex measures.
- $(L^1)^* = L^\infty$ via Radon-Nikodym on indicator-imposed measures.
- $BV$ derivative measures decompose functions into absolutely continuous, singular, and jump parts.

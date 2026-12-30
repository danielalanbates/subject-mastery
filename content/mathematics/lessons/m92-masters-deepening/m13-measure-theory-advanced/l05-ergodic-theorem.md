# The Ergodic Theorem

A measure-preserving transformation $T$ on a probability space generates dynamics; time averages of observables converge to space averages when the system is ergodic. Birkhoff's pointwise ergodic theorem and von Neumann's mean ergodic theorem are the two forms. This lesson states and proves the mean version, outlines the pointwise maximal argument, and develops ergodicity.

$T : X \to X$ preserves $\mu$ when $\mu(T^{-1} A) = \mu(A)$; invertible ones are automorphisms; measure-preserving flows iterate $\mathbb{Z}$ or $\mathbb{R}$ actions. Birkhoff: for $f \in L^1$, time averages $\frac{1}{n} \sum_{k=0}^{n-1} f(T^k x)$ converge almost everywhere and in $L^1$ to an invariant limit $\bar{f}$ with $\mathbb{E} \bar{f} = \mathbb{E} f$. The limit is the conditional expectation onto the invariant $\sigma$-algebra. $T$ is ergodic when invariant sets are trivial — measure zero or one — equivalently invariant functions are constant almost everywhere; then $\bar{f} = \mathbb{E} f$ and time average equals space average for almost every orbit.

Von Neumann's mean ergodic theorem in $L^2$: averages converge in norm to the projection onto $T$-invariant functions, proved by decomposing $L^2$ into invariant functions plus coboundaries $g - g \circ T$ plus orthogonal complement of both... the Hilbert space geometry: averages are projections' shadows converging by mean ergodic orthogonal decomposition. The pointwise theorem needs the maximal inequality: $\mu\{ \sup_n \frac{1}{n} \sum_{k<n} f \circ T^k > \lambda \} \leq \| f \|_1 / \lambda$ for $f \geq 0$, proved by a covering argument on orbits (Hopf's maximal lemma), then approximation by nice functions.

Examples calibrate: irrational rotation on the circle is ergodic (unique ergodicity) with uniform convergence for continuous observables; the shift on sequence space with product measure is ergodic, Bernoulli shifts are the models; toral automorphisms like Arnold's cat map are ergodic and even mixing: correlations decay, $\int f \circ T^n \cdot g \to \int f \int g$. Mixing implies ergodicity implies... the hierarchy mixing, weak mixing, ergodicity parallels statistical mechanics' approach to equilibrium.

Applications run from statistical mechanics justification — time averages equal ensemble averages, Boltzmann's hypothesis formalized — to ergodic optimization, combinatorial number theory (Szemerédi via Furstenberg correspondence), and data science: Markov chain ergodic theorems are the finite-state shadows from the probability module, Monte Carlo convergence its computational face.

Multiple recurrence deepens Birkhoff: Furstenberg-Katznelson multiple ergodic theorems control averages along polynomial orbits $T^{n^2} x$ and multidimensional progressions, the analytic engine behind Szemerédi's theorem that sets of positive density contain arbitrarily long arithmetic progressions. Host-Kra theory structures these averages through nilsystems — rotations on nilmanifolds capturing higher-order correlations. Ergodic Ramsey theory is this lesson's arithmetic payoff direction.

Entropy quantifies disorder production: Kolmogorov-Sinai entropy supremum over partitions of information growth rates, Bernoulli shifts maximizing entropy at $\log$ of alphabet size, Pinsker's formula decomposing systems into Bernoulli and zero-entropy parts. Ornstein's isomorphism theorem says Bernoulli shifts with equal entropy are isomorphic — classification by a single number. Mixing rates, decay of correlations, and central limit theorems for dynamical systems extend the probability module's limit theory to deterministic chaos with statistical stability.

Unique ergodicity strengthens the conclusion: uniform convergence of time averages for all continuous observables, rotations and adding machines being the models. Equicontinuous systems are exactly the Kronecker factors cut out by eigenfunctions, spectral theory of unitary operators on $L^2$ classifying them completely.

For practice, students should prove von Neumann's theorem for invertible $T$ on $L^2$ by the orthogonal decomposition into invariants and coboundaries. They should verify irrational rotation is ergodic by Fourier coefficients: invariant functions have vanishing nonzero coefficients by invariance under rotation. Finally, they should apply Birkhoff to deduce the strong law of large numbers for stationary sequences from the shift map on sequence space.

## Key ideas
- Measure-preserving dynamics: Birkhoff averages converge almost everywhere to invariant limits.
- Ergodicity trivializes invariants: time averages equal space averages almost everywhere.
- Von Neumann's $L^2$ version is Hilbert projection; Hopf maximal lemma drives pointwise.
- Irrational rotations and Bernoulli shifts are the model ergodic systems; mixing refines ergodicity.
- Statistical mechanics, number theory, and MCMC rest on these theorems.

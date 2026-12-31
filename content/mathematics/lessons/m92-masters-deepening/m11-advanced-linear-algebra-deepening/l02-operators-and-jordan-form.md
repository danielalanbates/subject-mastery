# Linear Operators and Jordan Canonical Form

A linear operator $T : V \to V$ on a finite-dimensional space is determined, up to basis change, by its rational or Jordan canonical form. Eigenvalues, eigenspaces, generalized eigenspaces, and minimal polynomials classify the dynamics $T^k$ and $e^{tT}$. This lesson develops the spectral decomposition of operators.

Eigenvalues $\lambda$ satisfy $\det(T - \lambda I) = 0$, the characteristic polynomial; geometric multiplicity is $\dim \ker(T - \lambda I)$, algebraic multiplicity its root multiplicity in the characteristic polynomial. Generalized eigenspaces $V_\lambda = \ker(T - \lambda I)^m$ for large $m$ decompose $V$ as a direct sum over distinct eigenvalues, by the primary decomposition theorem: kernels of coprime polynomial factors in $T$ are independent and sum to $V$. Cayley-Hamilton — $T$ annihilates its own characteristic polynomial — bounds each exponent by the multiplicity.

Jordan form refines: $T$ is similar over $\mathbb{C}$ to a block diagonal of Jordan blocks $J = \lambda I + N$ with $N$ nilpotent ones on the superdiagonal. Block sizes encode the Jordan chain structure: heights of generalized eigenvectors. Diagonalizable means all blocks size one, exactly when minimal polynomial has distinct roots. Over $\mathbb{R}$, complex conjugate pairs make $2 \times 2$ rotation-scaling blocks; real Jordan form follows.

Minimal polynomial $m_T$ is the monic generator of the annihilating ideal; $T$ diagonalizable iff $m_T$ splits with distinct linear factors. Cyclic vectors, companion matrices, and Krylov subspaces $\operatorname{span}\{v, Tv, T^2 v, \dots\}$ connect to rational canonical form next modules: cyclic operators have companion matrix forms governed by invariant factors. Polynomial calculus $p(T)$ and functional calculus $f(T)$ via Jordan blocks give $e^{T}$, $\log T$, square roots where defined — the matrix functions the numerical module computes.

Invariant subspaces are the reducibility question: $W$ invariant when $T(W) \subseteq W$; irreducibility, Schur triangularization over $\mathbb{C}$ (every operator has an eigenflag), and invariant subspace problem in infinite dimensions — von Neumann's problem, resolved negatively in general Hilbert space in 2016 — mark the frontier. Finite-dimensionally everything is tame: flags, triangular forms, and decompositions compute.

Jordan chains organize nilpotent structure beyond blocks: Weyr characteristics count blocks of size at least $k$, dual to Jordan block sizes, and Segre characteristics list block sizes directly. The distinction matters computationally — Weyr form triangularizes $T - \lambda I$ kernels iteratively, the Bartels-Stewart and Hessenberg traditions in numerical linear algebra being its applied forms. Generalized eigenspace filtrations $\ker(T - \lambda)^k$ increasing to $V_\lambda$ carry the dimensions in their jumps: Weyr numbers are successive differences, Jordan numbers second differences. Reading block structure off kernel dimensions is the practical inversion students need for hand computation.

Similarity invariants multiply in applications. Controllability and observability matrices in control theory are Krylov matrices; PBH tests check eigenvector criteria; companion linearization converts polynomial eigenvalue problems $P(\lambda) x = 0$ into generalized linear pencils — quadratic eigenvalue problems from damped vibration triple the dimension. Jordan form's numerical instability — eigenvalues of defective matrices split like $\varepsilon^{1/m}$ under perturbation — is why production software computes Schur forms instead, Jordan structure recovered only symbolically. The theory classifies; the numerics approximate; knowing which question each answers is professional competence.

Cyclic decomposition says an operator is a direct sum of companion blocks, and cyclicity — one block — is generic: a random matrix has distinct eigenvalues and a cyclic vector with probability one.

For practice, students should prove Cayley-Hamilton for $2 \times 2$ matrices by direct expansion and state the general proof via density of diagonalizable matrices or triangularization. They should compute Jordan form of the shift operator on $\mathbb{R}^3$ and of a rotation matrix over $\mathbb{C}$. Finally, they should find the minimal polynomial of the companion matrix of $x^3 - 2x + 1$ and verify it equals the characteristic polynomial because the matrix is cyclic.

## Key ideas
- Characteristic and minimal polynomials govern operators; Cayley-Hamilton bounds generalized eigenspaces.
- Primary decomposition splits $V$ by coprime factors; Jordan blocks refine within eigenspaces.
- Diagonalizable iff minimal polynomial has distinct linear factors.
- Functional calculus $p(T)$, $e^T$ computed blockwise through Jordan form.
- Schur triangularization gives eigenflags; invariant subspaces are the reducibility language.

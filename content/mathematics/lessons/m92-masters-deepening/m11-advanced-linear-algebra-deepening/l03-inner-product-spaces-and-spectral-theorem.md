# Inner Product Spaces and the Spectral Theorem

Inner products bring orthogonality to finite-dimensional algebra. Gram-Schmidt produces orthonormal bases; orthogonal projections decompose spaces; self-adjoint operators diagonalize in orthonormal bases with real eigenvalues — the spectral theorem. This lesson proves the finite-dimensional theory that functional analysis extends.

An inner product on $V$ over $\mathbb{R}$ or $\mathbb{C}$ is linear in the first argument, conjugate symmetric, positive definite. Norm from $\sqrt{\langle x, x \rangle}$, Cauchy-Schwarz with equality exactly for dependent vectors, angles via cosine. Orthogonal complements $W^\perp$ satisfy $\dim W + \dim W^\perp = \dim V$ and $V = W \oplus W^\perp$; orthogonal projection $P_W$ is self-adjoint idempotent with operator norm one unless zero. Orthonormal bases make coordinates equal inner products: Fourier coefficients in finite dimensions, Parseval as Pythagoras.

The adjoint $T^*$ defined by $\langle Tx, y \rangle = \langle x, T^* y \rangle$ exists uniquely by Riesz representation in finite dimensions, matrix conjugate transpose in orthonormal bases. Self-adjoint ($T = T^*$) operators have real eigenvalues and orthogonal eigenspaces for distinct eigenvalues; spectral theorem: $T$ is diagonalizable in an orthonormal basis, $T = \sum \lambda_k P_k$ with $\lambda_k$ real. Normal operators ($TT^* = T^*T$) diagonalize over $\mathbb{C}$ with possibly complex eigenvalues — unitary diagonalization. Unitary operators preserve norm and inner product, eigenvalues on the unit circle, spectral theorem as rotations in invariant planes over $\mathbb{R}$.

Singular value decomposition follows: $A = U \Sigma V^*$ with orthonormal $U, V$ and nonnegative diagonal $\Sigma$, from spectral theorem applied to $A^* A$ and $A A^*$. Singular values are square roots of eigenvalues, rank read from nonzeros, best rank-$k$ approximations by truncation (Eckart-Young). Polar decomposition $A = UP$ with unitary $U$ and positive semidefinite $P = \sqrt{A^* A}$ generalizes orthogonal-diagonal-orthogonal factorizations.

Quadratic forms $q(x) = \langle Ax, x \rangle$ with self-adjoint $A$ classify by signature — numbers of positive, negative, zero eigenvalues — Sylvester's law of inertia: signature basis-independent. Definiteness, principal axes, Morse index in calculus of variations all read the spectral signature. Optimization's Hessian classification is this theorem used daily.

Projections onto subspaces from non-orthogonal decompositions need oblique projections — idempotents generally, self-adjoint exactly when orthogonal. Spectral theory for normal operators unifies: $T$ normal iff unitarily diagonalizable, iff $V$ decomposes into $T$-invariant orthogonal eigenspaces reducing $T$. Functional calculus for normal operators extends polynomials to continuous functions on the spectrum with the same isometry — the finite-dimensional seed of the Hilbert-space spectral theory in the functional analysis module. Unitary operators are the normal isometries: their eigenvalues lie on the unit circle, powers stay bounded, and dynamics is pure rotation in spectral planes.

Least squares is projection theory in applied form. Normal equations $(X^\top X) \hat{\beta} = X^\top y$ say residuals are orthogonal to the column space; QR and SVD solve them stably as the numerical module showed. Best approximation in $L^2$ by subspaces — conditional expectation, Fourier truncation, polynomial regression — is one theorem with many costumes, Hilbert's projection theorem in finite dimensions being elementary but complete. Students should recognize every "best fit" argument in statistics and signal processing as this lesson's orthogonal decomposition.

Positive semidefinite operators factor as $A^{1/2}$ through the spectral square root, and covariance matrices in statistics are exactly positive semidefinite operators with spectrum read as principal component variances.

For practice, students should run Gram-Schmidt on $(1,1,0)$, $(1,0,1)$, $(0,1,1)$ in $\mathbb{R}^3$ and verify orthonormality. They should prove distinct eigenspaces of a self-adjoint operator are orthogonal, and complete the spectral theorem proof by induction on dimension using an eigenvector. Finally, they should compute the SVD of $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ via eigenspaces of $A^\top A$ and write the polar decomposition.

## Key ideas
- Inner products give norms, angles, orthogonality, and projections with $V = W \oplus W^\perp$.
- Gram-Schmidt builds orthonormal bases; coordinates become inner products.
- Adjoints are conjugate transposes in orthonormal bases; self-adjoint operators diagonalize (spectral theorem).
- Normal operators diagonalize unitarily over $\mathbb{C}$; SVD and polar decomposition follow.
- Sylvester's law of inertia classifies quadratic forms by signature.

# Numerical Eigenvalue Algorithms

Eigenvalues underlie vibration analysis, principal components, quantum chemistry, and PageRank. Power iteration finds dominant eigenvalues; QR iteration computes all eigenvalues of symmetric matrices through tridiagonal reduction; Lanczos builds Krylov spectra for sparse giants. This lesson develops the algorithms and their convergence theory.

Power iteration applies $A$ repeatedly to a vector: $\mathbf{x}_{k+1} = A \mathbf{x}_k / \| A \mathbf{x}_k \|$ converges to the dominant eigenvector at rate $|\lambda_2 / \lambda_1|$ per step under a dominant eigenvalue gap. Rayleigh quotient accelerates eigenvalue estimates quadratically. Inverse iteration with shifts solves $(A - \sigma I) \mathbf{x} = \mathbf{y}$ to refine eigenvectors near $\sigma$, cubically convergent at exact shifts — the workhorse inside shift-invert eigensolvers. Deflation extracts subsequent eigenpairs, numerically touchy as computed pairs lose orthogonality, repaired by reorthogonalization.

The QR algorithm iterates $A_k = Q_k R_k$, $A_{k+1} = R_k Q_k$: eigenvalues emerge on the diagonal at linear rates governed by eigenvalue separation ratios, dramatically accelerated by Wilkinson shifts choosing the shift nearest the bottom-right $2 \times 2$ block — cubic convergence in practice. Francis double-shift handles real nonsymmetric pairs. Symmetric tridiagonal reduction by Householder reflections precedes QR: similarity transformations preserving eigenvalues while zeroing entries, $O(n^3)$ once, then $O(n)$ per QR sweep on tridiagonal costs.

Sparse and structured problems outgrow dense QR. Lanczos iteration builds an orthonormal Krylov basis with tridiagonal projection whose Ritz values converge to extreme eigenvalues first — eigenvalues of sparse matrices from partial differential operators being the industrial case. Arnoldi generalizes to nonsymmetric. Matrix sign functions, Schur decompositions, and generalized problems $Ax = \lambda B x$ complete the dense theory: QZ algorithm for pencil eigenvalues, balancing scalings improving accuracy before everything.

Sensitivity theory governs trust. Bauer-Fike bounds eigenvalue perturbations by $\kappa(V)$ times matrix perturbations for diagonalizable matrices — eigenvector conditioning again. Symmetric eigenvalues are perfectly conditioned: Weyl's inequalities bound shifts by perturbation norms directly, no eigenvector factor. Pseudospectra visualize near-eigenvalues under perturbation for nonnormal matrices, spurious eigenvalues from rounding living inside $\varepsilon$-pseudospectra. Backward-stable algorithms compute exact eigenvalues of nearby matrices; forward accuracy is conditioning's gift or refusal.

Structured eigenvalue problems multiply specialist solvers: generalized problems from pencil theory, Hamiltonian and symplectic eigenproblems preserving structure in control theory, periodic eigenvalue problems for monodromy in ODE stability. Tensor eigenvalue problems — best rank-1 approximations, symmetric tensor spectra — resist closed algorithms and run iterative schemes. Nonlinear eigenvalue problems $T(\lambda) x = 0$ from delay equations and photonic crystals linearize by companion-type constructions or iterate contour-integral methods (Beyn's algorithm counts eigenvalues in regions by moments of resolvents).

Large-scale practice is Krylov-centric: ARPACK's implicitly restarted Arnoldi, LOBPCG for extreme eigenpairs of SPD pencils in electronic structure, FEAST contour slicing for interior spectra. Randomized numerical linear algebra sketches matrices to approximate spectra in passes over data — randomized SVD estimating dominant subspaces at streaming cost. The QR algorithm remains the dense default; everything else exists because matrices outgrew dense storage or needed structure preserved.

Eigenvalue-free applications complete the picture: matrix functions such as exponentials and logarithms computed by Schur-Parlett recurrences from triangular factorizations, sign functions for dielectric interfaces, and the exponential integrators of the ODE lesson all consume the same triangular decompositions robustly.

For practice, students should prove power iteration's rate $|\lambda_2 / \lambda_1|$ for a diagonalizable matrix with distinct dominant eigenvalue magnitude, and exhibit failure when $\lambda_1 = -\lambda_2$. They should execute two QR iterations by hand on a $2 \times 2$ symmetric matrix and observe diagonal convergence. Finally, they should explain why Lanczos without reorthogonalization produces ghost Ritz values, ghost copies of converged eigenvalues.

## Key ideas
- Power iteration converges at the eigenvalue gap ratio; Rayleigh quotients accelerate.
- Inverse iteration refines at cubic rates near shifts; deflation accumulates orthogonality loss.
- QR iteration with Wilkinson shifts computes full spectra, cubic in practice.
- Lanczos and Arnoldi extract extreme eigenvalues of sparse matrices from Krylov subspaces.
- Balancing, tridiagonal reduction, and QZ handle scaling and generalized problems.

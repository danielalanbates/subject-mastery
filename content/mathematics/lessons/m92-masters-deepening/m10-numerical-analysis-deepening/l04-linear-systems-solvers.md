# Solving Linear Systems

Gaussian elimination with partial pivoting factors $A = LU$ and solves $Ax = b$ in $O(n^3)$ operations; structured matrices admit faster factorizations. Iterative methods — Jacobi, Gauss-Seidel, conjugate gradients — exploit sparsity and symmetry at $O(\text{nnz})$ per iteration. This lesson compares direct and iterative solvers and their stability theory.

Partial pivoting selects the largest available pivot per column, keeping multipliers bounded by one and growth factors modest in practice; complete pivoting and rook pivoting trade cost for guarantees. Stored $LU$ solves for many right-hand sides at $O(n^2)$ each. Cholesky $A = LL^\top$ halves work for symmetric positive definite systems — covariance matrices, normal equations, finite element stiffnesses. QR by Householder reflections is backward stable without pivoting concerns and extends to least squares $\min \| Ax - b \|$ directly, avoiding normal equations' squared condition number $\kappa(A)^2$.

Sparsity changes everything. Sparse direct solvers order fill-reducing permutations (nested dissection, AMD), factorize, and solve: the workhorses of finite element simulation. Iterative solvers avoid factorization: stationary splittings converge under spectral conditions — Jacobi under strict diagonal dominance, Gauss-Seidel under symmetry positive definiteness via energy decrease. Krylov methods — conjugate gradients for SPD, GMRES and BiCGSTAB generally — build optimal correction in expanding Krylov subspaces, preconditioners $M \approx A^{-1}$ compressing spectra toward one. CG convergence is bounded by $\sqrt{\kappa} \log(2 / \epsilon)$ iterations: condition number returns as convergence governor.

Least squares numerics prefer QR or SVD over normal equations: SVD gives rank-revealing truncated solutions and minimum-norm answers, the engine of principal component analysis and regularized inversion. Iterative refinement in working precision, compensated by residuals computed in extended precision, recovers componentwise accuracy.

Least squares deserves its own stability analysis. Forming normal equations $A^\top A$ squares condition numbers — $\kappa = 10^8$ becomes $10^{16}$, total loss — while QR of $A$ itself works at $\kappa$. Column pivoting in QR reveals rank and produces basic solutions; complete orthogonal decomposition handles rank-deficient problems gracefully. Total least squares perturbs $A$ as well as $b$ for errors-in-variables models via SVD. Regularized least squares (Tikhonov) $\min \| Ax - b \|^2 + \lambda \| x \|^2$ is the continuous knee between underdetermined noise amplification and bias, cross-validation choosing $\lambda$ — the regression lesson's ridge in solver clothing.

Iterative refinement deserves emphasis as the cheapest accuracy insurance in practice: after solving, compute residuals in higher precision, solve the correction equation, update. One or two refinements typically recover full working accuracy for moderately conditioned systems, and componentwise backward stability follows under componentwise residual bounds. Mixed-precision iterative refinement — factor in half or single precision on tensor-core hardware, refine in double — delivers an order of magnitude speedup at double-precision answers, the current direction of exascale solver design.

Structure exploitation multiplies across domains: Toeplitz systems from convolution and time series solve superfast algorithms; Hankel and Vandermonde systems appear in Prony methods and coding; arrowhead and bordered systems in optimization KKT conditions. Each structure has its $O(n \log^2 n)$ or $O(n^2)$ algorithm, and recognizing structure before reaching for dense $LU$ is a professional reflex this lesson means to instill.

Multigrid deserves its sentence here: smoothing short-wavelength error iteratively on coarser grids achieves optimal $O(n)$ convergence for elliptic discretizations, the one iterative method whose iteration count is mesh-independent.

For practice, students should implement elimination with partial pivoting on a $3 \times 3$ system, tracking multipliers and a residual check. They should derive Cholesky's algorithm from $A = LL^\top$ row by row for a $3 \times 3$ SPD matrix. Finally, they should run conjugate gradients in analysis on a diagonal SPD system with eigenvalues $1$ and $100$, explaining convergence in at most two iterations in exact arithmetic and slower under spectrum clustering changes.

## Key ideas
- $LU$ with partial pivoting is backward stable; Cholesky halves SPD work; QR handles least squares.
- Normal equations square the condition number — avoid them when accuracy matters.
- Sparse direct methods order fill; Krylov methods iterate in expanding subspaces.
- CG iteration counts scale like $\sqrt{\kappa}$; preconditioning compresses spectra.
- SVD gives rank-revealing least squares and minimum-norm solutions.

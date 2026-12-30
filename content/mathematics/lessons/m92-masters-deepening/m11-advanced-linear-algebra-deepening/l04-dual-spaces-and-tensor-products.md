# Dual Spaces and Tensor Products

The dual space $V^*$ of linear functionals carries transposes of operators and annihilators of subspaces. Tensor products build multilinear objects — bilinear forms, determinants, tensors of physics — from pairs of spaces. This lesson develops duality and tensors algebraically.

For finite-dimensional $V$, $\dim V^* = \dim V$; the dual basis $e^i$ dual to basis $e_i$ satisfies $e^i(e_j) = \delta^i_j$. Transpose $T^t : W^* \to V^*$ of $T : V \to W$ is the adjoint without inner product. Annihilators $W^\circ \subseteq V^*$ of subspaces satisfy $\dim W + \dim W^\circ = \dim V$ and $(V/W)^* \cong W^\circ$. Reflexivity: $V^{**} \cong V$ canonically in finite dimensions — the identity map with double evaluation — failing canonically in infinite dimensions, where $X^{**}$ is genuinely bigger.

Exterior and symmetric algebras organize multilinear maps. Alternating $n$-linear forms are multiples of determinants: $\Lambda^n V^*$ is one-dimensional for $\dim V = n$, spanned by $\det$. Wedge products $v \wedge w$ antisymmetrize tensors; $\Lambda^k V$ has dimension $\binom{n}{k}$. Grassmannian geometry, Plücker coordinates, and differential forms in calculus all live here. Symmetric powers $\operatorname{Sym}^k V$ symmetrize instead: polynomial functions of degree $k$ on $V^*$ are $\operatorname{Sym}^k V$, monomials forming bases.

Tensor product $V \otimes W$ has the universal property: bilinear maps $V \times W \to U$ correspond bijectively to linear maps $V \otimes W \to U$. Pure tensors $v \otimes w$ span; dimension multiplies: $\dim V \otimes W = \dim V \cdot \dim W$. Operators $T \otimes S$ act factorwise; $\operatorname{End}(V \otimes W) \cong \operatorname{End}(V) \otimes \operatorname{End}(W)$. Quantum mechanics' composite systems are tensor products of Hilbert spaces, entanglement being non-product tensors — rank beyond pure tensors, Schmidt decomposition via SVD from the previous lesson.

Contractions pair $V$ with $V^*$: evaluation $V^* \otimes V \to F$ is trace in coordinates. Einstein summation in physics is tensor contraction notation. Indices up and down in relativity are $V$ versus $V^*$ membership, metrics mediating isomorphisms $V \cong V^*$ noncanonically. Classification of tensors up to $GL(V) \times GL(W)$ action is wild in general — matrix equivalence is easy (rank), three-tensor equivalence is a research frontier connected to quantum complexity.

Hom-tensor adjunction organizes multilinear algebra: $\operatorname{Hom}(V \otimes W, U) \cong \operatorname{Hom}(V, \operatorname{Hom}(W, U))$ curries bilinear maps into linear ones valued in operator spaces. Matrix multiplication itself is contraction of tensors; Einstein summation is the notation. Duality pairs tensors with tensors: $(V \otimes W)^* \cong V^* \otimes W^*$ finite-dimensionally, evaluation pairing factorwise. The Kronecker product of matrices is tensor product of operators — eigenvalues multiply, used in Lyapunov equations and quantum simulations where Kronecker structure is exploited or feared.

Entanglement measures quantify non-productness: Schmidt coefficients via SVD of coefficient matrices bipartite; tensor rank multipartite, NP-hard in general and central to quantum information complexity. SLOCC equivalence classes of multi-qubit states are representation theory of $GL(2)^{\otimes n}$. Symmetric tensors from indistinguishable particles live in symmetric powers — bosons; alternating tensors antisymmetrize fermions, Slater determinants being wedge products. The Pauli principle is exterior algebra. Few lessons pay rent across this many subjects.

For practice, students should compute the dual basis and transpose matrix for a shear operator on $\mathbb{R}^2$, verifying $(ST)^t = T^t S^t$. They should prove $\dim \Lambda^2 \mathbb{R}^3 = 3$ by listing wedge basis vectors and identifying with cross products. Finally, they should exhibit a non-product tensor in $\mathbb{R}^2 \otimes \mathbb{R}^2$ — a sum of two pure tensors not reducible to one — and interpret via Schmidt rank.

## Key ideas
- Dual bases, transposes, annihilators; finite-dimensional reflexivity $V^{**} \cong V$.
- Exterior powers are determinant-like; dimension $\binom{n}{k}$; differential forms live here.
- Symmetric powers are polynomial functions; monomial bases.
- Tensor products classify bilinear maps universally; dimensions multiply.
- Entanglement is tensor rank beyond pure tensors; contractions are traces.

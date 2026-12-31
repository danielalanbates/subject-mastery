# Bilinear Forms and Their Classification

A bilinear form $B : V \times V \to F$ is linear in each argument. Symmetric forms over $\mathbb{R}$ classify by signature; alternating forms reduce to symplectic blocks; Hermitian forms over $\mathbb{C}$ classify by inertia again. This lesson develops classification of forms and their matrix congruences.

Given a basis, $B$ has Gram matrix $A$ with $a_{ij} = B(e_i, e_j)$; change of basis acts by congruence $A \mapsto P^\top A P$, not similarity. Symmetric $B$ over $\mathbb{R}$ diagonalizes by congruence to $\operatorname{diag}(1, \dots, 1, -1, \dots, -1, 0, \dots, 0)$: Sylvester's law of inertia says counts of positive and negative signs are invariant. Signature $(p, q, r)$ classifies: positive definite $q = r = 0$ is the inner product case; Lorentzian signature $(n-1, 1)$ is spacetime geometry, light cones where distinguishable by form values. Quadratic forms $Q(x) = B(x, x)$ polarize in characteristic not two: $B(x, y) = \frac{1}{4}[Q(x + y) - Q(x - y)]$.

Alternating forms ($B(x, x) = 0$, skew-symmetric matrices) classify as direct sums of hyperbolic blocks $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ plus zero on the radical: rank is even, symplectic bases exist — Darboux normal form. Hamiltonian mechanics lives here: symplectic vector spaces, canonical coordinates $q, p$ with $B = \sum dq_i \wedge dp_i$. Over finite fields of characteristic two symmetric and alternating diverge, Arf invariants enter.

Hermitian forms over $\mathbb{C}$ mirror real symmetric: congruence diagonalizes to signatures with signs $\pm 1$ on the diagonal, conjugate transpose congruence $P^* A P$. Sesquilinear forms in physics are Hermitian inner products with indefinite metrics on Krein spaces, used in quantum field theory quantization. Nondegenerate forms give isomorphisms $V \cong V^*$ lowering indices; degenerate forms have radicals $\ker B$ quotients restoring duality.

Orthogonal groups preserve forms: $O(p, q)$ for real signatures, symplectic groups $Sp(2n)$ for alternating forms, unitary groups $U(p, q)$ Hermitian. Their Lie algebras, exponentials, and representation theories are advanced subjects built on this classification. Witt's theorem says isometries between subspaces extend to whole-space isometries for nondegenerate forms — the algebraic cancelation law behind classification uniqueness.

Quadratic forms over finite fields refine the story with characteristic-two subtleties: Arf invariant distinguishes hyperbolic from elliptic planes in even characteristic, Dickson invariants classify orthogonal groups in odd characteristic. Witt groups $W(F)$ collect stable equivalence classes of forms under metabolic summands — algebraic $K$-theory's quadratic chapter, Milnor's conjecture relating Witt groups to Galois cohomology. In characteristic zero, Pontryagin's signature in bounded cohomology and Hirzebruch signature theorem in topology measure these classes geometrically.

Isometry groups' geometry drives applications: Lorentz group $O(1,3)$ is special relativity's symmetry, its spin double cover $SL(2, \mathbb{C})$ quantum spinors; symplectic group is classical mechanics' canonical transformations, generating functions and Hamilton-Jacobi theory translating between coordinates. Positive definite forms give Riemannian metrics — classification trivializes, geometry begins — curvature replacing signature as the invariant. Students meeting pseudo-Riemannian geometry later will find this lesson's congruence classes as its linear algebra chapter, complete.

Bilinear algebra also underlies optimization duality: saddle-point problems $\min_x \max_y x^\top A y$ are indefinite bilinear forms in disguise, minimax theorems are separation theorems for these forms, and convex-concave game dynamics inherit symplectic stability questions from the alternating case.

For practice, students should diagonalize the form with matrix $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ by congruence and determine its signature. They should put the alternating form with matrix having ones above the diagonal in dimension four into symplectic normal form, exhibiting basis change. Finally, they should prove rank $4$ alternating forms in dimension $6$ have a $2$-dimensional radical and describe the quotient symplectic space.

## Key ideas
- Bilinear forms transform by congruence $P^\top A P$ under basis change.
- Sylvester's law: symmetric real forms classify by signature $(p, q, r)$.
- Alternating forms reduce to symplectic blocks plus radical; Darboux normal form.
- Hermitian forms mirror symmetric classification over $\mathbb{C}$; Lorentzian signature is spacetime.
- Orthogonal, symplectic, and unitary groups are the isometry groups; Witt's theorem extends partial isometries.

# Multilinear Algebra and Determinants

The determinant is the unique alternating multilinear form on columns normalized at the identity. Its properties — multiplicativity, adjugates, exterior characterization — make it the volume form of linear algebra. This lesson characterizes determinants axiomatically and develops multilinear algebra's working theorems.

Alternating multilinear forms $V^n \to F$ for $\dim V = n$ form a one-dimensional space: any two differ by a scalar, since swapping equal basis expressions forces proportionality on basis tuples, and multilinearity extends. Determinant is the normalized one. Consequences flow: $\det(AB) = \det A \det B$ because both sides normalized multiplicative in $B$'s columns; $\det$ of a triangular matrix is the diagonal product; row operations scale, swap-negate, or preserve. Cofactor expansion and adjugate $\operatorname{adj}(A) A = \det(A) I$ give Cramer formulas and inverse criteria. Exterior power $\Lambda^n V^*$ being one-dimensional is the coordinate-free statement; top exterior powers are volume forms, orientation in geometry.

Characteristic polynomials, eigenvalues via $\det(A - \lambda I)$, and Cayley-Hamilton stand downstream. Permanent, the unsigned cousin, is $\#P$-hard — counting perfect matchings — an instructive complexity cliff from sign cancellation. Determinantal identities: Jacobi's formula for derivative of determinant, matrix determinant lemma $\det(I + uv^\top) = 1 + v^\top u$ powering Kalman filter covariance updates. Plücker relations characterize decomposable wedges $\Lambda^k$ inside exterior algebra, Grassmannian equations.

Multilinear maps beyond alternating: symmetric tensors and polarization identities recover symmetric bilinear forms from quadratic forms in characteristic not two. Tensor rank, border rank, and Waring problems classify symmetric tensors polynomially hard. Determinantal point processes sample subsets with probability $\det K_S$, repulsion encoded by volumes — modern determinantal point processes in machine learning descend from this lesson.

Exterior algebra completes the axiomatic picture. The wedge product extends bilinearly with $v \wedge v = 0$ and graded commutativity $(-1)^{pq}$ between $p$- and $q$-vectors; exterior derivative $d$ in differential geometry is the alternating multilinear extension of differentiation, Stokes' theorem the global fundamental theorem of calculus read through determinants as volume forms. Interior products contract wedges with dual vectors, Lie derivatives move along flows. Grassmannians parametrize $k$-planes by Plücker coordinates in projective space $\mathbb{P}(\Lambda^k V)$ subject to quadratic relations — algebraic geometry's first moduli spaces, dimension $k(n - k)$.

Determinants over general commutative rings behave by universal polynomial identities: prove over $\mathbb{Z}$ by generic matrices, specialize anywhere. Cayley-Hamilton over rings, adjugate identities, and Cramer's rule over commutative rings all descend this way. Characteristic-polynomial coefficients are traces of exterior powers — Newton's identities relating power sums of eigenvalues to elementary symmetric ones — and exterior algebra makes those identities structural rather than computational accidents. Multilinear algebra is where linear algebra becomes geometry.

Volume forms generalize: densities $|\det|$ transform without orientation choices, integrating on non-orientable manifolds where forms fail globally. Jacobian determinants in change of variables from the measure module are absolute values of these local volume comparisons, and the sign records orientation compatibility. Determinantal inequalities — Hadamard's bound on Gram determinants by products of vector norms, Minkowski's determinant theorem on lattice minima — turn volume into geometry of numbers, sphere packing bounds descending from them through the nineteenth and twentieth centuries.

Determinantal formulas also compute volumes of parallelotopes, Jacobian factors in coordinate changes, and discriminants distinguishing repeated roots, one invariant serving algebra, geometry, and analysis simultaneously in daily practice.

For practice, students should prove one-dimensionality of alternating forms on $\mathbb{R}^2$ directly: values on basis pairs determine all values by multilinear expansion. They should prove $\det(AB) = \det A \det B$ axiomatically by fixing $A$ invertible and comparing forms in $B$'s columns, then extending by density. Finally, they should compute the permanent of a $3 \times 3$ permutation-pattern matrix and contrast with its determinant's cancellation.

## Key ideas
- Determinant is the unique normalized alternating multilinear form; $\Lambda^n V^*$ is one-dimensional.
- Multiplicativity, triangular evaluation, adjugates, and Cramer follow axiomatically.
- Exterior characterization makes volume and orientation coordinate-free.
- Permanent shows sign cancellation is computational power: $\#P$-completeness.
- Matrix determinant lemma and Plücker relations are working identities in filtering and geometry.

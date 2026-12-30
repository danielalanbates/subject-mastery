# Normed and Banach Spaces

Functional analysis studies infinite-dimensional vector spaces with a notion of size. A norm $\| \cdot \|$ is a length function: nonnegative, zero only at zero, homogeneous $\| \alpha x \| = |\alpha| \, \| x \|$, and satisfying the triangle inequality $\| x + y \| \leq \| x \| + \| y \|$. A normed space is a vector space with a norm; a Banach space is a complete normed space. This lesson builds the vocabulary and the standing examples.

Convergence, Cauchy sequences, completeness, and continuity all use the norm metric $d(x, y) = \| x - y \|$. A linear map $T : X \to Y$ between normed spaces is continuous if and only if it is bounded: there is $M$ with $\| T x \| \leq M \| x \|$ for all $x$, and the operator norm $\| T \|$ is the smallest such $M$, the supremum over the unit sphere. Continuity at zero implies continuity everywhere for linear maps, and boundedness is continuity. The space of bounded linear operators $\mathcal{L}(X, Y)$ with the operator norm is itself normed, and Banach when $Y$ is complete. The dual space $X^*$ of continuous linear functionals is always Banach, even when $X$ is not.

Standing examples recur throughout the subject. The sequence spaces $\ell^p$ with norm $\left( \sum_k |x_k|^p \right)^{1/p}$ for $1 \leq p < \infty$ and essential supremum for $p = \infty$; $C([0,1])$ with the supremum norm; $L^p$ spaces from measure theory; Sobolev spaces $W^{k,p}$ controlling derivatives in $L^p$; spaces of continuous functions on compacta with sup norm, complete by the uniform convergence theorem from real analysis. Finite-dimensional normed spaces are all complete and all norms equivalent there, which is why infinite dimensions are where the theory lives.

Subspaces, quotients, and duality organize structure. Closed subspaces of Banach spaces are Banach. Quotient spaces $X/Y$ for closed $Y$ carry the quotient norm $\inf_{y \in Y} \| x + y \|$ and are Banach. The dual of $\ell^p$ is $\ell^q$ for conjugate exponents — Hölder's inequality from the measure module is exactly the duality pairing — and the dual of $c_0$ is $\ell^1$. Reflexive spaces, where the double dual returns the space isometrically, include Hilbert spaces and $\ell^p$ for $1 < p < \infty$, but not $C([0,1])$ or $\ell^1$. Reflexivity governs weak compactness of bounded sets, with consequences throughout variational calculus.

Isometries and norms from inner products appear next lesson. Equivalent norms share topology and completeness; inequivalent norms on infinite-dimensional spaces give completion different spaces from the same algebra. The completion of a normed space is its Banach envelope, sequences modulo null Cauchy sequences, the same construction that builds $\mathbb{R}$ from $\mathbb{Q}$ and $L^p$ from simple functions. Students should see one construction three times: rationals to reals, simple functions to $L^p$, pre-Hilbert to Hilbert.

Equivalent norms deserve one precise statement. Two norms on the same vector space are equivalent when each is bounded by a constant multiple of the other; they then induce the same topology, the same convergent sequences, and the same completeness. On finite-dimensional spaces all norms are equivalent, proved by comparing with the Euclidean norm on coordinates and using compactness of spheres. In infinite dimensions inequivalent norms are the norm: $L^1$ and $L^2$ norms on the same simple functions complete to different spaces, and the choice of norm is part of the data of every theorem.

For practice, students should verify the $\ell^p$ norm is indeed a norm by proving Minkowski's inequality from Hölder as in the measure module. They should show a linear functional on a normed space is continuous if and only if it is bounded on the unit ball. Finally, they should prove $C([0,1])$ with the supremum norm is complete by taking a Cauchy sequence of functions, extracting pointwise limits, and upgrading pointwise to uniform convergence via the Cauchy condition.

## Key ideas
- Norm axioms turn a vector space into a metric space; completeness makes it Banach.
- Linear maps are continuous iff bounded; operator norm measures the bound.
- $\ell^p$, $C([0,1])$, $L^p$, and Sobolev spaces are the standing Banach examples.
- Duals are always Banach; $(\ell^p)^* = \ell^q$ by Hölder duality.
- Reflexivity, closed subspaces, and quotients complete the structural vocabulary.

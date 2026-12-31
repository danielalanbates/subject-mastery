# Recurrence Relations and Generating Functions

Sequences defined recursively — Fibonacci, divide-and-conquer costs, linear recurrences with constant coefficients — solve by characteristic roots, generating functions, and master theorems. This lesson develops linear recurrences completely in outline and asymptotic methods for nonlinear divide-and-conquer recurrences.

Linear recurrences $a_n = c_1 a_{n-1} + \cdots + c_k a_{n-k}$ have characteristic polynomial $x^k - c_1 x^{k-1} - \cdots - c_k$. Distinct roots give $a_n = \sum A_i r_i^n$; repeated roots multiply by powers of $n$; complex roots give damped oscillations. Fibonacci: characteristic $x^2 = x + 1$, roots golden ratio and conjugate, Binet formula $F_n = (\varphi^n - \psi^n) / \sqrt{5}$. Nonhomogeneous terms by particular solutions mirroring undetermined coefficients for ODEs — same algebra, discrete stage. Matrix exponentiation computes $n$th terms in $O(\log n)$ matrix multiplications, fast doubling for Fibonacci.

Generating functions convert recurrences to rational algebra mechanically: $A(x) = \sum a_n x^n$, shift properties turn recurrence into $A(x) = P(x) / Q(x)$, partial fractions extract coefficients as sums of geometric terms — the methodical version of characteristic roots, superior for nonhomogeneous and convolution recurrences. Catalan generating function satisfies quadratic $C = 1 + x C^2$ solved by the quadratic formula with branch choice at zero. Multivariate generating functions open enumeration of lattice paths, trees, and combinatorial species.

Divide-and-conquer recurrences $T(n) = a T(n/b) + f(n)$ solve by recursion trees and the master theorem: polynomial $f$ against $n^{\log_b a}$ growth decides dominance — cases for geometrically decaying, balanced, and geometrically increasing work levels. Akra-Bazzi generalizes to perturbed arguments. Amortized analysis relates: aggregate, accounting, and potential methods bound sequences of operations where worst-case singles mislead, dynamic arrays and splay trees the exemplars.

Nonlinear recurrences resist closed forms and demand asymptotic methods: contraction and monotone convergence for logistic maps, bifurcation cascade period-doubling in $x_{n+1} = r x_n (1 - x_n)$ leading to Feigenbaum universality — the same constants across unimodal maps, renormalization fixed points in disguise. Generating functions for nonlinear recurrences become algebraic or differential equations: tree-like structures satisfy functional equations $T = \phi(T)$ solved by Lagrange inversion, counting Galton-Watson trees and plane-oriented maps by implicit function extraction, singularity analysis reading asymptotics from branch points.

Master-theorem refinements handle irregular splits: Akra-Bazzi for $T(x) = \sum a_i T(b_i x + h_i(x)) + g(x)$ with characteristic root determining polynomial order, quicksort expected costs and randomized incremental constructions as its exhibits. Substitution methods guess-and-verify forms; iteration trees visualize work level by level. Recurrence solving in practice is pattern recognition among: linear algebra form, generating function rationalization, recursion-tree bounds, potential methods for amortized sequences. Each exact method of this lesson has a corresponding asymptotic shadow for inequalities.

Honest asymptotics finish the lesson: $\Theta$-notation hides constants that matter at engineering scales, and $n$ departing from toy sizes often reverses recursion-tree predictions — cache effects, constant factors, and memory hierarchies are recurrences too, measured rather than solved. State the method and its regime together.

Catalan structures return periodically: rotations of binary trees, stack-sortable permutations, and noncrossing partitions share generating functions because the same recursive decomposition governs them — the deepest counting lesson is recognizing one recurrence in many costumes.

For practice, students should solve $a_n = 5 a_{n-1} - 6 a_{n-2}$ with $a_0 = 1$, $a_1 = 4$ by characteristic roots $2, 3$, obtaining closed form and verifying $n = 2$. They should derive the Catalan generating function from $C = 1 + x C^2$ and extract the coefficient formula. Finally, they should apply the master theorem to $T(n) = 3 T(n/4) + n \log n$ and justify the case by comparing $\log_4 3$ against exponent $1$ with the logarithmic factor.

## Key ideas
- Linear recurrences factor through characteristic polynomials; repeated roots gain polynomial factors.
- Generating functions rationalize recurrences; partial fractions extract closed forms.
- Matrix exponentiation and fast doubling compute distant terms in $O(\log n)$ steps.
- Master theorem classifies divide-and-conquer costs by recursion-tree level growth.
- Amortized analysis bounds operation sequences where worst-case analysis overcharges.

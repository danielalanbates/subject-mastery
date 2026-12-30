# Quotient Groups

A normal subgroup lets us form a quotient group: collapse the subgroup to a single point and multiply the resulting cosets. Quotients are the groups that remain after imposing relations, and most classification theorems are statements that some group is a quotient of something simpler, or that something is built by stacking quotients.

Let $N$ be a normal subgroup of $G$. The quotient $G/N$ is the set of cosets $aN$ with multiplication $(aN)(bN) = (ab)N$, well defined exactly because normality gives $aNb = abN$ for all $a, b$. The identity is $N$ itself, inverses are $(aN)^{-1} = a^{-1}N$, and the natural map $G \to G/N$ is a surjective homomorphism with kernel $N$ by the first isomorphism theorem. When $N$ is not normal, cosets still partition $G$ but no compatible multiplication exists; normality is precisely the price of quotient multiplication.

Examples calibrate intuition. $\mathbb{Z}/n\mathbb{Z}$ is the quotient of $\mathbb{Z}$ by $n\mathbb{Z}$. The sign quotient $S_n/A_n \cong \mathbb{Z}/2\mathbb{Z}$ collapses even and odd permutations to two points. $GL_n(\mathbb{R})/SL_n(\mathbb{R}) \cong \mathbb{R}^*$ via determinant. The commutator quotient $G/[G,G]$ is the largest abelian quotient of $G$; $S_3/[S_3, S_3] \cong \mathbb{Z}/2\mathbb{Z}$ since its commutator subgroup is $A_3$. Fundamental groups of spaces and covering theory reuse these quotients topologically.

Simple groups are those with no nontrivial proper normal subgroups: the atoms of quotient construction. Abelian simple groups are exactly $\mathbb{Z}/p\mathbb{Z}$ for primes $p$. $A_n$ is simple for $n \geq 5$, the keystone of quintic insolvability. The alternating group $A_5$ of order $60$ is the smallest nonabelian simple group. The classification of finite simple groups — cyclic of prime order, alternating $A_n$ for $n \geq 5$, and $26$ sporadic groups including the Monster with roughly $8 \times 10^{53}$ elements — completed around 1980 after a century of work by hundreds of mathematicians. Every finite group is built from simple groups by extensions, the Jordan-Hölder theorem guaranteeing the composition factors are unique up to order and isomorphism.

Extensions reverse quotients: given normal $N$ and quotient $Q$, an extension is a group $G$ with a short exact sequence $1 \to N \to G \to Q \to 1$. Split extensions are semidirect products $N \rtimes Q$ where an action of $Q$ on $N$ records the twisting; $S_3 \cong \mathbb{Z}/3\mathbb{Z} \rtimes \mathbb{Z}/2\mathbb{Z}$ with sign action is the model. Nonsplit extensions exist and matter: $\mathbb{Z}/4\mathbb{Z}$ does not split over $\mathbb{Z}/2\mathbb{Z}$. Cohomology $H^2(Q; N)$ classifies extensions, the beginning of homological algebra.

Composition series make the atomic decomposition concrete. A group has a composition series if it can be built by successive quotients each simple. Finite groups always do, by taking a maximal chain of normal subgroups. Solvable groups are those whosecomposition factors are all abelian — equivalently iterated commutators reach the identity — and Galois theory in two lessons turns on exactly this property: a polynomial is solvable by radicals exactly when its Galois group is solvable.

For practice, students should compute $G/N$ explicitly for $G = \mathbb{Z}/12\mathbb{Z}$ and $N = \{0, 4, 8\}$, identifying the quotient as $\mathbb{Z}/4\mathbb{Z}$. They should verify well-definedness of coset multiplication fails for a non-normal subgroup of $S_3$, exhibiting two representatives giving different products. Finally, they should find a composition series for $S_4$ and list its simple factors.

## Key ideas
- Normal subgroups are exactly the kernels of homomorphisms and exactly the subgroups quotients can collapse.
- $G/N$ multiplies cosets; the natural map is surjective with kernel $N$.
- Simple groups are the atoms: $\mathbb{Z}/p$, $A_n$ for $n \geq 5$, and $26$ sporadic groups by classification.
- Extensions stack groups by short exact sequences; split ones are semidirect products.
- Composition factors are unique (Jordan-Hölder); solvability means all factors abelian.

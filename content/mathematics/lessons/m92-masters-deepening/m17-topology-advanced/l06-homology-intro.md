# Homology Introduction: Singular Chains and Mayer-Vietoris

Singular homology assigns abelian groups $H_n(X)$ measuring $n$-dimensional holes, functorial and homotopy invariant, computed by Mayer-Vietoris decomposition. This lesson builds singular homology: simplices, chain complexes, boundary, homology groups, excision, and applications.

Singular $n$-simplices $\Delta^n \rightarrow X$ continuous maps; chain group $C_n(X)$ free abelian on them; boundary $\partial \sigma = \sum_i (-1)^i \sigma|_{[v_0 \dots \hat{v}_i \dots v_n]}$ face omissions. $\partial^2 = 0$ simplex face cancellation. Cycles $Z_n = \ker \partial$, boundaries $B_n = \operatorname{im} \partial$, homology $H_n = Z_n / B_n$. $H_0$ is the free abelian group on path components, $H_1$ is the abelianization of $\pi_1$ (first Hurewicz theorem), and $H_n(S^n) = \mathbb{Z}$. Functoriality: continuous maps induce homomorphisms on homology, and homotopic maps induce the same homomorphism.

Mayer-Vietoris long exact sequence from open cover short exact chain sequence: $\cdots \rightarrow H_n(U \cap V) \rightarrow H_n(U) \oplus H_n(V) \rightarrow H_n(X) \rightarrow H_{n-1}(U \cap V) \rightarrow \cdots$ Connect spheres wedges: $H_n(S^n)$ by two disks intersection homotopy $S^{n-1}$ induction. Reduced homology $\tilde{H}$ kills $H_0$ basepoint component. Relative homology pairs $(X, A)$, long exact of pair, excision $H_n(X, A) \cong H_n(X \setminus U, A \setminus U)$ closure inside interior — local computations.

Applications: Borsuk-Ulam from $H_n$ antipodal, Brouwer fixed point homology contradictions, invariance of domain homology local $H_n(\mathbb{R}^n, \mathbb{R}^n \setminus 0) = \mathbb{Z}$ distinguishes dimensions. Kunneth formula tensor/tor chain products degree module homology algebra. Euler characteristic $\sum (-1)^i \operatorname{rank} H_i$ finite complexes additive under gluing.

Homotopy invariance is proved by prism operators: a homotopy between maps gives a chain homotopy between induced maps, so homology factors through the homotopy category and depends only on homotopy type. Cellular homology from CW structures computes the same groups from cell attaching maps, with boundary matrices recording degrees of attaching maps: for surfaces this recovers genus and orientability, and for $\mathbb{RP}^n$ it yields the $2$-torsion pattern. Cup products on cohomology refine homology groups into graded rings detecting intersections of cycles: the cup square of the $\mathbb{RP}^2$ generator is nonzero while torus generators cup to the top class, distinguishing spaces with identical homology groups but different ring structure. Poincaré duality for closed orientable $n$-manifolds pairs $H_k$ with $H_{n-k}$ through cap product with a fundamental class.

Euler characteristic ties homology to combinatorics: for finite CW complexes it equals the alternating sum of cell counts, so problems about vector fields (the hairy ball theorem), fixed points (Lefschetz numbers), and triangulations reduce to computing the alternating sum of homology ranks. The Kunneth formula expresses homology of products through tensor products and Tor terms of factor homologies, and higher Hurewicz theorems relate homotopy groups to homology in the first nontrivial degree: the Hurewicz homomorphism from the $n$th homotopy group to $n$th homology is an isomorphism for $(n-1)$-connected spaces. These tools feed algebraic topology computations throughout the program, from surface classification in the CW lesson to index theory in functional analysis.

For practice, students should compute $H_*(S^1)$ via Mayer-Vietoris two arcs whose intersection has two components; the sequence forces $H_1 = \mathbb{Z}$, $H_0 = \mathbb{Z}$. They should prove $H_0(X) = \mathbb{Z}[\pi_0(X)]$ path components: boundaries identify paths within components generating relations. Finally, they should apply excision to compute $H_n(D^n, S^{n-1}) = \mathbb{Z}$ locally and connect long exact pair sequence.

## Key ideas
- Singular chains $\partial^2 = 0$; homology is cycles modulo boundaries.
- $H_0$ counts components; $H_1$ is $\pi_1$ abelianization.
- Mayer-Vietoris computes homology from open covers inductively.
- Excision localizes relative homology computations.
- Homology powers Brouwer, Borsuk-Ulam, invariance of domain.

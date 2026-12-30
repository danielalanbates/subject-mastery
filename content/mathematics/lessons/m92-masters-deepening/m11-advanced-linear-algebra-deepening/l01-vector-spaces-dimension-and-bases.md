# Vector Spaces, Dimension, and Bases

A vector space over a field $F$ is an abelian group with scalar multiplication satisfying the usual axioms: distributivity, compatibility, identity. Spanning sets, linear independence, and bases organize structure; dimension — the cardinality of any basis — is the master invariant in finite dimensions. This lesson rebuilds linear algebra axiomatically, proving the exchange lemmas the subject stands on.

Linear independence of $v_1, \dots, v_n$ means $\sum a_i v_i = 0$ only for all $a_i = 0$. The span is all finite linear combinations. A basis is independent and spanning. Steinitz exchange: any independent set has size at most any spanning set's size; hence all bases of a finite-dimensional space have equal cardinality $n$, the dimension, and any independent set of size $n$ is a basis. Extension and restriction lemmas let students grow independent sets to bases and shrink spanning sets to bases. Rank-nullity for a linear map $T : V \to W$: $\dim V = \operatorname{rank} T + \dim \ker T$, from a basis extending a kernel basis through the image.

Infinite dimensions need care: Hamel bases exist by Zorn's lemma, with cardinality beyond countable for infinite-dimensional spaces over countable fields, and every vector is a finite combination — no convergence. Schauder bases, topological complements in functional analysis, are different objects; the confusion is worth naming. Direct sums internalize products: $V = V_1 \oplus \cdots \oplus V_k$ when components are independent and spanning; projections, blocks, and quotient spaces $V / W$ with induced maps complete the structural vocabulary. Coordinates relative to a basis identify $V \cong F^n$.

Field dependence is real: $\mathbb{R}$ as a $\mathbb{Q}$-vector space has enormous Hamel dimension, real bases requiring choice; no $\mathbb{Q}$-linearly independent spanning set is explicit. Finite fields give counting: $|F_q^n| = q^n$, subspace counts Gaussian binomial coefficients, codes over finite fields in communications. Change of field is restriction of scalars: $\mathbb{C}$ over $\mathbb{R}$ is dimension two, and complex structures on real spaces are operators $J$ with $J^2 = -I$.

Quotient spaces deserve their universal property stated plainly: linear maps out of $V / W$ correspond bijectively to linear maps out of $V$ vanishing on $W$. Everything from residue classes to homology is this correspondence iterated. Dimension formulas for quotients and products, $\dim V / W = \dim V - \dim W$ and $\dim(V_1 \times V_2) = \dim V_1 + \dim V_2$, are rank-nullity in structural form. Filtrations — chains $0 = V_0 \subseteq V_1 \subseteq \cdots \subseteq V_n = V$ — organize induction on dimension, associated gradeds collecting the successive quotients where invariants like weights and degrees live.

Infinite-dimensional subtleties repay one more pass. Algebraic duals grow: $(F^{(\mathbb{N})})^* = F^{\mathbb{N}}$ strictly, finite-support sequences dualizing to all sequences — the germ of functional analysis's topological duals housed in a later module. Dimension of $F[x]$ is countable infinity; dimension of $\mathbb{R}$ over $\mathbb{Q}$ is continuum cardinality, proved by counting linearly independent subsets against $|F^{(\dim)}| = \max(|F|, \dim)$ for infinite cases. Cardinality arithmetic is thus part of dimension theory, not set-theoretic decoration. Students who internalize exchange, rank-nullity, and quotients can read module theory, homology, and representation theory as dialects of this lesson.

Students should also recognize bases as coordinate systems with transition matrices between them: change-of-basis matrices are invertible, composition corresponds to matrix multiplication, and representation theory begins when group actions permute these coordinates.

For practice, students should prove Steinitz exchange for one element: given independent vectors and a spanning list, if some spanning vector is outside the current span, swap it in preserving independence and spanning. They should prove rank-nullity from basis extension. Finally, they should compute the dimension of the space of symmetric $3 \times 3$ real matrices and exhibit a basis.

## Key ideas
- Independence, span, and bases; Steinitz exchange forces all bases to share cardinality.
- Dimension, rank-nullity, direct sums, and quotients are the finite-dimensional structural core.
- Infinite-dimensional Hamel bases need Zorn and differ from Schauder bases of analysis.
- Restriction of scalars changes dimension: $\mathbb{C}$ over $\mathbb{R}$ is two-dimensional.
- Finite fields turn dimension into counting: subspaces, codes, Gaussian binomials.

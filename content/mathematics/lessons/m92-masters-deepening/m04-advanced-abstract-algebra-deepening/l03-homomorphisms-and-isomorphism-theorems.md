# Homomorphisms and the Isomorphism Theorems

Homomorphisms are structure-preserving maps between groups, and the isomorphism theorems describe how groups, subgroups, and quotients fit together. Together they are the grammar of abstract algebra: every structural statement about groups is parsed through them.

A homomorphism $\varphi : G \to H$ satisfies $\varphi(ab) = \varphi(a)\varphi(b)$ for all $a, b$. It is an isomorphism if it is bijective, an embedding if injective, and a quotient map if surjective. Consequences are immediate: $\varphi(e) = e$, $\varphi(a^{-1}) = \varphi(a)^{-1}$, powers map to powers, and element orders can only shrink under homomorphisms — $\operatorname{ord}(\varphi(a))$ divides $\operatorname{ord}(a)$. The kernel $\ker \varphi = \{g : \varphi(g) = e\}$ is always a normal subgroup, and $\varphi$ is injective if and only if the kernel is trivial. The image $\varphi(G)$ is a subgroup of $H$, and the first isomorphism theorem states

$$G / \ker \varphi \cong \varphi(G).$$

Every group is thus a quotient of a free group by a kernel, and every subgroup arises as an image. For finite groups the order formula $|G| = |\ker \varphi| \cdot |\operatorname{im} \varphi|$ is rank-nullity for groups, the version of Lagrange through a map.

The second isomorphism theorem relates subgroups when one of them is normal. It identifies the quotient of the product subgroup by the normal subgroup with the subgroup divided by their intersection. The third theorem states that quotients of quotients are quotients. Dividing first by a smaller normal subgroup and then by a larger one gives the same result as dividing by the larger subgroup directly, provided both subgroups are normal in the whole group. Correspondence between subgroups of $G/N$ and subgroups of $G$ containing $N$ completes the picture: subgroup lattices of quotients are intervals in the original lattice. Students should draw these lattice correspondences once, carefully; they are used in every later structural argument, from Galois theory to module theory.

Canonical homomorphisms illustrate the theorems. The natural map $G \to G/N$ is surjective with kernel $N$. The sign map $S_n \to \{\pm 1\}$ has kernel $A_n$, giving $S_n / A_n \cong \mathbb{Z}/2\mathbb{Z}$. Determinant $\det : GL_n(\mathbb{R}) \to \mathbb{R}^*$ has kernel $SL_n(\mathbb{R})$. Exponentiation maps $z \mapsto e^z$ from $\mathbb{C}$ onto $\mathbb{C}^*$ have kernel $2\pi i \mathbb{Z}$, the periodicity of the complex exponential from an earlier lesson — the isomorphism theorems were quietly at work there too.

Homomorphisms out of free groups are determined by arbitrary images of generators, with relations as the obstructions for presented groups. This universal property is what makes free groups free: a presentation with generators and relations defines a group precisely so that homomorphisms out of it correspond to tuples of elements satisfying the relations. The same pattern, generators subject to relations, recurs in fundamental groups of spaces, where loops play the role of generators and homotopies supply the relations. Homomorphisms out of products split into components. Dual groups of abelian groups, $\operatorname{Hom}(G, \mathbb{C}^*)$, classify characters in representation theory and Fourier analysis on finite abelian groups: for $G = \mathbb{Z}/n\mathbb{Z}$ the characters are the $n$th roots of unity power maps, and every finite abelian group is isomorphic to its dual noncanonically. The fundamental theorem of finite abelian groups becomes, through homomorphisms, the structure of all finite-dimensional commutative semisimple algebras.

For practice, students should prove $\varphi(e) = e$ from the homomorphism property alone, and compute the kernel and image of the sign homomorphism on $S_4$. They should verify the first isomorphism theorem counting explicitly for the squaring map on $\mathbb{Z}/6\mathbb{Z}$ under addition after identifying the kernel. Finally, they should state the second isomorphism theorem for $H = A_4$ and $N$ a Klein four subgroup of $S_4$ and identify both sides concretely.

## Key ideas
- Homomorphisms preserve products, identity, inverses, and shrink element orders.
- Kernel is normal; injectivity is triviality of the kernel; $G/\ker\varphi \cong \operatorname{im}\varphi$.
- Second and third isomorphism theorems relate subgroup and quotient lattices.
- Canonical examples: sign, determinant, natural quotient maps, complex exponential.
- Homomorphisms out of free groups are arbitrary on generators; characters dualize finite abelian groups.

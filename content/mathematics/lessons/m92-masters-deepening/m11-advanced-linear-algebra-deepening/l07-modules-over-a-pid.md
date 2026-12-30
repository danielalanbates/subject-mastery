# Modules over a PID

Modules generalize vector spaces from fields to rings. Over a principal ideal domain, finitely generated modules decompose completely: free part plus cyclic torsion $R/(d_i)$ with divisibility. This lesson proves the structure theorem's idea via Smith normal form and applies it to abelian groups and $F[x]$-modules.

A module over a ring $R$ is an abelian group with $R$-scalar multiplication. Vector spaces are modules over fields; abelian groups are $\mathbb{Z}$-modules; $F[x]$-modules with operator $T$ are vector spaces with an operator. Submodules, quotients, homomorphisms, and direct sums parallel linear algebra with one crucial difference: submodules need not be free or complemented over rings. Torsion elements satisfy $ra = 0$ for some nonzero $r$; over $\mathbb{Z}$ these are finite-order elements.

Smith normal form on a presentation matrix classifies: $M$ finitely generated over PID $R$ with relations matrix $A$ gives $M \cong R^r \oplus \bigoplus_i R/(d_i)$ with nonzero $d_i$ dividing successively. Over $\mathbb{Z}$: finitely generated abelian groups are $\mathbb{Z}^r \times \mathbb{Z}/d_1 \times \cdots$ with $d_i \mid d_{i+1}$ invariant factor form, equivalently elementary divisors prime powers. Over $F[x]$: rational canonical form recovered, cyclic summands are companion blocks. One theorem, three subjects.

Invariants compute: rank $r$ from localization at the fraction field (tensor with $K$ kills torsion); torsion submodule canonical; determinantal divisors and Fitting ideals refine in families. Homomorphisms between cyclics are multiplications with divisibility obstructions; $\operatorname{Hom}$ computations feed Ext groups in homological algebra, where $\mathbb{Z}/n$ resolutions $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$ compute cohomology of groups and spaces.

Non-PID rings break decomposition: ideals needing many generators make modules indecomposable in wild ways — representation theory of quivers and algebras is the organized wilderness. Dedekind domains recover partial decomposition into prime ideal powers: fractional ideals factor uniquely, class groups measure failure of unique factorization for elements, algebraic number theory's central invariant. Modules over Dedekind domains are the bridge from this lesson to algebraic number theory sequences.

Localization clarifies the decomposition: inverting nonzero elements of $R$ turns modules into vector spaces over the fraction field, rank reading off free dimensions while torsion vanishes — structure invisible after localization is exactly torsion. Prime localizations $M_{\mathfrak{p}}$ similarly split torsion by primes for Dedekind domains. Fitting ideals $\operatorname{Fitt}_k(M)$ determinantal invariants detect rank drops and presentation sizes scheme-theoretically, connecting module classification to algebraic geometry where supports and multiplicities are geometric.

Homological algebra grows directly from presentations: free resolutions $ \cdots \to F_1 \to F_0 \to M \to 0$ compute $\operatorname{Ext}$ and $\operatorname{Tor}$ functors measuring homological complexity — projective dimension, global dimension zero characterizing fields and semisimple rings. Over PIDs resolutions stop at length one for torsion modules, global dimension one being the ring-theoretic signature of PID-ness in hereditary rings. Cellular complexes and persistence modules in topological data analysis are modules over $F[t]$ in the new applied dialect: barcodes are Smith normal form read as diagrams, a satisfying closing of the loop from abstract classification to data.

For practice, students should classify $\mathbb{Z}/12\mathbb{Z} \times \mathbb{Z}/18\mathbb{Z}$ into invariant factor form $\mathbb{Z}/6\mathbb{Z} \times \mathbb{Z}/36\mathbb{Z}$ and elementary divisor form with prime-power cyclics $\mathbb{Z}/2\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, $\mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/9\mathbb{Z}$, checking that total orders agree at $216$. They should decompose the abelian group $\mathbb{Z}^2 \times \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ and read off rank and torsion. Finally, they should compute $\operatorname{Hom}(\mathbb{Z}/6\mathbb{Z}, \mathbb{Z}/10\mathbb{Z})$ as a group and its order.

## Key ideas
- Modules over PID decompose: free plus cyclic torsion with divisibility invariants.
- Smith normal form on presentation matrices proves classification.
- $\mathbb{Z}$ gives abelian groups; $F[x]$ gives rational canonical form; one theorem.
- Rank from localization, torsion canonical, Fitting ideals refine invariants.
- Dedekind domains partially recover decomposition; class groups measure the failure.

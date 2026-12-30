# Homotopy Groups and Fibration Sequences

Homotopy groups $\pi_n(X)$ classify maps of $n$-spheres; fibrations yield long exact sequences connecting them — Hopf fibration $S^1 \rightarrow S^3 \rightarrow S^2$ computes $\pi_3(S^2) = \mathbb{Z}$. This lesson develops $\pi_n$: definitions, LES of fibration, Whitehead/Postnikov towers preview, stable homotopy glimpse.

$\pi_n(X, x_0) = [(S^n, *), (X, x_0)]$ based homotopy classes, group for $n \geq 1$ abelian $n \geq 2$ by cogroup structure. $\pi_1$ fundamental, $\pi_2$ covering related (universal cover $\pi_2$), $\pi_3(S^2) = \mathbb{Z}$ Hopf invariant generator Hopf map $\eta$. Freudenthal suspension gives stability: $\pi_{n+k}(S^n) \cong \pi_{n+k+1}(S^{n+1})$ in the stable range $k < n - 1$, and moreover $\pi_{n+1}(S^n) = \mathbb{Z}/2$ for $n \geq 3$.

Fibration $F \rightarrow E \rightarrow B$ homotopy lifting: long exact $\cdots \rightarrow \pi_{n+1}(B) \rightarrow \pi_n(F) \rightarrow \pi_n(E) \rightarrow \pi_n(B) \rightarrow \pi_{n-1}(F) \rightarrow \cdots$ connecting homomorphism. Hopf fibration complex structures gives $\pi_3(S^2) \cong \pi_3(S^3) = \mathbb{Z}$ from $\pi_2(S^1) = 0$ and $\pi_1(S^1) = \mathbb{Z}$ with vanishing boundary maps, giving also $\pi_2(S^2) = \mathbb{Z}$. Lens spaces quotients sphere finite cyclic actions fibers.

Postnikov towers decompose a space through stages $K(\pi_n, n)$ (Eilenberg-Mac Lane spaces) connected by fibrations that successively kill higher homotopy groups; Whitehead theorem weak homotopy equivalences between CW spaces are homotopy equivalences. Obstruction theory builds maps cell by cell obstructions cohomology — CW lesson next. Stable homotopy categories spectra, $\pi_n^s$ stable groups finite computations Serre spectral sequences graduate retelling.

Obstruction theory explains how homotopy groups control map construction: extending a map from a skeleton of a CW complex encounters obstructions in cohomology with coefficients in the relevant homotopy groups, so existence and uniqueness of extensions reduce to vanishing of classes in $H^{n+1}(X; \pi_n)$. Postnikov towers formalize this: lifts through tower stages are obstructed by $k$-invariants in cohomology of earlier stages with $K(\pi_n, n)$ coefficients, and Whitehead's certain exact sequence relates homotopy groups to homology via Hurewicz maps. Serre's spectral sequence computes homology of fibrations from base and fiber homology, and its mod-2 version with Steenrod squares detects nontrivial attaching maps invisible to ordinary homology. These mechanisms turn long exact sequences from bookkeeping tools into computation engines.

Stable homotopy theory suspends spaces and maps into spectra, where the Freudenthal isomorphism becomes equality in the stable category and stable groups $\pi_n^s$ are finitely computed in ranges by Adams spectral sequences. The J-homomorphism maps $\pi_n(SO)$ to stable stems $\pi_n^s$, linking vector bundle theory to homotopy of spheres, and the Hopf invariant one problem (Adams) shows only dimensions $1, 2, 4, 8$ admit Hopf invariant one maps from associativity of normed division algebras. Exotic spheres arise from boundary diffeomorphisms of disks detected by stable stems and Kervaire invariant problems, connecting homotopy groups to the manifold classification in the next lesson. Students should expect low-dimensional homotopy groups of spheres to be tables to consult, while the structural theorems — LES, Freudenthal, Whitehead, obstruction theory — are the permanent tools.

For practice, students should derive $\pi_2(S^2) = \mathbb{Z}$ degree of maps $S^2 \rightarrow S^2$ with $\pi_1 S^1 = \mathbb{Z}$ exactness Hopf LES (boundary iso). They should show $\pi_1$ abelian for $n \geq 2$ by interchange Eckmann-Hilton two operations on sphere wedges. Finally, they should compute $\pi_3(S^3) = \mathbb{Z}$ identity degree and show the Hopf invariant one map $\eta \in \pi_3(S^2)$ maps to a generator of $\pi_3(S^3)$ under suspension.

## Key ideas
- $\pi_n$ are based sphere map classes; abelian for $n \geq 2$.
- Fibrations give long exact homotopy sequences.
- Hopf fibration computes low homotopy of spheres.
- Freudenthal suspension stabilizes sphere homotopy.
- Postnikov towers and Whitehead theorem organize higher homotopy.

# Trees and Spanning Trees

Trees are connected acyclic graphs: minimally connected, maximally acyclic. Spanning trees skeletonize networks for algorithms from minimum spanning trees to electrical circuits. Kirchhoff's matrix-tree theorem counts them by determinants. This lesson develops tree characterizations, rooted trees, and spanning tree algorithms.

Equivalent characterizations interlock: connected with $n - 1$ edges; acyclic with $n - 1$ edges; unique path between any two vertices; minimally connected (any edge deletion disconnects); maximally acyclic (any addition creates a cycle). Every connected graph has a spanning tree; leaves number at least two in any tree with $n \geq 2$ by longest-path endpoints being leaves. Center, diameter, centroid are tree invariants with linear algorithms. Rooted ordered trees encode recursion: binary search trees, expression trees, tries; Catalan counts rooted ordered shapes — the bijection web from the counting lesson made concrete.

Minimum spanning trees are computed greedily: Kruskal sorts edges and adds non-cycle edges via union-find; Prim grows one vertex set by cheapest crossing edge — both correct by the cut property: the minimum-weight edge crossing any cut belongs to some MST, indeed every MST with unique weights. Matroid theory abstracts greedy optimality: independent sets with augmentation axioms, graphic matroids from graphs. Maximum spanning trees, minimum bottleneck, and MST sensitivity are variants.

Kirchhoff's theorem: number of spanning trees $\tau(G)$ equals any cofactor of the Laplacian $L = D - A$ — delete one row and column, take determinant. Complete graph: $\tau(K_n) = n^{n - 2}$, Cayley's formula, bijectively proved by Prüfer sequences: degree sequences encoded as words of length $n - 2$ over vertex labels. Random spanning trees via random walks (Aldous-Broder, Wilson's loop-erased method) connect trees to Markov chains and effective resistance in electrical networks: edge inclusion probabilities are effective resistances.

Tree automata and transductions process rooted trees syntactically: regular tree languages recognized by finite tree automata, decidable emptiness, the theory behind XML schema validation and static analysis of program syntax. Treewidth measures decomposability: graphs of bounded treewidth admit linear fixed-parameter algorithms for NP-hard problems — Hamiltonian cycle, coloring, domination — by dynamic programming over tree decompositions, Courcelle's theorem stating MSO expressible properties are linear there. Planar graphs have treewidth $O(\sqrt{n})$, the separator structure behind subexponential planar algorithms.

Kirchhoff's theorem inverts beautifully: effective resistances, transfer currents, and Wilson's algorithm generate uniform spanning trees by loop-erased random walks, the uniform spanning tree on grids converging to SLE curves in scaling limits — Schramm-Loewner evolution connecting combinatorics to conformal probability. Minimum spanning trees in Euclidean point sets approximate traveling salesman tours within factors, Christofides' algorithm using MST parity corrections for $3/2$ approximation. Trees are where discrete mathematics meets continuous limits most famously.

Steiner trees extend spanning questions to optional relay vertices, NP-hard in general with logarithmic approximations; prize-collecting variants optimize profit-weighted connections in network design. The tree polytope and matroid intersection algorithms settle polynomial cases through LP duality, cut-covering formulations rounding to approximations.

Dynamic tree algorithms maintain spanning forests under edge insertions and deletions in polylogarithmic time, link-cut trees being the standard data structure behind online network algorithms and incremental connectivity at scale.

Minimum bottleneck spanning trees minimize the largest edge explicitly, and degree-constrained spanning trees model network design with hub capacities, both solvable by matroid intersection methods in polynomial time.

For practice, students should prove the five tree characterizations equivalent in a cycle of implications, choosing the shortest path through implications. They should run Kruskal on a given weighted 6-vertex graph, showing union-find merges, and verify the cut property on one cut. Finally, they should compute $\tau(K_4) = 16$ by Kirchhoff's cofactor and by Cayley $4^{2}$, and construct the Prüfer sequence for a given labeled tree encoding its degrees.

## Key ideas
- Tree equivalences: connected plus $n-1$ edges, acyclic plus $n-1$, unique paths.
- Every connected graph spans a tree; leaves, centers, diameters are computable invariants.
- Kruskal and Prim are correct by the cut property; matroids abstract greedy.
- Kirchhoff: spanning tree count is a Laplacian cofactor; Cayley $n^{n-2}$ via Prüfer words.
- Random walks generate random spanning trees; effective resistance ties trees to circuits.

# Graph Theory Basics

Graphs model pairwise relations: vertices and edges. Degrees, paths, connectivity, bipartite sets, Euler trails, and coloring form the elementary theory with algorithms attached. This lesson develops graphs, their invariants, and classical characterizations.

A simple graph $G = (V, E)$ has undirected edges; degree $d(v)$ counts incident edges; handshaking $\sum_v d(v) = 2|E|$. Walks, trails (no repeated edges), paths (no repeated vertices); connectivity via paths; components partition $V$. Cycles and trees — connected acyclic graphs, $n - 1$ edges on $n$ vertices, unique paths — next lesson. Bipartite graphs split vertices into two independent sets with edges only across: characterization is even cycles only, equivalently no odd cycles, equivalently 2-colorable. König's theorem equates maximum matching and minimum vertex cover sizes in bipartite graphs.

Eulerian trails use every edge exactly once: characterization is connected (on edges) with zero or two odd-degree vertices for open and closed trails respectively — bridges of Königsberg resolved by degree counting. Hamiltonian cycles use every vertex exactly once: NP-complete in general, Dirac's and Ore's degree conditions give sufficient criteria, TSP optimization sits here. Coloring assigns adjacent vertices different colors: chromatic number $\chi(G)$; greedy gives $\Delta + 1$ upper bound (Brooks sharpens except cliques and odd cycles); planar graphs need at most four by the four-color theorem; list coloring and edge coloring (Vizing) refine further.

Planarity: Kuratowski — nonplanar exactly when containing subdivision of $K_5$ or $K_{3,3}$; Euler characteristic $V - E + F = 2$ for planar embeddings; bipartite planar has girth at least four, bounding edges $E \leq 2V - 4$. Graph matrices: adjacency spectra, Laplacian $L = D - A$ whose eigenvalues count components (zero multiplicity) and bound expansion — spectral graph theory feeding expander codes and Markov chain mixing from the probability module.

Extremal graph theory asks maximal edges under forbidden configurations: Turán's theorem bounds edges in $K_{r+1}$-free graphs by complete $r$-partite balanced structures, Mantel's triangle-free bound $\lfloor n^2 / 4 \rfloor$ the case $r = 2$. Stability versions describe near-extremal graphs, supersaturation counts forbidden copies, removal lemmas say few edges change destroys all copies — regularity methods (Szemerédi) find structure in arbitrary dense graphs by approximating with unions of cliques, the density Hales-Jewett and arithmetic progressions applications running through it.

Algebraic graph theory spectralizes: adjacency eigenvalues, expanders with spectral gaps powering error-correcting codes and derandomization, Ramanujan graphs at the Alon-Boppana bound. Quasirandom graphs look random in every dense statistic while being deterministic constructions. Graph limits — graphons — extend density theory to infinite graphs, continuum limits of networks in statistical physics. Algorithmic graph theory runs the other direction into practice: BFS and DFS trees, shortest paths with Dijkstra and Bellman-Ford, max-flow min-cut duality, bipartite matching by Hopcroft-Karp, planarity linear-time tests. This lesson's invariants are the vocabulary those algorithms' proofs speak.

Network flows close the loop from invariants to algorithms: max-flow min-cut equates augmenting path algorithms with cut certificates, circulation formulations model bipartite matching and transportation, Gomory-Hu trees encode all-pairs minimum cuts in one tree structure. These are this lesson's graphs put to work at scale.

Spectral and extremal methods meet in expander mixing lemmas bounding edge counts between sets by eigenvalue gaps, quasirandomness from spectral data alone. Graph theory's modern unity — structure, spectrum, and algorithm — is visible already in these elementary invariants, and every invariant in this lesson has a named algorithm computing it.

For practice, students should prove a connected graph is bipartite iff every cycle is even, by 2-coloring BFS layers. They should determine whether the Petersen graph has a Hamiltonian cycle and justify via counting or known non-Hamiltonicity of Petersen — it is hypohamiltonian: removing any vertex leaves Hamiltonian graph, itself none. Finally, they should prove $E \leq 3V - 6$ for simple planar graphs via Euler characteristic and minimum face degree three.

## Key ideas
- Degrees sum to $2|E|$; connectivity by paths; components partition vertices.
- Bipartite iff no odd cycle; König equates matching and cover in bipartite graphs.
- Euler trails characterized by odd-degree count; Hamiltonian problems NP-complete with Dirac-Ore sufficient conditions.
- Chromatic number: greedy $\Delta + 1$, Brooks, four-color for planar.
- Kuratowski obstruction and Euler characteristic bound planar edge counts; Laplacian spectra count components.

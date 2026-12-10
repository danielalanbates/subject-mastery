# Trees

In our previous lesson, we explored Euler tours and Hamiltonian cycles, which involved traveling through graphs along closed loops. Today, we turn our attention to graphs with no loops at all. Imagine designing a fiber-optic network connecting five cities. You want every city to communicate with every other city, but optical cable is expensive. You want the fewest possible cables without leaving any city isolated. If you use too few cables, at least one city is left out. If you create a closed loop of cables, you have redundant infrastructure that could be cut without breaking connectivity. A graph that is connected and contains no cycles is called a tree.

Trees are minimally connected graphs. Because a tree contains no cycles, there is exactly one unique path between any two vertices. If you remove even a single edge, that edge was the sole bridge between two parts of the graph, so the graph instantly breaks into two disconnected pieces. Conversely, if you add a single new edge between any two existing vertices in a tree, you immediately create a cycle, because those two vertices were already connected by their original path.

A fundamental property of trees is the relationship between the number of vertices and the number of edges. If a tree has n vertices, it must have precisely n minus one edges. We can see why by building a tree step by step. Start with one vertex and zero edges. To attach a second vertex without creating a cycle, we must add exactly one edge. To attach a third vertex, we must add another single edge. Every time we add a vertex, we add exactly one edge. To connect n vertices, we repeat this process until we have added n minus one edges. For example, a tree with eight vertices always contains eight minus one, or seven, edges.

What if a graph has no cycles, but is disconnected? Such a graph is called a forest. A forest is a collection of disjoint trees, where each connected component is a tree. If a forest has n vertices divided into k connected components, it has n minus k edges. Consider a forest with ten vertices split into two trees. If the first tree has four vertices and three edges, and the second has six vertices and five edges, the forest has ten vertices and eight edges. Ten minus two components equals eight edges.

Often, we designate one specific vertex in a tree to act as the main starting point, called the root. A tree with a root is called a rooted tree, establishing a clear hierarchy. We use family terms to describe these relationships. The root sits at the top. If an edge connects a vertex to another vertex further from the root, the upper vertex is the parent and the lower vertex is the child. Vertices with the same parent are siblings. In a rooted tree, a leaf is any vertex that has no children. In an unrooted tree with at least two vertices, a leaf is a vertex of degree one.

Consider an organization chart for a small company with seven people. The Chief Executive Officer sits at the root. The Chief Executive has two direct reports, the director of operations and the director of technology. These two directors are children of the root and siblings to each other. If the director of operations manages three supervisors and the director of technology manages one chief architect, those four employees have no reports, making them leaves. The total number of people is seven: one Chief Executive, two directors, and four leaves. As our formula predicts, a tree with seven vertices has six reporting lines, which are its six edges.

When facing a complex graph with cycles, we can extract a tree by removing edges from cycles until no cycles remain, while keeping every vertex connected. The result is a spanning tree. A spanning tree is a subgraph containing every vertex of the original graph with the minimum number of edges needed for connectivity. Network protocols use spanning trees to disable redundant links temporarily, preventing data from looping indefinitely while keeping all devices reachable.

In our next lesson, we will explore planar graphs—graphs that can be embedded in a plane without any edges intersecting.

## Key ideas

- A tree is a connected graph containing no cycles, which means it has a unique path between any two vertices and removing any edge disconnects it.
- A graph with no cycles that is disconnected is called a forest, consisting of disjoint trees with n vertices, k components, and n minus k edges.
- Every tree with n vertices contains exactly n minus one edges.
- In an unrooted tree with at least two vertices, a leaf has a degree of one, whereas in a rooted tree, a leaf is defined as any vertex with no children.
- A spanning tree is a subgraph that connects all vertices of a graph using the minimum possible number of edges without forming any cycles.

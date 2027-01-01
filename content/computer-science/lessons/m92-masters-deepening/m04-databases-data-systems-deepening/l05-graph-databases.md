# Graph Databases and Query Languages

Graph databases store vertices and edges natively so traversals follow relationships without expensive joins, serving recommendation, fraud, and network problems where connectivity dominates query shape. This lesson develops adjacency storage layouts optimizing neighbor iteration, property graph query languages match traversing patterns from Cypher to SQL property graph extensions, and indexing strategies covering label, property, and full text access. Students finish by explaining why relational joins degrade over deep traversals while adjacency walks stay constant per hop, and which workloads should never migrate to graphs.

Native graph stores lay out adjacency lists per vertex on disk or in memory, making neighbor retrieval a pointer chase with cost proportional to visited edges rather than table sizes. Index free adjacency means startup cost at any vertex is constant, hops scale with result paths instead of intermediate join explosions. Property graphs attach key value attributes to vertices and edges, queried through pattern matching languages that bind variables to structures. Traversal query optimization remains harder than relational planning because selectivity of patterns compounds with path length and branching factor unpredictably.

Query languages evolved toward declarative pattern matching. Cypher MATCH clauses bind graph patterns with WHERE filters and RETURN projections, compiled to traversal operators ordered by estimated selectivity. Gremlin's imperative traversal machine composes steps procedurally, trading declarative optimization for expressive control. SQL PGQ and GQL efforts standardize property graph queries inside relational ecosystems, converging the models after decades of separate evolution. Graph analytics algorithms including community detection and PageRank run batch traversals over the same adjacency structures with superstep synchronization models. Workload fit decides model: traversal heavy queries with deep hops favor native graphs, while set oriented reporting favors relational engines.

Indexing in graph stores layers several mechanisms. Label indexes find starting vertices by type, property indexes accelerate attribute predicates into candidate sets, and full text indexes search descriptions attached to elements. Native storage then clusters adjacency physically near vertices for locality, at costs in write amplification when edges update hot vertices. Distributed graph stores partition vertices across machines with edge cuts minimizing cross partition traversals, queries degrading when traversal frontiers explode across partitions. Consistency models mirror key value practice scaled by partition boundaries.

Graph query optimization struggles with selectivity estimates that compound unpredictably across path length and fanout, so production systems profile traversal cardinalities at runtime and adapt execution order. Cost based planners for graph patterns borrow relational statistics yet face exponential pattern spaces that relational joins never enumerate. Worst case optimal join ideas from relational theory extend to cyclic graph patterns, bounding intermediate results by output size in favorable cases. Cache locality for hot subgraphs further separates latency profiles, with in memory graph engines serving interactive traversals that disk based stores cannot sustain interactively.

Students should explain adjacency storage making neighbor retrieval proportional to edges visited. Students should trace pattern matching compilation from declarative MATCH clauses to traversal operators. Students should contrast index free adjacency against relational join explosion over deep hops. Students should describe distributed partitioning minimizing cross machine traversals in graph stores.

Students should check that hop cost stays constant per edge regardless of graph size. Students should verify that label indexes seed traversals efficiently. Students should confirm that property predicates prune traversal frontiers measurably. Students should recheck community detection convergence on stored adjacency. Students should examine partition cuts against traversal communication volumes. Students should test whether pattern selectivity compounds across path lengths. Students should sanity check traversal latencies against relational join equivalents.

Students should apply these mechanisms to a fraud ring detection redesign. They should separate traversal shaped queries from reporting workloads in store selection. They should verify predictions against traversal benchmarks and migration costs. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram adjacency storage for a small property graph. They should calculate edges visited for a stated traversal pattern. Finally, they should explain why deep hops favor native graph storage.


## Key ideas

- Adjacency lists make hops cost per edge visited.
- Declarative patterns compile into traversal operators.
- Label and property indexes seed the traversals.
- Partition cuts tax distributed graph traversals heavily.
- Traversal shape, not data volume, decides store fit.

# Graph Coloring

A registrar must schedule five exams: Biology, Chemistry, Drama, French and Music. Some students take two of them, so certain pairs cannot share a session. Biology clashes with Chemistry, with Drama and with Music. Chemistry also clashes with Drama. Drama also clashes with French, and French with Music. No other pairs clash. What is the smallest number of sessions that works? Answering it takes two arguments.

Make each exam a vertex and join two exams when they clash. A coloring gives each vertex a color, here a session, so that no edge joins two vertices of the same color. The chromatic number of a graph is the smallest number of colors that allows this. Pinning it down takes a coloring with some number of colors and a proof that fewer cannot work.

The lower bound often comes from a small piece of the graph. Three vertices all joined to each other, a triangle, need three different colors, since each clashes with the other two. Biology, Chemistry and Drama form a triangle, so the registrar needs at least three sessions.

For the upper bound, a simple method is greedy coloring. Put the vertices in some order and number the colors one, two, three and so on. Go through the vertices in order, and give each the lowest-numbered color not already used by any of its colored neighbours.

Here is the worked case. Step one: Biology comes first and gets color one. Step two: Chemistry clashes with Biology, so color one is taken and Chemistry gets color two. Step three: Drama clashes with Biology and Chemistry, which hold colors one and two, so Drama gets color three. Step four: French clashes only with Drama among the colored exams, so color one is free, and French gets it. Step five: Music clashes with Biology and French, both color one, so Music gets color two. Step six: check all six clashes; each one joins two different colors. Three sessions work, the triangle shows three are needed, and so the chromatic number is three.

Greedy coloring always comes with a guarantee. When a vertex is reached, at most all of its neighbours are already colored, so if no vertex has more than d neighbours, at most d colors are blocked and one of the first d plus one colors is free. Greedy coloring never needs more than one more color than the largest degree.

The usual mistake is to believe that greedy coloring finds the chromatic number. Its result depends on the order. Take four exams in a chain, where the first clashes with the second, the second with the third, and the third with the fourth. Two colors are enough, alternating along the chain. But color them in the order first, fourth, second, third. The first and fourth both get color one. The second, next to the first, gets two. The third is next to the second, holding two, and the fourth, holding one, so it needs color three.

A graph that can be colored with two colors is called bipartite: its vertices split into two groups with every edge running between the groups. There is a clean test. A graph is bipartite exactly when it has no cycle of odd length. Walking around an odd cycle, the colors would have to alternate one, two, one, two, and an odd number of steps brings you back to a vertex needing the opposite color from the one it has. Conversely, with no odd cycles, color each vertex by whether its distance from a starting vertex is even or odd, the layers of breadth-first search from the lesson on paths. If two neighbours got the same parity, their two shortest paths back to the start, plus the edge between them, would form a closed walk of odd length, which always contains an odd cycle. Trees have no cycles at all, so every tree is bipartite.

Your turn. Five committees sit in a ring, each clashing with its two neighbours in the ring and with no one else. How many meeting slots are needed? What if there are six committees in the ring? Answer before going on.

Five committees in a ring form a cycle of odd length, so two slots fail and three are needed. Six form an even cycle, and alternating two slots around the ring works.

Coloring began with maps. In 1852 Francis Guthrie, coloring the counties of England, asked whether four colors always suffice when neighbouring regions must differ. Make each region a vertex and join regions that share a border, and the map becomes a planar graph. Alfred Kempe published a proof in 1879, and in 1890 Percy Heawood found a flaw in it, and showed that five colors always suffice. The four color theorem was finally proved in 1976 by Kenneth Appel and Wolfgang Haken, with a computer checking well over a thousand configurations, the first major proof to depend on a computer. In 2005 Georges Gonthier had the whole proof verified by proof-checking software.

Six colors are much easier, thanks to the planar graphs lesson. A simple planar graph has at most three times its vertices, minus six, edges, so its degrees add to less than six times the number of vertices, and some vertex has degree five or less. Remove that vertex, color the rest the same way, then put it back. Its five or fewer neighbours leave a sixth color free.

You can now find a chromatic number by matching a coloring with a lower bound, run greedy coloring, and test whether a graph is bipartite by looking for odd cycles.

## Key ideas

- The chromatic number is the fewest colors that give adjacent vertices different colors, found by exhibiting a coloring and proving fewer impossible.
- A triangle forces three colors, so the five exams with Biology, Chemistry and Drama all clashing need exactly three sessions.
- Greedy coloring never uses more than one color more than the largest degree, but its result depends on the order of the vertices.
- A graph can be colored with two colors exactly when it has no odd cycle, so a ring of five needs three colors and a ring of six needs two.
- Appel and Haken proved the four color theorem for planar maps in 1976 with computer help, while six colors follow quickly from Euler's formula.

# Graphs

In 1956 Edsger Dijkstra, then a young programmer at the Mathematical Centre in Amsterdam, needed a problem that would show off a new computer to people who knew nothing about computers. He chose finding the shortest route between two cities on a road map of the Netherlands. By his own later account, he worked out the method in about twenty minutes, without pencil or paper, while sitting at a café terrace in Amsterdam during a shopping trip with his fiancée. He published it in 1959 in a paper of about three pages. How does a computer represent a road map, or any web of connections, and how does it find the best way through?

The structure is called a graph. A graph is a set of nodes, sometimes called vertices, joined by edges, each edge connecting two nodes. Towns and roads fit, but so do people and friendships, web pages and links, and airports and flights. Edges can be undirected, working both ways like a friendship or a two-way street, or directed, like following someone online or a one-way street. They can also carry weights, numbers such as distances or minutes. A tree from the last lesson is a special graph with a root and no loops; a general graph has no root and may have many routes, and cycles, between the same two nodes. Programs usually store a graph by giving each node a list of its neighbors.

There are two basic ways to explore a graph. Breadth-first search goes level by level: visit the starting node, then every neighbor of it, then every unvisited neighbor of those, and so on. It keeps the nodes waiting to be visited in a queue, from the lesson on stacks and queues, so they are handled in the order they were found, and it reaches every node by a route with the fewest edges. Depth-first search goes path by path: follow one route as far as it leads, then back up to the most recent node with an unexplored neighbor and try that. It keeps its place with a stack, or with recursion. Both mark each node as visited, or a cycle would send them round forever.

Here is the worked case, on five made-up towns: Pike, Quarry, Rook, Sable and Tarn. Two-way roads join them, with driving times: Pike to Quarry ten minutes, Pike to Rook three, Rook to Quarry four, Quarry to Tarn two, Rook to Sable eight, and Sable to Tarn one. We want the best way from Pike to Tarn.

Step one: search breadth-first from Pike. The first level is Quarry and Rook. The second level is Tarn, reached from Quarry, and Sable, reached from Rook. So the route with the fewest roads is Pike, Quarry, Tarn: two roads, taking twelve minutes.

Step two: now find the fastest route, the way Dijkstra did. Give Pike a time of zero and every other town an unknown time, as if infinitely far. Repeatedly settle the unsettled town with the smallest known time, and check whether going through it improves any neighbor's time. Settling Pike gives Quarry ten and Rook three.

Step three: settle Rook, at three minutes. Through Rook, Quarry takes three plus four, seven, better than ten, so Quarry becomes seven. Sable becomes three plus eight, eleven.

Step four: settle Quarry, at seven. Through Quarry, Tarn takes seven plus two, nine.

Step five: settle Tarn, at nine. Through Tarn, Sable takes nine plus one, ten, better than eleven. Then Sable is settled at ten, and every town is done. The fastest route to Tarn is Pike, Rook, Quarry, Tarn: three roads, nine minutes.

Why is it safe to settle the closest town for good? Every other route to it would have to pass through some town that is already at least as far away, and with no negative times on any road, the rest of such a route could only add more. That is also why the method fails if an edge can have a negative weight, a case other algorithms handle.

Now a check. A storm floods the road between Quarry and Tarn. What is the fastest route from Pike to Tarn now, and how long does it take? Answer before going on.

Tarn can now be reached only through Sable. The best way to Sable is Pike to Rook to Sable, eleven minutes, and one more minute reaches Tarn: Pike, Rook, Sable, Tarn, twelve minutes. The detour through Quarry and back to Rook would take twenty-three.

That example corrects the usual mistake: assuming the route with the fewest edges is the shortest one. Breadth-first search answers how many hops, which is exactly right for questions such as how many introductions separate two people in a social network. Once edges have different weights, fewest roads and least time part company, as the twelve-minute two-road route and the nine-minute three-road route showed. Weighted questions need a method like Dijkstra's.

Graphs turn up wherever things connect: friend suggestions, delivery routes, web links, the spread of a virus through contacts, and the network routers of a later module. Not every graph question is easy, though. Finding the shortest route that visits every town once and returns home has no known fast method, and the next module asks why.

You can now model a network as nodes and weighted or directed edges, explore it level by level or path by path, and trace Dijkstra's method to find the fastest route.

## Key ideas

- A graph is a set of nodes joined by edges, which may be directed or undirected and may carry weights such as minutes.
- Breadth-first search explores level by level using a queue and finds routes with the fewest edges, while depth-first search follows one path at a time using a stack.
- Both searches must mark visited nodes, because cycles would otherwise send them round forever.
- Dijkstra's method, devised in 1956 and published in 1959, repeatedly settles the unsettled node with the smallest known time and updates its neighbors.
- In the five-town example the fewest-roads route to Tarn takes twelve minutes, but the fastest route, through Rook and Quarry, takes nine.
- The fewest edges and the least total weight are different questions, and Dijkstra's method requires that no edge have a negative weight.

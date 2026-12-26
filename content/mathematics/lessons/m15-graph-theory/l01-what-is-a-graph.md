# What Is a Graph

Seven members of a chess club each claim that this season they played exactly three of the other members. Someone has miscounted, and you can be sure of it without seeing a single game record. The reason is a counting fact about networks.

A graph is a collection of objects, called vertices, together with connections, called edges, where each edge joins two vertices. One of them is called a vertex. The chess club becomes a graph when each member is a vertex and each pair who played each other is an edge. Two vertices joined by an edge are called adjacent. Nothing else is recorded: not where the vertices sit, not how long an edge is. That stripping away lets one theory describe very different things.

Three standard models show the range. In a friendship network the vertices are people, and an edge means two people are friends. In a road network the vertices are intersections, and the edges are the stretches of road between them. On the web the vertices are pages, and an edge is a link. Friendship goes both ways, so its edges have no direction, and the result is called an undirected graph. A link goes from one page to another, and the second page need not link back, so each edge is an arrow with a start and an end. That is a directed graph. A road network with one-way streets is directed too, with a two-way street recorded as two arrows, one each way.

In this course a graph is undirected and simple unless we say otherwise: no edge joins a vertex to itself, and no two edges join the same pair. Some books allow loops and repeated edges and call the result a multigraph. We will need repeated edges once, for the bridges of Königsberg in the lesson on Euler tours.

The degree of a vertex is the number of edges that touch it. In a friendship network, your degree is your number of friends. In a directed graph each vertex has two counts: its in-degree, the number of arrows arriving, and its out-degree, the number leaving. Every arrow has one start and one end, so the out-degrees add up to the number of arrows, and so do the in-degrees.

Now the counting fact, called the handshaking lemma: in any graph, the degrees of all the vertices add up to twice the number of edges. The reason is a change of viewpoint. Adding up degrees means visiting each vertex and counting the edge ends that touch it. Every edge has exactly two ends, and each end is counted once, at its own vertex. So every edge is counted exactly twice. At a party, the guests' counts of hands shaken add up to twice the number of handshakes.

Here is a worked case. Five friends are Bea, Cal, Dev, Eli and Fay. Bea is friends with Cal, Dev and Eli. Cal is also friends with Dev, and Dev is also friends with Fay. No other pairs are friends. Step one: find each degree. Bea has three friends. Cal has two, Bea and Dev. Dev has three, Bea, Cal and Fay. Eli has one, and so does Fay. Step two: add them. Three plus two plus three plus one plus one is ten. Step three: apply the lemma. Ten is twice the number of edges, so there are five friendships. Step four: check by listing them: Bea with Cal, Bea with Dev, Bea with Eli, Cal with Dev, and Dev with Fay. That is five.

A consequence follows at once. The degree sum is even, since it is twice something. The even degrees add up to an even number, so the odd degrees must add up to an even number too, and a sum of odd numbers is even only when there is an even count of them. So every graph has an even number of vertices of odd degree. Call this the odd-degree test. Among the five friends, Bea, Dev, Eli and Fay have odd degree: four vertices, an even count.

Now the chess club. Seven members of degree three would give a degree sum of seven times three, which is twenty-one. Twenty-one is odd, yet the sum must be twice the number of games. So no such season exists. Notice what the argument never needed: names, dates, or a drawing.

The usual mistake is to treat a drawing as the graph. Two drawings can look nothing alike, one a neat pentagon and the other a tangle of crossing lines, and still be the same graph, because the same vertices are joined in the same pairs. A place where two lines cross in a drawing is not a vertex, and the length of a line means nothing. To decide whether two graphs are the same, compare the lists of who is joined to whom.

Your turn. A graph has six vertices with degrees four, three, three, two, two and two. How many edges does it have, and does it pass the odd-degree test? Answer before going on.

The degrees add to sixteen, so there are eight edges. Exactly two vertices have odd degree, the two threes, and two is an even count, so the test is passed. Such a graph does exist, though passing the test does not always guarantee one.

You can now turn a situation into vertices and edges, decide whether direction matters, find degrees, and use the handshaking lemma to count edges or to prove that a claimed network cannot exist.

## Key ideas

- A graph is a collection of vertices with edges joining pairs of them, and it records only which pairs are joined, not positions or lengths.
- Friendships give an undirected graph, while web links and one-way streets give a directed graph, in which each vertex has an in-degree and an out-degree.
- The handshaking lemma says the degrees add up to twice the number of edges, because every edge has two ends and each end is counted once.
- Every graph has an even number of vertices of odd degree, so seven people cannot each be joined to exactly three others.
- A graph whose degrees are four, three, three, two, two and two has eight edges.

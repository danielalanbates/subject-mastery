# What Is a Graph

Think about how you might describe a social network, a city subway system, or the hyperlinked pages of the internet. You could draw precise geographical maps or write endless lists of physical details. But if you strip away physical distances, spatial coordinates, and visual layouts, a bare relational structure remains. In mathematics, this network of pure connection is called a graph. Having spent time counting complex combinations and using inclusion-exclusion to untangle overlapping sets, we now pivot to studying how objects connect to one another.

A graph consists of two fundamental sets of ingredients: vertices and edges. A vertex—plural vertices—is an individual point representing an object, whether that object is a person, an intersection, a computer server, or a web page. An edge is a connection between a pair of vertices, representing a relationship between them. When two vertices are joined by an edge, we say they are adjacent to each other, and we say the edge is incident to both of those vertices.

Notice that the physical position of a vertex does not matter in graph theory. What matters is solely which vertices are connected to which. In basic graph theory, we often study what are called simple graphs. In a simple graph, at most one edge connects any pair of vertices, and no edge connects a vertex to itself. If a graph allows multiple edges between the same two vertices or allows self-loops—where an edge starts and ends at the exact same vertex—we call it a multigraph or pseudograph. Unless stated otherwise, mathematicians usually default to simple graphs.

Not all relationships in the real world work in both directions, so graph theory distinguishes between two major structural types. In a standard friendship network, connection is mutual. If person X is friends with person Y, then person Y is friends with person X. We model this as an undirected graph, where edges represent simple two-way connections. But consider a social platform where user X can follow user Y without user Y following user X back, or a city road system filled with one-way streets. To represent asymmetric relationships, we use a directed graph, often shortened to digraph. In a directed graph, every edge has a specific direction, pointing from an origin vertex to a target vertex.

In an undirected graph, one of the most informative measurements you can calculate at any point is the degree of a vertex. The degree of a vertex is simply the number of edges attached to it. If a city hub has five highways leading directly out to neighboring towns, that city vertex has a degree of five. In a directed graph, we split this concept into two distinct counts: the in-degree, which counts edges pointing into the vertex, and the out-degree, which counts edges pointing outward from it.

Counting these degrees reveals a fundamental truth about graph structures known as the handshaking lemma. Imagine a gathering of people where some participants shake hands with each other. Each handshake involves exactly two people. If every person counts how many hands they personally shook and you add all those individual counts together, what is the sum? Because every single handshake contributes one count to two different people, the total sum of all individual counts must equal exactly twice the total number of handshakes.

In formal graph theory, the handshaking lemma states that the sum of the degrees of all vertices in an undirected graph equals two times the total number of edges. Let us test this property with a concrete example. Suppose we have a network of four computer servers: server X, server Y, server Z, and server W.

Server X connects to servers Y and Z, so its degree is two. Server Y connects to servers X, Z, and W, giving it a degree of three. Server Z connects to servers X and Y, giving it a degree of two. Server W connects only to server Y, so its degree is one.

To check the handshaking lemma, we first sum the degrees of all four vertices: two plus three plus two plus one, which equals eight. According to the handshaking lemma, eight must equal twice the number of edges in our network. Dividing eight by two gives four edges. If we list the distinct connecting links—the edge between X and Y, the edge between X and Z, the edge between Y and Z, and the edge between Y and W—we find exactly four edges. The relationship holds perfectly.

An immediate mathematical consequence of this lemma is that any undirected graph must contain an even number of vertices with odd degrees. In our server example, server Y has a degree of three and server W has a degree of one. That gives us two vertices with odd degrees, and two is an even number. Whether you are analyzing road traffic, electrical grids, or online friendship webs, these foundational concepts allow you to transform complex real-world structures into clear mathematical models. Now that we understand what a graph is and how its connections are counted, we are ready to build on these foundations.

## Key ideas

- A graph is a mathematical structure made of vertices, which represent objects, and edges, which represent connections between those objects.
- In an undirected graph, edges represent symmetric two-way relationships, whereas in a directed graph, edges have a direction pointing from one vertex to another.
- The degree of a vertex in an undirected graph is the number of edges attached to it, split into in-degree and out-degree for directed graphs.
- The handshaking lemma states that the sum of the degrees of all vertices in an undirected graph equals twice the number of edges.
- As a consequence of the handshaking lemma, every undirected graph must have an even number of vertices with odd degrees.

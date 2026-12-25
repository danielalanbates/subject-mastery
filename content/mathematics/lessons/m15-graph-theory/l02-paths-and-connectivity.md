# Paths and Connectivity

Paul Erdős, the Hungarian mathematician who died in 1996, wrote about 1,500 papers with more than five hundred coauthors. Mathematicians measure their distance from him, half as a joke. His coauthors have Erdős number one. People who wrote with one of them, but never with him, have Erdős number two, and so on outward. Someone who cannot be linked to him through any chain of coauthors has no finite Erdős number at all. Behind the joke sit the ideas of this lesson: routes through a graph, the length of the shortest route, and what it means for a graph to fall into separate pieces.

Take the collaboration graph, whose vertices are mathematicians and whose edges join two people who have written a paper together. A walk is a sequence of vertices in which each one is adjacent to the next. Its length is the number of edges it uses, counting repeats. A walk may revisit people as often as it likes. A path is a walk that never repeats a vertex. A cycle is a walk of length at least three that returns to its start and repeats no other vertex.

Here is the first fact worth proving: whenever there is a walk from one vertex to another, there is a path between them. Suppose a walk visits some vertex twice. Cut out everything between the two visits, and what remains is still a walk with the same ends, only shorter. Repeat until no vertex repeats. The process must stop, because the walk gets shorter every time. So a shortest route is always a path, and we lose nothing by thinking about paths alone.

A graph is connected if every vertex can be reached from every other by a walk. When it cannot, the graph splits into connected components: largest pieces inside which everyone can reach everyone. The reason the pieces never overlap comes from the lesson on equivalence relations. The relation "can be reached by a walk from" is reflexive, since a walk of length zero stays put. It is symmetric, since a walk can be reversed. It is transitive, since two walks can be joined end to end. So it is an equivalence relation, and its classes, the components, partition the vertices.

The distance between two vertices is the length of a shortest path between them. An Erdős number is exactly a distance in the collaboration graph, and a person in a different component from Erdős has no finite distance to him. To find distances from one starting vertex to all others, there is a method called breadth-first search. It works like news spreading in rounds. In round zero, only the starting vertex knows. In each round, everyone who learned the news in the previous round tells all their neighbours who have not yet heard, and each newly told vertex is marked with the round number. The search stops when a round tells nobody new.

Why is the round number the distance? A vertex at distance three has a neighbour at distance two on any shortest path to it. That neighbour is told in round two, so the vertex hears no later than round three. It cannot hear earlier, because hearing in round two would mean a path of length two. Each round reaches exactly the next layer outward.

Here is a worked case. Paul wrote papers with Rosa and with Sam. Rosa also wrote with Tia. Sam also wrote with Uma. Tia and Uma wrote together, and Uma also wrote with Vic. Separately, Wen and Xan wrote one paper together and with nobody else. Step one, round zero: Paul is marked zero. Step two, round one: Paul tells Rosa and Sam, who get distance one. Step three, round two: Rosa tells Tia, and Sam tells Uma, so both get distance two. Step four, round three: Tia's neighbours are already marked, and Uma tells Vic, who gets distance three. Step five, round four: Vic has no unmarked neighbour, so the search stops. Step six: Wen and Xan were never reached, so they form a second component, at no finite distance from Paul.

Check the trap. The route from Paul through Rosa, Tia and Uma to Vic has length four. Breadth-first search never reports it, because Vic is first reached through Sam and Uma in three steps. Those two routes together also give a cycle: Paul, Rosa, Tia, Uma, Sam, and back to Paul, a cycle of length five.

The usual mistake is to think that a connected graph must have every pair of vertices adjacent. That is a different and much stronger property, called complete. Our main component is connected, yet Paul and Vic never wrote together; they are linked by a path of three edges. Connected means reachable, not directly joined.

Disconnection is information. In a computer network, two components are two groups of machines that cannot exchange a single message. In a contact network, an infection cannot cross from one component to another.

Your turn. Remove the paper by Uma and Vic from the graph. How many connected components are there now, and what is Vic's distance from Paul? Answer before going on.

There are three components: the group of Paul, Rosa, Sam, Tia and Uma; Vic alone; and the pair Wen and Xan. Vic is now at no finite distance from Paul, since that one edge was his only link.

You can now tell walks, paths and cycles apart, find components, and run breadth-first search to read off every distance from a starting vertex.

## Key ideas

- A walk may repeat vertices, a path repeats none, and a cycle returns to its start after at least three edges without repeating any other vertex.
- Any walk between two vertices can be shortened to a path by cutting out the loop between repeated visits, so shortest routes are paths.
- Reachability is reflexive, symmetric and transitive, so the connected components are its equivalence classes and partition the vertices.
- Breadth-first search marks vertices in rounds, and the round in which a vertex is first reached equals its distance from the start.
- Connected means every vertex can reach every other, not that every pair is adjacent, which is the stronger property called complete.

# Euler Tours and Hamiltonian Cycles

In 1736 Leonhard Euler settled a question about the Prussian city of Königsberg, now Kaliningrad in Russia. The river Pregel split the city into four land areas: a north bank, a south bank, an island called the Kneiphof, and a piece of land to the east between two branches of the river. Seven bridges joined them. Could anyone walk through the city crossing every bridge exactly once? Euler proved that nobody could, and his argument takes one minute once the right question is asked.

Euler saw that the shapes of the streets were irrelevant. Only which land areas each bridge joined mattered. In graph language, each land area is a vertex and each bridge an edge, and since two pairs of areas were joined by two bridges each, this is a multigraph. The island had five bridges: two to the north bank, two to the south bank, and one to the eastern land. The eastern land had three, and so did each bank.

A walk that uses every edge exactly once is called an Euler trail. If it also ends where it started, it is an Euler tour. Here is the reasoning. Follow such a walk and look at any vertex that is neither the start nor the finish. Every time the walk arrives there along one edge, it leaves along another. Arrivals and departures pair off, so the edges at that vertex come in pairs, and its degree is even. Only the start and the finish can break this rule, each having one unpaired edge. On a tour, start and finish are the same vertex, so even they balance.

This gives Euler's parity test. A connected graph has an Euler tour exactly when every vertex has even degree. It has an Euler trail that is not a tour exactly when exactly two vertices have odd degree, and then the trail must start at one of them and finish at the other. Euler showed why these conditions are needed. That they are also enough, so that a suitable walk always exists, was proved by Carl Hierholzer, in a paper published in 1873. Königsberg's degrees were five, three, three and three: four odd vertices, two too many. No walk was possible.

Here is a worked case. A small museum has five rooms: a lobby, a north gallery, a south gallery, a café and a shop. Doors join the lobby to both galleries, the two galleries to each other, both galleries to the café, the café to the shop, and the shop to the north gallery. That is seven doors. Can a guard pass through every door exactly once? Step one: count doors at each room. The lobby has two, the north gallery four, the south gallery three, the café three, and the shop two. Step two: apply the test. Exactly two rooms are odd, the south gallery and the café, so a trail exists, but not a tour. Step three: the guard must start in one odd room and finish in the other. Step four: build a route from the south gallery: to the lobby, the north gallery, back to the south gallery, then the café, the north gallery, the shop, and finally the café. Step five: check. That route makes seven moves through seven different doors, every door once.

Your turn. Suppose Königsberg had built an eighth bridge, joining the north bank to the south bank. Could a walker then cross every bridge exactly once, and if so, would the walk end where it began? Answer before going on.

Both banks would rise from three bridges to four, which is even. The island would still have five and the eastern land three, so exactly two vertices would be odd. A walk crossing every bridge once would exist, starting on the island and ending on the eastern land, or the reverse. It could not return to its start.

Now change the question from edges to vertices. A Hamiltonian cycle visits every vertex exactly once and returns to the start. It is named after the Irish mathematician William Rowan Hamilton, who in 1857 invented the Icosian game, a puzzle of finding such a cycle through the twenty corners of a dodecahedron.

The usual mistake is to assume the two questions behave alike, so that even degrees help with Hamiltonian cycles. They do not. Take a bow tie: two triangles sharing one corner. Every degree is even, two at the outer corners and four at the shared one, so an Euler tour exists. But a Hamiltonian cycle would have to pass through the shared corner twice to visit both triangles, so none exists. In the other direction, a square with one diagonal has a Hamiltonian cycle, simply around the square, yet the two corners on the diagonal have degree three, so it has no Euler tour.

The deeper difference is that no simple local test for Hamiltonian cycles is known. Checking every possible order of vertices works in principle, but the number of orders explodes. The travelling salesperson problem makes this concrete: given distances between cities, find the shortest Hamiltonian cycle. With ten cities there are 181,440 distinct round trips. With twenty there are about sixty thousand trillion. No known method solves every case quickly, and whether one exists is part of the famous open question of whether P equals NP. Delivery companies use methods that find very good routes without proving them best.

You can now apply Euler's parity test, build an Euler trail between the odd vertices, and explain why Hamiltonian cycles resist any similar test.

## Key ideas

- A walk using every edge once must pair arrivals with departures, so every vertex other than its start and finish has even degree.
- A connected graph has an Euler tour exactly when all degrees are even, and an Euler trail between two vertices exactly when those are the only odd ones.
- Königsberg's land areas had degrees five, three, three and three, so no walk crossed each of its seven bridges exactly once.
- A bow tie of two triangles sharing a corner has an Euler tour but no Hamiltonian cycle, so even degrees say nothing about Hamiltonian cycles.
- The travelling salesperson problem seeks the shortest Hamiltonian cycle, and ten cities already allow 181,440 distinct round trips.

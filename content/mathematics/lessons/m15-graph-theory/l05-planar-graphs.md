# Planar Graphs

A classic soccer ball is stitched from twelve black pentagons and twenty white hexagons, with three patches meeting at every corner. Any ball built from pentagons and hexagons, three meeting at every corner, has exactly twelve pentagons, however many hexagons it uses. The reason is a formula of Euler's about graphs drawn without crossings.

A graph is planar if it can be drawn on a flat surface so that edges meet only at their shared vertices. Such a drawing cuts the surface into regions called faces. One of them is the unbounded region outside everything, called the outer face. A ball's surface counts too: puncture one patch and stretch the rest flat, and the punctured patch becomes the outer face.

Euler's formula, which he noticed for solid shapes in the 1750s, says that for any connected planar drawing, the number of vertices minus the number of edges plus the number of faces equals two. A cube has eight corners, twelve edges and six faces. Eight minus twelve is negative four, and adding six gives two.

Here is why it holds. Start from a spanning tree of the graph, which the lesson on trees showed always exists. With V vertices, the tree has V minus one edges and only one face, since it encloses nothing. So vertices minus edges plus faces is V minus the quantity V minus one, plus one, which is two. Now put back the missing edges one at a time. Each one joins two vertices already linked through the tree, so it closes a loop and splits one face into two. The edges go up by one and the faces go up by one, so the total stays at two.

Now the worked case: the utilities puzzle. Three houses must each be connected to three utilities, water, gas and electricity, with no two lines crossing. In graph terms there are six vertices and nine edges, and every edge joins a house to a utility. Step one: suppose a crossing-free drawing existed. Euler's formula would then demand five faces, because six minus nine plus five is two. Step two: look at the border of each face. Going around a border, you alternate between houses and utilities, since no edge joins two houses or two utilities. So every border has an even number of edges, and the smallest possible is four. Step three: count pairs made of a face and an edge on its border. Five faces with at least four edges each give at least twenty such pairs. Step four: count the same pairs from the edges' side. Each edge borders at most two faces, so nine edges give at most eighteen. Step five: at least twenty and at most eighteen cannot both hold. So no drawing exists, and the puzzle is impossible on a flat sheet or a sphere.

Your turn. Five towns are each joined to every other town by a road, and no road may cross another. Is this graph planar? Use the same steps. Answer before going on.

Five vertices and ten edges would need seven faces, since five minus ten plus seven is two. Here a face can be bordered by a triangle, so each face has at least three edges, giving at least twenty-one face and edge pairs. Ten edges give at most twenty. Twenty-one exceeds twenty, so this graph is not planar either. The same argument shows that a simple planar graph with at least three vertices has at most three times its vertices, minus six, edges. Five vertices allow at most nine edges, and these five towns need ten.

These two graphs are the complete graph on five vertices, where every pair is joined, and the complete bipartite graph on three and three, the utilities graph. In 1930 the Polish mathematician Kazimierz Kuratowski proved that they are the only obstacles. A graph is planar exactly when it contains neither of them, even in disguise. The disguise allowed is extra vertices sprinkled along the edges, which turns one edge into a chain of edges without changing the crossing problem.

The usual mistake is to judge planarity from one drawing. Take four vertices, all joined to each other, drawn as a square with both diagonals. The diagonals cross, so it looks non-planar. Redraw one diagonal as a curve around the outside of the square and the crossing disappears. Planarity is a property of the graph, not of a picture. A tangled drawing proves nothing.

Now the soccer ball. Call the number of pentagons p and the number of hexagons h, so there are p plus h faces. Name T as the total of all the patch corners, five p plus six h. Each edge is shared by two patches, so the edges number T over two. Each corner is shared by three patches, so the vertices number T over three. Euler's formula says T over three, minus T over two, plus p plus h, equals two. Since a third minus a half is negative one sixth, this says p plus h minus T over six equals two. Multiply by six: six p plus six h minus T equals twelve. Replace T by five p plus six h, and the hexagons cancel, leaving p equals twelve. The classic ball checks out: sixty corners, ninety edges and thirty-two patches, and sixty minus ninety plus thirty-two is two. A twelve-sided die, all pentagons, obeys the same rule.

You can now use Euler's formula to count faces, prove a graph non-planar by counting borders, and name Kuratowski's two forbidden graphs.

## Key ideas

- A connected planar drawing satisfies vertices minus edges plus faces equals two, because a spanning tree gives two and each added edge adds one face.
- The utilities graph would need five faces each bordered by at least four edges, giving at least twenty face and edge pairs when nine edges allow only eighteen.
- A simple planar graph with at least three vertices has at most three times its vertices, minus six, edges, so five fully joined vertices are not planar.
- Kuratowski proved in 1930 that a graph is planar exactly when it contains neither of these two graphs, even with extra vertices placed along their edges.
- Euler's formula forces every ball of pentagons and hexagons meeting three at a corner to have exactly twelve pentagons.

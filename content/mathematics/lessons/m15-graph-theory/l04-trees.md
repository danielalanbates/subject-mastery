# Trees

Methane has one carbon atom and four hydrogen atoms. Propane, the gas in a barbecue tank, has three carbons and eight hydrogens. Octane has eight carbons and eighteen hydrogens. In every alkane, the family of fuels these belong to, the number of hydrogens is two more than twice the number of carbons. Chemistry supplies the bonding rules: carbon makes four bonds and hydrogen makes one. The formula itself is a theorem of graph theory, and this lesson proves it.

A tree is a connected graph with no cycles. Draw a molecule as a graph, atoms as vertices and bonds as edges, and an alkane is a tree, because its atoms are all linked and its bonds never close into a ring. Trees are minimally connected. Remove any edge of a tree and the graph falls apart. If it did not, there would be another path between the two ends of the removed edge, and that path plus the edge would form a cycle. Add any new edge, and a cycle appears at once, because the two ends were already joined by a path. Between any two vertices of a tree there is exactly one path.

The central fact is this: a tree with n vertices has exactly n minus one edges. The proof rests on leaves. A leaf is a vertex of degree one. Every tree with at least two vertices has a leaf. Take a longest path in the tree and look at its final vertex. That vertex has no neighbour off the path, or the path could be made longer. It has no neighbour on the path except the one just before it, or there would be a cycle. So its degree is one.

Now pull the leaf off, together with its single edge. What remains is still connected and still has no cycles, so it is a tree, with one vertex fewer and one edge fewer. Keep pulling off leaves. Vertices and edges drop together, one each time, until a single vertex with no edges is left. At that point the edges number one less than the vertices, and since they dropped in step all along, the same was true at the start.

Here is the worked case: the alkane formula. Step one: name the quantities. Call the number of carbons c and the number of hydrogens h, so the molecule has c plus h vertices. Step two: the molecule is a tree, so it has one fewer bond than atoms, which is c plus h minus one. Step three: use the handshaking lemma. Each carbon has degree four and each hydrogen degree one, so the degrees add to four c plus h. That sum equals twice the number of bonds, which is two c plus two h minus two. Step four: solve. Take two c and h away from both sides, and two c equals h minus two. So h equals two c plus two. Step five: check with propane. Three carbons predict eight hydrogens, which is right. That gives eleven atoms and ten bonds, and the degrees add to twelve plus eight, which is twenty, twice ten.

Often one vertex is singled out as the root, which makes a rooted tree. Then family words apply. A vertex's parent is its neighbour one step closer to the root, its children are its neighbours one step farther away, and vertices with the same parent are siblings. Ancestors and descendants follow the same lines, and in a rooted tree a leaf is a vertex with no children. A family tree of the descendants of one couple is a rooted tree too, until two cousins have a child together. That child then has two separate lines back to the founding couple, and two lines between the same vertices form a cycle.

A spanning tree of a connected graph is a tree that uses all of its vertices and some of its edges. Every connected graph has one. While a cycle remains, delete any edge of it. The graph stays connected, because the rest of the cycle is a detour around the gap. When no cycle is left, what remains is a tree that still reaches every vertex.

Networks need this. In an office network with redundant cables, a message can circle a loop forever and flood the system. The spanning tree protocol, devised by Radia Perlman in the 1980s, has the switches agree on a spanning tree and leave the extra links idle as backups. When each cable has a cost, the cheapest spanning tree is the cheapest way to connect everything. Otakar Borůvka studied that problem in 1926, for an electrical network in Moravia.

The usual mistake is to think that n minus one edges alone make a tree. Take a triangle and one more vertex standing alone. That is four vertices and three edges, yet it is not connected, and it has a cycle. The correct statement uses any two of three properties: connected, no cycles, and n minus one edges. Any two imply the third.

Your turn. Ten computers are cabled so that every pair is directly joined. How many cables must be switched off to leave a spanning tree? Answer before going on.

Every pair joined means ten times nine over two, which is forty-five cables, by the handshaking lemma. A spanning tree on ten vertices keeps nine. So thirty-six cables are switched off.

You can now prove that a tree has one fewer edge than vertices, combine that count with degrees, use family terms for rooted trees, and find a spanning tree by breaking cycles.

## Key ideas

- A tree is a connected graph with no cycles, so removing any edge disconnects it and adding any edge creates a cycle.
- Repeatedly removing a leaf, found at the end of a longest path, shows that a tree with n vertices has n minus one edges.
- Combining the tree count with the handshaking lemma shows that an alkane with c carbons has two c plus two hydrogens.
- In a rooted tree each vertex except the root has one parent, and a leaf is a vertex with no children.
- Deleting one edge from each remaining cycle turns any connected graph into a spanning tree, as when ten fully cabled computers keep nine of forty-five cables.

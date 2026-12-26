# Trees

In 1962 two mathematicians in Moscow, Georgy Adelson-Velsky and Evgenii Landis, published a short paper with a modest title, An algorithm for the organization of information. It showed how to keep a certain kind of tree in shape as new items arrive, so that finding an item stays quick even among millions. Trees built their way are still named after the authors' initials. Why would a tree lose its shape, and why does the shape decide how fast a search is?

Start with what a tree is. A tree is a set of nodes connected so that each node, except one, has exactly one parent. The one without a parent is the root. The nodes directly below a node are its children, and a node with no children is a leaf. Because every node has exactly one parent, there is exactly one path from the root down to any node, and the levels of a tree are counted along those paths, with the root on level one.

You use a tree every time you open a folder. On a disk, each folder sits inside exactly one parent folder, and the top folder is the root. A file's full path, such as home, then documents, then taxes, then the file, is the single route from the root to that leaf. Deleting a folder removes its whole subtree, everything below it.

For searching, the most useful tree is the binary search tree. In a binary tree each node has at most two children, a left and a right. The search rule adds an order: every key in a node's left subtree is smaller than the node's key, and every key in its right subtree is larger. To search, start at the root and compare. If the target is smaller, go left; if larger, go right; repeat until you find it or step into an empty place. Each comparison moves down one level, so a search costs at most one comparison per level.

Here is the worked case.

Step one: insert the keys forty-one, twenty, sixty-five, eleven, twenty-nine, fifty and ninety-one, in that order, into an empty tree. Forty-one becomes the root. Twenty is smaller, so it becomes the root's left child; sixty-five becomes its right child. Eleven goes left of twenty, twenty-nine right of twenty, fifty left of sixty-five, and ninety-one right of sixty-five. The tree has three levels, and all four leaves are on the third.

Step two: search it. For fifty: forty-one, larger, go right; sixty-five, smaller, go left; fifty, found, in three comparisons. For thirty-three: forty-one, go left; twenty, go right; twenty-nine, go right, and the place is empty, so thirty-three is absent, again after three comparisons.

Step three: insert the same seven keys in ascending order instead, from eleven to ninety-one. Each new key is larger than everything before it, so each becomes the right child of the previous one. The result is a chain seven levels deep, a linked list in disguise. Searching for ninety-one now takes seven comparisons.

Step four: generalize. A tree with every level full holds one node, then three, seven, fifteen, each level roughly doubling the total. So a full tree of a million keys needs only about twenty levels, while a chain has a million.

A tree is balanced when, at every node, the left and right subtrees have nearly the same height. The 1962 rule allowed the two heights to differ by at most one. A balanced tree with n keys has about log n levels, so search, insertion and deletion all take about log n steps. Self-balancing trees check the heights after each change and, when a side grows too tall, rearrange a few nearby nodes while keeping the search order.

Now a check. A balanced binary search tree holds thirty-two thousand seven hundred sixty-seven keys, with every level full. At most how many comparisons does a search take? Answer before going on.

Fifteen. Full trees hold one less than a power of two: one, three, seven, and so on, and fifteen full levels hold two to the fifteenth minus one, which is thirty-two thousand seven hundred sixty-seven. One comparison per level gives at most fifteen.

The usual mistake is to assume that a binary search tree is fast simply because it is one. The order in which keys arrive decides the shape, and the worst order is not rare: records often arrive already sorted, by date or by account number, which builds exactly the chain of step three. A plain binary search tree offers log n searches only when the arrivals happen to be well mixed. Self-balancing trees make it a guarantee.

Why not always use a hash table, which averages constant time? Because a search tree keeps its keys in order. Visiting the left subtree, then the node, then the right subtree lists every key from smallest to largest, and the tree can quickly find all keys between two values, or the nearest key to one that is missing. A hash table, which scatters its keys on purpose, can do none of that without sorting first.

You can now describe a tree's root, parents, children and leaves, build and search a binary search tree, explain why insertion order can ruin its shape, and say when a balanced tree beats a hash table.

## Key ideas

- A tree is a hierarchy in which every node except the root has exactly one parent, so there is one path from the root to each node, as with folders on a disk.
- A binary search tree keeps smaller keys in each node's left subtree and larger keys in its right, so a search makes one comparison per level.
- Inserting forty-one, twenty, sixty-five, eleven, twenty-nine, fifty and ninety-one builds a three-level tree, but inserting the same keys in ascending order builds a seven-level chain.
- A balanced tree has about log n levels, so a full tree of thirty-two thousand seven hundred sixty-seven keys needs at most fifteen comparisons per search.
- Sorted arrivals build the worst shape, so self-balancing trees, first published by Adelson-Velsky and Landis in 1962, rearrange nodes to keep searches fast.
- Unlike a hash table, a search tree keeps keys in order, so it can list them sorted and find all keys in a range.

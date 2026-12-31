# Arrays and Lists

In August 1982 Edsger Dijkstra, the Dutch computer scientist, wrote a short note by hand titled Why numbering should start at zero. His argument was about describing ranges of whole numbers cleanly. But many programming languages count positions from zero for a more mechanical reason, one that explains why some operations on a list are instant and others are slow. A program holding a million items can fetch the six hundred thousandth one as fast as the first, yet adding one new item at the front may take a million steps. Why, and what can be done about it?

Start with the array, the oldest way to keep many values. An array is a row of slots of equal size, stored side by side in memory, each identified by its position, called its index. Because the slots are equal and adjacent, the address of any slot can be computed: take the address of the start and add the index times the size of one slot. With counting from zero, the first slot is at the start itself, and the index is simply how many slots lie before it. That calculation costs one multiplication and one addition whether the index is three or three million. In the language of the last module, reaching a slot by position takes constant time, big O of one.

The same strict layout makes inserting slow. The slots have no gaps, so a new item in the middle needs every item after it moved one slot along, and deleting an item means moving every later one back. The work grows with the number of items moved, which is linear time in the worst case.

A linked list makes the opposite trade. Each item, called a node, holds its value together with the address of the next node, called a link. The nodes can sit anywhere in memory; the list itself needs only the address of the first one. Nothing has to be next to anything else.

Here is the worked case, with made-up addresses.

Step one: an array of whole numbers, four bytes each, starts at address two thousand. Slot zero is at two thousand, slot one at two thousand four, and slot twenty-five at two thousand plus twenty-five times four, which is two thousand one hundred. The computer goes straight there.

Step two: the array holds eight values, in slots zero to seven, and a new value must go into slot two. The items in slots two to seven, six of them, each move one slot along, starting with the last so that nothing is overwritten. Then the new value goes into slot two. That is six moves. At the front of a million-item array it would be a million.

Step three: the same eight values as a linked list. To reach the item in position five, the computer starts at the first node and follows links: to position one, two, three, four and five, five hops. It cannot compute an address, because the nodes are wherever they happened to be put.

Step four: insert into the linked list after a node the program already holds. It creates the new node, sets the new node's link to the node that used to come next, and then sets the held node's link to the new node. Two links change, and no item moves, however long the list is.

Now a check. An array holds ten thousand items, in positions zero to nine thousand nine hundred ninety-nine. A new item must go into position two thousand five hundred. How many items move? And in a linked list of the same items, how much work is the same insertion? Answer before going on.

In the array, every item from position two thousand five hundred to the end moves: seven thousand five hundred items. In the linked list, changing the links takes two steps, but first the program must reach the node at position two thousand four hundred ninety-nine, which means following two thousand four hundred ninety-nine links from the start.

That answer exposes the usual mistake: believing that linked lists are simply faster for insertion. They are faster only once you are already standing at the right place. Finding that place by position takes linear time, just as shifting does in an array. Linked lists have two further costs. Every node carries a link as well as its value, so the list takes more memory. And the nodes are scattered, which wastes the cache from the lesson on the memory hierarchy: reading an array in order brings neighboring slots into the cache together, while each hop along a linked list may land somewhere new. In practice arrays often win even when some inserting is needed. Linked lists earn their place when a program inserts and removes at positions it already holds, such as the front of the list.

One refinement makes arrays more flexible. Many languages offer a growable array: when its slots run out, it sets aside a larger block, often twice the size, and copies everything across. Copying is slow, but it happens rarely, so adding items at the end stays cheap on average.

You can now compute where an array slot lives, count the moves an insertion costs, trace a linked-list insertion, and choose between the two for a given pattern of use.

## Key ideas

- An array stores equal-sized slots side by side, so a slot's address is the start address plus the index times the slot size, and reaching any slot takes constant time.
- With four-byte slots starting at address two thousand, slot twenty-five is at address two thousand one hundred.
- Inserting into an array means moving every later item one slot along, so inserting at position two thousand five hundred of ten thousand moves seven thousand five hundred items.
- A linked list stores nodes anywhere in memory, each holding a value and a link to the next, so reaching position k takes k hops.
- Inserting after a node already held changes just two links, but finding that node by position still takes linear time.
- Linked lists use extra memory for links and scatter nodes in memory, so arrays often win in practice through better use of the cache.

# Game Trees and Minimax Strategy

In 1913 the German mathematician Ernst Zermelo published a short paper on the theory of chess. It is usually credited with the first proof of a striking fact about games like chess, with two players taking turns, no dice, nothing hidden, and a guaranteed end. In any such game, one of three things is true from the very first position: the first player can force a win, the second player can force a win, or each can force at least a draw. Nobody knows which holds for chess; for tic-tac-toe, best play gives a draw. How does a program work out what best play is, and what does it do when the game is too large to work it out?

The tool is the game tree. Its root is the current position. Each branch is a legal move, leading to the position after it, and below each of those come the opponent's replies, and so on down to positions where the game is over. The full tree of tic-tac-toe holds two hundred fifty-five thousand one hundred sixty-eight different complete games, though they pass through only five thousand four hundred seventy-eight distinct positions, counting the empty board.

To score the tree, give each finished position a value from one player's point of view: plus one for a win, zero for a draw, minus one for a loss. Call that player Max, who wants the value high, and the opponent Min, who wants it low. Minimax then works upward from the bottom. A position where Max is to move is worth the highest value among the positions it leads to, and a position where Min is to move is worth the lowest. Applied to the whole tic-tac-toe tree, the root comes out at zero, so neither side can force a win. If you took the computer science course, you met this rule on a tiny tree; here the question is efficiency.

For real games the tree is far too large, and two ideas make minimax practical. The first is to stop at a fixed depth and score the positions there with an evaluation function, a heuristic estimate of how good a position is, in the spirit of the estimates in the previous two lessons. The second is alpha-beta pruning, which skips parts of the tree that cannot change the decision. Several researchers used versions of it from the late 1950s, and Donald Knuth and Ronald Moore published a full analysis in 1975.

Here is the worked case, a made-up tree two moves deep. Max has three moves, called left, middle and right, and Min has three replies to each. The evaluation function scores the resulting positions, from Max's point of view: after left, six, nine and seven; after middle, four, eight and three; after right, eight, ten and five. Replies are examined in that order.

Step one: examine left. Min would choose the lowest of six, nine and seven, so left is worth six. Max can now be sure of at least six.

Step two: examine middle. Its first reply scores four. Min, choosing the lowest, will hold Max to at most four after middle, whatever the other replies are. Four is worse than the six already secured, so Max will never play middle, and the remaining replies, eight and three, are skipped.

Step three: examine right. Its replies score eight, ten and five, and Min would choose five, which is less than six.

Step four: decide. Left is worth six, middle at most four, right five. Max plays left, for a value of six. The search looked at seven of the nine final positions and reached exactly the answer full minimax gives.

The name comes from two numbers the method tracks: alpha, the value Max is already sure of, here six, and beta, the value Min is already sure of. Pruning never changes the result; it only avoids work.

Now a check. Suppose the middle move's replies scored seven, three and nine, in that order. How many final positions can be skipped now? Answer before going on.

One. The first reply, seven, is better than six for Max, so it settles nothing, and the search continues. The second reply, three, shows that Min can hold Max to three after middle, worse than six, so the last reply, nine, is skipped.

How much pruning saves depends on order. When the best moves happen to be examined first, alpha-beta looks at roughly the square root of the number of positions plain minimax would, which in the same time lets a program search about twice as deep.

The usual mistake is to think that minimax plays badly because it assumes a perfect opponent. Against a weaker player a minimax move is still safe: its value is what Max can guarantee, and any mistake by Min can only raise the result. What minimax gives up is the chance to set traps that would beat a weak opponent but lose to a strong one. A second mistake is to think pruning approximates; only the depth limit and the evaluation function do.

Minimax needs two players with opposite goals, alternating moves and nothing hidden. Dice, hidden cards and the world outside games break those conditions, and the later module on reinforcement learning takes up agents that learn the value of positions from experience instead of computing it from a tree.

You can now build a small game tree, compute minimax values, run alpha-beta pruning by hand, and say exactly what pruning saves and what it never changes.

## Key ideas

- Zermelo's 1913 paper is credited with showing that in finite two-player games without chance or hidden information, one player can force a win or both can force at least a draw.
- Minimax values a position as the highest value below it when Max moves and the lowest when Min moves, and the full tic-tac-toe tree has value zero, a draw.
- Practical programs stop at a fixed depth and score positions with an evaluation function.
- Alpha-beta pruning skips branches that cannot change the decision and never alters the minimax result; in the worked tree it examined seven of nine final positions.
- With the best moves examined first, alpha-beta looks at roughly the square root of the positions plain minimax would, so a program can search about twice as deep.

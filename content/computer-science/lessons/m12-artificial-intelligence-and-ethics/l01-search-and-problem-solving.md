# Search and Problem Solving

In 1950 Claude Shannon published a paper called Programming a Computer for Playing Chess. He began with a count. A typical chess position offers about thirty legal moves, so each pair of moves, one by each side, allows roughly a thousand possibilities, and a game lasts about forty such pairs. That gives on the order of ten to the power one hundred twenty possible games, far more than any machine could ever examine. Shannon's conclusion was not that chess was out of reach, but that a program must look only a few moves ahead and then judge the positions it reaches. How does a program search among possibilities it cannot fully explore?

Early artificial intelligence research treated many problems as search. A problem is described by states, such as arrangements of a puzzle or positions in a game, by moves that lead from one state to another, and by a goal. The states and moves form a graph, so the methods from the graphs lesson apply: breadth-first and depth-first search explore it, and Dijkstra's method finds the cheapest path. The trouble is size. When the states multiply too fast to visit, a program needs a heuristic, a rule of thumb, as in the lesson on heuristics, that estimates how promising each state is, so it can explore the best-looking ones first. In 1968 Peter Hart, Nils Nilsson and Bertram Raphael at the Stanford Research Institute published a method of this kind, now called A star, which adds the cost so far to an estimate of the cost remaining. As long as the estimate never overstates the true remaining cost, it still finds the best path, while usually visiting far fewer states.

Games add an opponent. A game tree has the current position at its root, a branch for every legal move, and below each branch the replies, and so on. One move by one player is called a ply. With thirty choices at each ply, looking four plies ahead means thirty times thirty times thirty times thirty, about eight hundred ten thousand positions. Each extra ply multiplies the work by about thirty.

At the bottom of its lookahead, the program cannot know who will win, so it scores each position with an evaluation function, a heuristic for games. Shannon's simplest version counted material, scoring a queen as nine pawns, a rook as five, and a bishop or knight as three. Then the program applies minimax: it assumes it will pick the move best for itself and that the opponent will always pick the reply worst for it.

Here is the worked case, a tiny made-up game tree. The program has two moves, left and right, and the opponent then has two replies to each. Scores are from the program's point of view, so higher is better for it. After left, the replies lead to positions scored plus five and minus four. After right, they lead to plus one and plus two.

Step one: work from the bottom up. After left, the opponent chooses, and the opponent wants the lowest score, so left is worth minus four.

Step two: after right, the opponent again chooses the lower of plus one and plus two, so right is worth plus one.

Step three: at the root it is the program's turn, and it takes the higher of minus four and plus one. It plays right, expecting a small but safe advantage.

That corrects the usual mistake, which is to aim for the best position anywhere in the tree. Plus five is the most tempting score on the board, and it sits under left. But reaching it requires the opponent's cooperation, and a sensible opponent will answer left with the reply worth minus four. Minimax values each move by the worst the opponent can force, not the best that might happen.

Now a check. Keep left's replies at plus five and minus four, but change right's to plus one and minus six. Which move does minimax choose now, and what is it worth? Answer before going on.

Left, worth minus four. Right is now worth minus six, because the opponent would pick that reply, and minus four is the higher of the two.

Real programs add a refinement called alpha-beta pruning, which skips branches that provably cannot change the decision. With moves examined in a good order, it lets a program search roughly twice as many plies in the same time.

Search plus evaluation beat human champions one game at a time. In 1994 Chinook, a checkers program from the University of Alberta, won the man-versus-machine world title when the long-time human champion Marion Tinsley withdrew from their match because of illness. In 2007 its team proved that perfect play in checkers ends in a draw. In May 1997 IBM's Deep Blue beat the world champion Garry Kasparov by three and a half points to two and a half in a six-game match in New York. Its special chess hardware examined about two hundred million positions a second. Deep Blue did not learn as it played; people designed and tuned its evaluation function. The game of Go, with often more than two hundred legal moves per position, resisted until 2016, when a program combining search with judgment learned from data beat Lee Sedol, one of the strongest players. Learning from data is where the next lesson begins.

You can now describe a problem as states and moves, explain how a heuristic focuses search, count positions in a game tree, and work out a minimax choice by hand.

## Key ideas

- Early artificial intelligence framed problems as search through states connected by moves, using heuristics to explore the most promising states first.
- Shannon estimated in 1950 about ten to the power one hundred twenty chess games, so programs look a few plies ahead and score positions with an evaluation function.
- With about thirty moves per ply, four plies of lookahead already means about eight hundred ten thousand positions.
- Minimax assumes the opponent always picks the reply worst for the program, so a move is worth the lowest score the opponent can force.
- In the worked tree, right is worth plus one and left minus four, so the program avoids the tempting plus five.
- Chinook took the checkers title in 1994 and Deep Blue beat Kasparov in 1997 by fast search with hand-tuned evaluation.

# Mapping Problems as State Spaces

A standard Rubik's cube can be scrambled into about forty-three quintillion different arrangements, a number twenty digits long. Yet in 2010 a team of four researchers, using a large amount of donated computer time, proved that every one of those arrangements can be solved in twenty moves or fewer, counting any turn of a face as one move. How can anyone prove a claim about forty-three quintillion cases? The answer starts with a way of describing problems that turns a puzzle in the hand into an object a computer can reason about: the state space.

A state is a description of the situation at one moment, complete enough that nothing else about the past matters for what can happen next. For the cube, the state records where each small piece sits and which way it faces. An action is something the solver can do, such as turning one face. The transition model says which state results from taking a given action in a given state. Together these define the state space: every state, linked to the states one action away. It is a graph, with states as points and actions as links.

Two more parts turn a state space into a problem. The initial state is where you begin, and the goal test says whether a state counts as solved. The fifth part, path cost, gives each action a price, so a solution's cost is the sum of the prices along it. For the cube every turn costs one, so the cheapest solution is the shortest. Those five parts, initial state, actions, transition model, goal test and path cost, make up the problem formulation, and every search method in this module needs nothing more.

Here is the worked case, a small made-up puzzle. Three coins lie in a row showing heads, tails, heads. A move turns over two neighbouring coins together, either the left pair or the right pair. The goal is all heads.

Step one: choose the state. All that matters is which side of each coin is up, so a state is a pattern such as heads, tails, heads. Each coin has two possibilities, so there are two times two times two, eight states in all.

Step two: work out the transitions. Turning the left pair of heads, tails, heads gives tails, heads, heads. Turning the right pair gives heads, heads, tails. From either of those, one more move reaches tails, tails, tails. Every other move leads back to a state already found.

Step three: count what is reachable. From the start, only four of the eight states can ever appear: the start, the two states one move away, and all tails. All heads is not among them.

Step four: explain why. Each move turns over exactly two coins, so the number of tails goes down by two, stays the same, or goes up by two. It never switches between odd and even. The start has one tail, an odd number, and the goal has none, an even number. No sequence of moves, however long, can reach the goal.

That last step shows something no list of attempted moves could. By describing the problem as a state space, we proved that the goal is unreachable, instead of merely failing to find it.

The cube has the same feature on a grand scale. If you take a cube apart and reassemble it at random, you can produce about five hundred nineteen quintillion arrangements, exactly twelve times as many as turning can reach. Only one reassembly in twelve can be solved, because legal turns can never flip a single edge piece, twist a single corner piece, or swap just two pieces. The states reachable by actions can be far fewer than the arrangements you can imagine.

Now a check. Start instead from tails, tails, heads. Can you reach all heads, and if so, in how many moves? Answer before going on.

Yes, in one move. Tails, tails, heads has two tails, an even number, so the goal is not ruled out, and turning the left pair gives heads, heads, heads at once.

The usual mistake is to put too much or too little into the state. Too much, such as the time of day or the colour of the table, multiplies the number of states without changing what can happen. Too little, such as recording only how many tails there are and not where they lie, makes different situations look the same even though they allow different moves. A good state holds exactly what the future depends on, and nothing else.

Real state spaces are far too large to draw. The game of Go has more legal positions than there are atoms in the observable universe. So programs never build the whole graph first. They generate states as they go, starting from the initial state and applying the transition model only to the states they choose to explore. Which states to explore, and in what order, is the question the rest of this module answers.

You can now formulate a problem with its five parts, decide what a state must contain, count states, and use the structure of a state space to prove that a goal cannot be reached.

## Key ideas

- A problem formulation has five parts: initial state, actions, transition model, goal test and path cost.
- A state must record exactly what the future depends on, and the states linked by actions form a graph called the state space.
- In the three-coin puzzle each move changes the number of tails by an even amount, so starting from one tail the all-heads goal can never be reached.
- The arrangements reachable by legal actions can be far fewer than those one can imagine: only one random reassembly of a Rubik's cube in twelve is solvable.
- Real state spaces are generated during search, not built in advance.

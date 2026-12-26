# Uninformed Search Strategies

There are two very old ways out of a maze. The first, described in the nineteenth century and credited to a French engineer named Trémaux, is to follow one passage as far as it goes, marking your route. At a dead end, you back up to the last junction with an untried passage. The second was published by the American mathematician Edward Moore in 1959. Spread out from the entrance one step at a time, reaching every spot one step away, then every spot two steps away, and so on. The first time you reach the exit, you have found a shortest way out. Both are still in use inside computers. When should a program use which?

Both methods are uninformed, or blind. They use the problem formulation from the previous lesson and nothing else. They recognize the goal when they reach it, but they have no idea whether a state is close to it. What separates them is one choice: which of the states waiting to be explored to take next. Those waiting states are called the frontier. Breadth-first search takes the oldest state on the frontier, so it works outward in layers. Depth-first search takes the newest, so it plunges down one branch before trying the next.

Here is the worked case, a made-up cave. From the entrance three passages lead to chambers named Blue, Green and Red, always tried in that order. Blue leads on to Slate and Teal; Slate leads to Ink, and Ink to Jet. Green leads to Lime and Olive. Red leads to Rose and Ruby. There are two exits: Ruby, two passages from the entrance, and Jet, four passages from it.

Step one: run breadth-first search. It visits the entrance, then the first layer, Blue, Green and Red, then the second layer, Slate, Teal, Lime, Olive and Rose, and finds the exit at Ruby. That is ten chambers visited, and the route found, through Red, is two passages long.

Step two: run depth-first search. It visits the entrance, Blue, Slate, Ink and Jet, and stops at the exit in Jet. That is only five chambers visited, but the route is four passages long, twice the shortest.

Step three: compare memory. When breadth-first search reaches a layer, it holds that whole layer on its frontier. Depth-first search holds only its current route plus the untried passages beside it.

Those steps contain the whole trade. Breadth-first search is complete, meaning it finds a solution whenever one exists, and when every action costs the same it finds one with the fewest actions. Depth-first search can be lucky and quick, but it offers no guarantee of the shortest route, and in a space with endlessly long branches it may never come back.

The memory difference grows fast. Suppose every state has ten successors and the nearest goal is six steps down. Breadth-first search may hold the whole sixth layer, about a million states. Depth-first search, keeping its route and the siblings along it, holds about sixty. On many problems memory runs out long before time does, which is why breadth-first search, for all its guarantees, is often unusable.

One method gets the best of both. Iterative deepening, analysed by Richard Korf in 1985, runs depth-first search with a depth limit of one, then starts again with a limit of two, then three, and so on. It keeps depth-first search's small memory, yet like breadth-first search it finds the shallowest goal first. Repeating the shallow levels sounds wasteful, but most states lie in the deepest layer. With ten successors per state and a goal six steps down, iterative deepening generates only about eleven percent more states than breadth-first search.

Now a check. Go back to the cave, but suppose the passages from the entrance are tried in the order Red, Green, Blue. What does depth-first search do now? Answer before going on.

It visits the entrance, Red, Rose and Ruby, and stops: four chambers, and a two-passage route, the shortest. Depth-first search depends heavily on the order in which actions are tried. Breadth-first search, with the new order, would reach Ruby on its sixth visit and return the same two-passage route as before.

The usual mistake is to forget what shortest means for breadth-first search. It finds the route with the fewest actions, not the cheapest. If passages differ in length, a two-passage route might be longer in metres than a three-passage one. When costs differ, the right blind method is uniform-cost search, which always takes the frontier state with the lowest total cost so far; it is Dijkstra's shortest-path method in another form. A second mistake is to run depth-first search on a map with loops without remembering where it has been, so that it circles forever between two chambers.

You can now trace breadth-first and depth-first search by hand, say which is complete and which finds the fewest-step route, estimate their memory, and explain why iterative deepening is often the best blind choice. What none of these methods can do is notice that one chamber is plainly nearer the exit than another. That takes knowledge about the problem, and the next lesson adds it.

## Key ideas

- Breadth-first search takes the oldest state on the frontier and so explores in layers, while depth-first search takes the newest and follows one branch to its end.
- With equal action costs, breadth-first search is complete and finds a route with the fewest actions, but it may need memory for a whole layer.
- In the made-up cave, breadth-first search visited ten chambers to find a two-passage exit, while depth-first search visited five and found a four-passage one.
- With ten successors per state and a goal six steps down, breadth-first search may hold about a million states while depth-first search holds about sixty.
- Iterative deepening repeats depth-limited search with growing limits, keeping small memory while finding the shallowest goal for about eleven percent extra work in that example.

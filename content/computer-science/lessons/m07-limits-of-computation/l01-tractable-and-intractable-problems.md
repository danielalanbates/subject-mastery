# Tractable and Intractable Problems

In 1954 three researchers at the Rand Corporation, George Dantzig, Ray Fulkerson and Selmer Johnson, published the shortest round trip through forty-nine American cities, one in each of the forty-eight states of the time plus Washington. They also proved that no shorter tour existed. They did not measure every possible tour. Even with the starting city fixed, and each loop counted once rather than once for each direction, forty-nine cities allow a number of tours sixty-one digits long. So what separates problems a computer can finish from problems that defeat any computer, and where does the round trip through every city fall?

This is the traveling salesperson problem: given a set of cities and the distance between each pair, find the shortest tour that visits every city once and returns to the start. The graphs lesson ended on it, and it sounds close to something easy. Dijkstra's method from that lesson finds the fastest route between two towns in a number of steps that grows at most with the square of the number of towns. Ask instead for the best tour through all of them, and no method anyone knows stays anywhere near that cheap.

The dividing line is drawn with the growth classes from the big O lesson. An algorithm runs in polynomial time if its number of steps is at most the input size raised to some fixed power: n, n squared, n cubed and so on. An algorithm runs in exponential time if its steps grow like a fixed number raised to the power n, such as two to the n, so that each extra item multiplies the work. A problem is called tractable when some polynomial-time algorithm solves it, and intractable when every algorithm needs more than polynomial time. Listing every order of n cities takes factorial time, n times n minus one times n minus two and so on down to one, which grows faster still.

Why draw the line there, rather than at some fixed number of seconds? Here is the worked case. Take a computer that performs a billion steps a second, and compare an algorithm that needs n cubed steps with one that needs two to the n.

Step one: at twenty items, n cubed is eight thousand steps, finished in eight millionths of a second. Two to the twentieth is about a million steps, about a thousandth of a second. Both feel instant.

Step two: at forty items, n cubed is sixty-four thousand steps, still a small fraction of a millisecond. Two to the fortieth is about a million million steps, which takes about eighteen minutes.

Step three: at sixty items, n cubed is two hundred sixteen thousand steps, about a fifth of a millisecond. Two to the sixtieth takes about thirty-six and a half years. Tripling the input made the cubic algorithm twenty-seven times slower and the exponential one about a trillion times slower.

Step four: now the brute-force tour search. With twenty-five cities there are twenty-four factorial divided by two tours, about three hundred ten thousand billion billion. Checking a billion tours a second would take about ten million years.

Step five: buy a computer a thousand times faster. The cubic algorithm can now handle ten times as many items in the same time, because ten cubed is a thousand. The two-to-the-n algorithm gains only about ten more items, because two to the tenth is one thousand twenty-four. Faster hardware multiplies what a polynomial algorithm can reach, but only adds a little to what an exponential one can reach. That is the real reason for the line.

Now a check. Suppose the computer were a million times faster instead. About how many more items could the two-to-the-n algorithm handle in the same time? Answer before going on.

About twenty more, because two to the twentieth is just over a million. A millionfold leap in speed buys twenty items. The cubic algorithm would handle a hundred times as many, because a hundred cubed is a million.

So is the traveling salesperson problem intractable? Nobody has found a polynomial-time algorithm for it, and the exact method with the best proven running time, which dates from 1962, still takes exponential time. But nobody has proved that a polynomial method cannot exist either. For some problems the proof has been done: in 1981 Aviezri Fraenkel and David Lichtenstein showed that deciding who wins a chess position, on a board enlarged to any size, needs exponential time. For the traveling salesperson problem, intractable means believed, not proved, and the next lesson is about exactly that gap.

The usual mistake is to read intractable as meaning that no example can ever be solved. Intractability describes how the worst cases grow, not every case. The 1954 team solved forty-nine cities by ruling out whole families of tours at once with clever bounds, and later exact methods have proved optimal tours through tens of thousands of cities. What they cannot promise is that the next map of similar size will not take astronomically longer. The opposite mistake also happens. Polynomial is a promise about growth, and an algorithm needing n to the tenth steps is polynomial but useless in practice. Most polynomial algorithms in real use have small powers, which is why the line works.

You can now tell polynomial from exponential growth, explain why faster hardware rescues one and barely helps the other, and say why the traveling salesperson problem counts as intractable only on present knowledge.

## Key ideas

- A problem is tractable if some algorithm solves it in polynomial time, with steps bounded by the input size raised to a fixed power.
- At a billion steps a second, an n cubed algorithm on sixty items takes about a fifth of a millisecond, while a two-to-the-n algorithm takes about thirty-six and a half years.
- A computer a thousand times faster lets a cubic algorithm handle ten times as many items but lets a two-to-the-n algorithm handle only about ten more.
- Checking every tour of twenty-five cities at a billion tours a second would take about ten million years.
- No polynomial-time algorithm is known for the traveling salesperson problem, but none has been proved impossible, so its intractability is believed rather than proved.
- Intractability concerns how the worst cases grow, so particular large instances, such as the forty-nine-city tour of 1954, can still be solved exactly.

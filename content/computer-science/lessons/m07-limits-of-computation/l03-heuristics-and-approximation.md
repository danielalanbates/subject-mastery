# Heuristics and Approximation

In 1976 Nicos Christofides, at Carnegie Mellon University, published a method for the traveling salesperson problem with a promise attached. On any map where going direct is never longer than a detour, its tour is never more than one and a half times the length of the shortest tour. Anatoliy Serdyukov found the same method independently in the Soviet Union. For forty-four years nobody could improve that promise at all. In 2020 Anna Karlin, Nathan Klein and Shayan Oveis Gharan finally did, by an amount they could prove was at least a trillionth of a trillionth of a trillionth. If the best answer is out of reach, what does it mean to settle for less, and what exactly is given up?

Two kinds of method share the work. A heuristic is a rule of thumb that usually gives a good answer quickly but promises nothing. For tours, the nearest-neighbor rule says: from wherever you are, go to the closest city not yet visited. It is fast and often decent, but on unlucky maps it can do worse by a factor that keeps growing as the map grows. The greedy coin method from the patterns lesson was a heuristic too, perfect for some coin systems and wrong for others.

An approximation algorithm is different. It runs in polynomial time and comes with a proof that its answer is never worse than a fixed multiple of the best possible answer. That multiple is the approximation ratio. Christofides's ratio is one and a half. The guarantee is proved once, for every possible input.

Here is the worked case, a problem called bin packing, with made-up numbers. A depot must ship eleven crates in trucks that each carry ten tonnes. In the order they arrive, the crates weigh three, six, two, seven, five, four, one, eight, five, three and six tonnes. The aim is as few trucks as possible, and the yes-or-no version of this problem is NP-complete.

Step one: find a lower bound. The crates total fifty tonnes, so no plan can use fewer than five trucks.

Step two: apply the simplest rule, called next fit. Load crates into the current truck; when one will not fit, send that truck off and start a new one. Three and six make nine, and two will not fit. Truck two takes two and seven. Truck three takes five, four and one, a full ten. Truck four takes eight, and five will not fit. Truck five takes five and three, and truck six takes the last six. Next fit used six trucks.

Step three: prove its guarantee. Any two neighboring trucks together carry more than ten tonnes, because the first crate of the second truck did not fit in the first. Here the pairs carry eighteen, eighteen and fourteen. So the crates weigh more than one truckload for every pair, and even the best plan needs more trucks than there are pairs. That is why next fit always uses fewer than twice as many trucks as the best plan.

Step four: try a smarter rule of thumb. Sort the crates heaviest first, and put each into the first truck with room. Eight, seven, six and six each start a truck. The first five starts a fifth truck and the second five joins it. Four joins the first six, three joins the seven, three joins the second six, two joins the eight, and one fills the second six to ten. Five trucks, which matches the lower bound, so this plan is provably the best.

Now a check. On another day next fit sends nine trucks for crates weighing sixty-two tonnes in all. At most how many trucks could a perfect plan save? Answer before going on.

At most two. Sixty-two tonnes needs at least seven ten-tonne trucks, since six would carry only sixty. Nine minus seven is two. A lower bound measures how far a heuristic might be from the best, even when the best is unknown.

So what is given up? First, certainty: a heuristic's answer may not be the best, and without a lower bound you cannot tell how far off it is. Second, with heuristics, any promise at all. Third, sometimes quality is traded for time on a dial. For the problem of filling a knapsack with the most valuable items under a weight limit, there are algorithms that get within any percentage you choose of the best, taking longer the closer you ask them to get.

And some problems refuse even that. If distances need not obey the rule that going direct is never longer, then in 1976 Sartaj Sahni and Teofilo Gonzalez showed that no polynomial-time method can promise any fixed ratio at all, unless P equals NP. How well a problem can be approximated is a property of the problem, not just of our cleverness.

The usual mistake is to read an approximation ratio as the typical error, as if Christofides's tours were usually half again too long. The ratio is a ceiling for the worst possible map. On real maps such methods, especially when followed by local repairs such as uncrossing any two legs of a tour that cross, usually land much closer to the best. The opposite mistake is trusting a heuristic's answer as the best when nothing has proved it.

You can now tell a heuristic from an approximation algorithm, trace next fit, prove its factor of two, and use a lower bound to measure how good an answer is.

## Key ideas

- A heuristic is a fast rule of thumb with no guarantee, while an approximation algorithm runs in polynomial time with a proven worst-case ratio to the best answer.
- Christofides's method of 1976 guarantees a tour at most one and a half times the shortest on maps where going direct is never longer than a detour.
- Next fit loaded fifty tonnes of crates into six ten-tonne trucks, and because neighboring trucks always carry more than one load, it never uses twice the best number.
- A lower bound, such as total weight divided by truck capacity, rounded up, tells how far an answer could be from the best without knowing the best.
- Some problems, such as the traveling salesperson problem with unrestricted distances, cannot be approximated within any fixed ratio unless P equals NP.

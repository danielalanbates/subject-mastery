# The Logic of A Star

A search that has the goal on its list cannot simply stop and declare victory, because some untried route might still be cheaper. Yet one method can stop the moment it takes the goal off its list and be certain that no cheaper route exists, even though it never looked at large parts of the map. Why is it safe to stop? The answer is the logic of the algorithm called A-star, published in 1968 by Peter Hart, Nils Nilsson and Bertram Raphael at the Stanford Research Institute.

The method gives every state on the frontier a score with two parts. The first is the cost so far: the actual cost of the cheapest route found from the start to that state. The second is the estimate to go: a heuristic estimate, as in the previous lesson, of the cheapest cost from that state to the goal. Their sum, the total, estimates the cost of the best complete route through that state. At each step the method takes the frontier state with the lowest total and adds its neighbours to the frontier with their own totals. If it reaches a state by a cheaper route than before, it replaces the old entry.

Each part covers the other's weakness. The cost so far alone gives uniform-cost search, which spreads blindly in every direction. The estimate alone gives greedy search, which rushes toward the goal and can be fooled. Together they favour routes that are both cheap so far and promising.

Here is the worked case, a made-up map with distances in kilometres. The start is Quay and the goal is Tor. Quay has roads of two kilometres to Bell and four to Cove. Bell has roads of nine to Tor and three to Dune. Cove has a road of two to Dune, and Dune a road of four to Tor. The estimates to go are seven from Quay, six from Bell, six from Cove and four from Dune, and none exceeds the true distance.

Step one: take Quay. Bell joins the frontier with cost so far two and total eight; Cove with cost four and total ten.

Step two: take Bell, which has the lowest total. Through Bell, Tor is reached with cost eleven, and since its estimate is zero, its total is eleven. Dune is reached with cost five and total nine.

Step three: here is the moment that matters. The goal sits on the frontier with an eleven-kilometre route, but the method does not stop. It takes the lowest total, Dune at nine. From Dune, Tor can be reached for five plus four, nine, so the entry for Tor is replaced with cost nine and total nine. Reaching Cove through Dune would cost seven, worse than four, so that is ignored.

Step four: the frontier now holds Tor at nine and Cove at ten. The method takes Tor and stops. The route is Quay, Bell, Dune, Tor, nine kilometres.

Now the reason it was safe to stop. Because the estimate never exceeds the truth, a state's total is a lower bound on the cost of any complete route through it. When Tor was taken at nine, the only other frontier state, Cove, had a total of ten, so every route through Cove must cost at least ten. No route anywhere can beat nine, and Cove never needed exploring. That is the whole guarantee: with an admissible estimate, the first time the goal is taken from the frontier, its route is optimal.

It also shows the usual mistake, which is to stop when the goal is first placed on the frontier. In step two the goal appeared with a route of eleven, and a method that stopped there would have returned the worse route. The goal must wait its turn like every other state, until its total is the lowest.

Now a check. Suppose a careless estimate said Dune was eight kilometres from Tor instead of four. Keep everything else the same and run the steps. What route does the method return? Answer before going on.

After Quay, the frontier holds Bell at eight and Cove at ten. After Bell, it holds Cove at ten, Tor at eleven, and Dune at five plus eight, thirteen. Cove is taken next; reaching Dune through it would cost six, worse than five, so nothing improves. Then Tor is taken at eleven, and the method stops with the eleven-kilometre route through Bell. One overestimate hid the nine-kilometre route behind an inflated total. Admissibility is not a technicality; it is exactly what the proof of optimality uses.

Two refinements are worth knowing. If the estimate is also consistent, meaning it never drops by more than the cost of a single step, then each state is taken from the frontier at most once, which keeps the method simple and fast. Straight-line distance is consistent as well as admissible. And because the method holds its whole frontier in memory, very large problems use memory-saving versions, such as iterative deepening applied to the total instead of the depth, introduced by Richard Korf in 1985.

Better estimates mean less work. The method must examine every state whose total falls below the cost of the best route, so higher estimates, still never above the truth, push more states above that line and leave them unexplored.

You can now compute the total for any frontier state, trace the method by hand including replaced entries, explain why its stopping rule is safe, and show how an overestimate breaks it.

## Key ideas

- A-star scores each frontier state by its cost so far plus an estimate of the cost to go, and always takes the state with the lowest total.
- With an admissible estimate, a state's total is a lower bound on the cost of any complete route through it.
- The method may stop only when the goal is taken from the frontier, not when it is first placed there; in the worked map the goal first appeared at eleven kilometres, but the best route was nine.
- When the goal is taken with a total no greater than every other frontier total, no unexplored route can be cheaper, so its route is optimal.
- An overestimate breaks the guarantee: raising one estimate from four to eight made the method return eleven kilometres instead of nine.

# Heuristics and Informed Search

In 1945 the mathematician George Pólya published How to Solve It, a short book on the methods people use to find solutions nobody has shown them. It revived an old name for that study: heuristic, from the Greek verb meaning to find, the root of Archimedes' cry of eureka. In artificial intelligence the word took on a precise meaning. A heuristic is a function that estimates, for any state, the cost of the cheapest route from that state to a goal. The blind methods of the previous lesson have no such estimate. How much can a good guess save, and how can a guess mislead?

The simplest way to use a heuristic is greedy best-first search: from the frontier, always take the state with the lowest estimate, the one that looks closest to the goal. It ignores what the route has cost so far. That can be very fast. It can also go wrong.

Here is the worked case, a made-up road map with distances in kilometres. You start in Port and want to reach Vale. From Port, one road runs four kilometres to Ford and another five kilometres to Mill. From Mill a road runs eight kilometres to Vale. From Ford the road must swing upriver, seven kilometres to Pass and then five more to Vale. The heuristic is straight-line distance to Vale: six kilometres from Ford, seven from Mill and four from Pass.

Step one: from Port the frontier holds Ford, estimate six, and Mill, estimate seven. Greedy search takes Ford, which looks closer.

Step two: from Ford it adds Pass, estimate four, which now looks closest of all, and takes it.

Step three: from Pass it reaches Vale and stops. The route is Port, Ford, Pass, Vale: four plus seven plus five, sixteen kilometres.

Step four: compare with the best route. Port, Mill, Vale is five plus eight, thirteen kilometres. Greedy search was misled because Ford is close to Vale as the crow flies but far from it by road, with the river in between.

Blind uniform-cost search, which takes the frontier state with the lowest cost so far, would find the thirteen-kilometre route, but only after trying Ford, Mill and Pass in turn. On a map of thousands of towns, that blind spread in every direction becomes expensive. The cure is to add the cost so far to the estimate of the cost to go, which is the method of the next lesson, and what makes that cure trustworthy is a property of the heuristic itself.

A heuristic is admissible if it never overestimates the true cheapest cost to the goal. Straight-line distance is admissible for road travel for a simple reason: no road between two points can be shorter than the straight line between them. Check it on the map. From Ford the true road distance is twelve kilometres and the estimate six; from Mill the truth is eight and the estimate seven; from Pass, five and four. Every estimate is at or below the truth.

Where do admissible heuristics come from? The most reliable source is relaxation. Remove a rule of the problem, solve the easier problem exactly, and use its cost as the estimate. Straight-line distance is the exact cost of the relaxed problem in which you may travel off the roads. Because the relaxed problem has fewer restrictions, its best solution can only be as cheap as the real one or cheaper, so the estimate never overshoots. Relaxing a sliding-tile puzzle by letting tiles slide through one another gives, in the same way, the familiar count of how many rows and columns each tile is from its home square.

Admissibility alone does not make a heuristic useful. An estimate of zero for every state is admissible, and it gives no guidance at all. Among admissible heuristics, the larger is better: an estimate closer to the truth, while never above it, lets a search rule out more states. There is a cost on the other side too. A heuristic is computed for every state the search touches, so an accurate estimate that is slow to compute can lose to a rougher one that is quick.

Now a check. A colleague proposes a bolder estimate for the map: twice the straight-line distance. Is it admissible? Answer before going on.

No. At Mill, twice the straight-line distance is fourteen kilometres, but the true road distance is only eight. An estimate that can exceed the truth may make a good route look worse than it is, and a search that relies on it may pass over the best route.

The usual mistake is to think that any heuristic makes search both faster and correct. Used greedily, as in the worked case, a heuristic can be fast and wrong. A heuristic that overestimates can be wrong even when combined with the cost so far. Correctness comes from how the estimate is used and from admissibility; speed comes from how close the estimate is to the truth. Keeping those two questions separate is most of the skill of designing informed search.

You can now define a heuristic, trace greedy best-first search and say why it fails, test a heuristic for admissibility, and build one by relaxing a problem.

## Key ideas

- A heuristic estimates, for any state, the cost of the cheapest route from that state to a goal.
- Greedy best-first search always takes the state with the lowest estimate and ignores the cost so far, so in the worked map it returned sixteen kilometres instead of thirteen.
- An admissible heuristic never overestimates the true remaining cost, and straight-line distance qualifies for road travel because no road is shorter than a straight line.
- Solving a relaxed problem, with a rule removed, gives an admissible heuristic because the easier problem's best cost cannot exceed the real one.
- Among admissible heuristics, the one closer to the true cost rules out more states, provided it is cheap enough to compute.

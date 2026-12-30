# Trade-Off Analysis and System Optimization

The made-up county's creek level warning station needs something to hold its radar sensor, solar panel and enclosure above the water. Steel is cheapest and stiffest. Aluminum is lighter and does not rust. Fiberglass is lightest of all and easiest to install by hand. No option wins on everything, and that is normal: improving one quality usually costs another. How does a team choose in a way it can explain and defend?

Trade-off analysis compares options against several criteria at once. Its rules matter more than its arithmetic. Constraints come first, because a constraint is a must, not a preference, and any option that breaks one is out whatever its other merits. Criteria and their weights are agreed before anyone scores the options, so nobody can tune the weights to favor a favorite. Every score has a written basis. And the result is tested for sensitivity, to see whether a reasonable change in weights would change the winner. System optimization means finding the best balance across the whole station, not the best possible pole on its own.

Step one, screen against constraints. The team had also considered mounting everything on the bridge rail at the crossing. But at a low-water crossing the rail itself goes under in a flood, so that option fails the basic requirement of surviving the event it warns about. It is screened out before scoring. A second constraint ties to the pole model in Modeling System Subcomponents and Interactions: the support shall have a factor of safety of at least two against the design wind. That is not traded. All three remaining options meet it.

Step two, criteria and weights. Agreed in advance with the road department, they are cost at forty percent, ease of installation at thirty percent, stiffness at twenty percent and durability at ten percent. Stiffness matters because the radar measures distance down to the water. If the pole sways in wind, the reading wobbles, and that wobble eats into the two-centimeter accuracy allowance that the threshold calculation depended on.

Step three, scores from one to five, each with a basis. Steel scores five for cost, two for installation, because it needs a truck-mounted crane, five for stiffness, and three for durability, since it relies on galvanizing. Aluminum scores three, four, three and four. Its stiffness score reflects a modulus of about seventy gigapascals against steel's two hundred, so a pole of the same size bends about three times as far. Fiberglass scores two, five, two and five. Its modulus of typically about twenty gigapascals makes it far more flexible unless it is made much thicker.

Step four, totals. Steel gets forty percent of five, thirty percent of two, twenty percent of five and ten percent of three, which adds to three point nine. Aluminum gets one point two, one point two, six tenths and four tenths, adding to three point four. Fiberglass gets eight tenths, one point five, four tenths and five tenths, adding to three point two. On these weights, steel wins clearly.

Step five, ask what the win depends on. Steel's lead comes mostly from cost, the heaviest weight, and is held back by installation. If the county values installation more, the order could change. Before deciding, the team runs the totals again with other weights the road department considers reasonable.

Here is the usual mistake. Teams treat the weighted total as an objective truth, report it to one decimal place, and never test whether it depends on a weight someone chose in a meeting. A worse version sets the weights after seeing the scores, which turns the method into a disguise for a decision already made. And some teams trade away a constraint, accepting a weaker pole because it scores well elsewhere.

Now a check. The road department explains that its crews have no crane and must install stations by hand, so it proposes cost at twenty percent, installation at fifty, stiffness at twenty and durability at ten. What are the new totals, and what should the team conclude? Answer before going on. Steel scores three point three, aluminum three point six, and fiberglass three point eight. The ranking reverses. The team should not just announce fiberglass. The decision clearly turns on installation, so it looks for an option that fixes steel's weakness, such as a steel pole made in two sections light enough for two people. It then checks that fiberglass, if chosen, keeps sway within the accuracy allowance.

A good trade study therefore ends with more than a winner. It records the constraints, the weights and who agreed them, the basis of every score, and which assumptions would change the answer. This record matters because the station will be maintained for years by people who were not in the room. The method extends the Pugh matrix from Conceptual Design and Solution Generation with explicit weights, and its written basis is the kind of explanation taught in Communicating Technical Decisions Clearly.

You can now separate constraints from criteria, fix weights before scoring, compute weighted totals, and test whether a decision survives reasonable changes in priorities.

## Key ideas
- A constraint must be met and is never traded, so any option that breaks one is removed before scoring.
- Criteria weights should be agreed before options are scored, and every score should have a written basis.
- A weighted total multiplies each score by its weight and adds the results, here giving steel three point nine against aluminum's three point four.
- Sensitivity analysis reruns the totals with other reasonable weights to see whether the winner changes.
- When a ranking flips under reasonable weights, the team should look for an option that removes the deciding weakness.

# Rule Based Expert Systems

In 1980 Digital Equipment Corporation began using a program to configure orders for its Vax computers. A Vax system was sold as many separate components, cabinets, memory boards, disk drives and cables, and a salesperson's order could easily be incomplete or impossible to assemble. The program, later named XCON, was written by John McDermott of Carnegie Mellon University as a large set of if-then rules, and it checked and completed orders that had previously needed human specialists. It became one of the first expert systems to earn its keep in daily business. How does a pile of if-then rules act like an expert?

An expert system has three parts. The knowledge base holds rules of the form if these conditions hold, then conclude or do this, each a small piece of a specialist's know-how. The working memory holds the facts of the case at hand: this patient, this order, this fault. The inference engine is a general program that knows nothing about the subject. It repeats one cycle: find every rule whose conditions match the facts in working memory, choose one, and fire it, adding its conclusion to working memory. The rules that match at a given moment form the conflict set, and the engine's way of choosing among them is called conflict resolution.

The separation is the point of the design. The expertise sits in the rules, which a specialist can read and an engineer can change without touching the engine, and one engine can run rules about computers, chemistry or medicine.

Here is the worked case, a made-up houseplant adviser with four rules. Rule one: if the leaves are yellow and the soil is wet, conclude that the plant is overwatered. Rule two: if the plant is overwatered and the pot has no drainage hole, advise repotting into a pot with a hole. Rule three: if the leaves are yellow and the soil is dry, conclude that the plant is underwatered. Rule four: if the plant is overwatered, advise letting the soil dry out. The engine resolves conflicts by preferring the rule with more conditions, on the reasoning that a more specific rule fits the case more closely, and each rule fires at most once. The facts are yellow leaves, wet soil and no drainage hole.

Step one: match. Only rule one's conditions hold. It fires, and working memory gains the fact that the plant is overwatered.

Step two: match again. Now rules two and four both match. Rule two has two conditions and rule four has one, so rule two fires: advise repotting.

Step three: match again. Rule four still matches and has not yet fired, so it fires: advise letting the soil dry.

Step four: match again. Nothing new can fire, so the engine stops with two pieces of advice, in that order.

Step five: explain. Asked how it reached the repotting advice, the system replays its chain. Rule two fired because the plant was overwatered and the pot had no hole, and rule one had judged the plant overwatered because the leaves were yellow and the soil wet. This explanation facility was a major selling point, because users could check the reasoning, and it comes almost free with the design.

Now a check. Run the same four rules on different facts: yellow leaves, dry soil, no drainage hole. What does the system conclude, and what advice does it give? Answer before going on.

Rule three fires and concludes that the plant is underwatered. Then nothing else matches, so the system stops with a diagnosis and no advice at all, because nobody wrote a rule for what to do about underwatering. The system does not know what it does not know.

That answer shows the first weakness of rule-based systems, their brittleness. They are confident inside the cases their authors foresaw and silent, or wrong, outside them. The second weakness is the effort of building them. Getting rules out of an expert's head, called knowledge acquisition, proved slow, because experts know far more than they can put into words, and rules gathered in interviews often contradicted one another. The difficulty became known as the knowledge acquisition bottleneck. The third is maintenance. XCON grew to thousands of rules, and keeping them consistent as the product line changed needed a staff of its own.

The commercial boom in expert systems during the early 1980s ended in a bust late in the decade, when the specialized computers built to run such software lost their market to cheaper general-purpose machines. Rule systems did not disappear. They survive in business rules engines, tax software and product configurators, wherever knowledge is stable and decisions must be explained.

The usual mistake is to think that adding a correct rule can only make a system better. Rules interact through conflict resolution and through the facts they add or remove. Suppose someone adds a rule with three conditions: if the plant is overwatered, the pot has no drainage hole and the plant is a cactus, then replace the conclusion overwatered with the sharper conclusion root rot. For a cactus in the worked case, this rule would win at step two, and neither piece of advice would ever appear, including the repotting that root rot most needs. Every new rule must be tested against the cases the old rules already handled.

You can now name the three parts of an expert system, run its match, choose and fire cycle by hand, produce its explanation, and say why such systems are brittle and costly to maintain.

## Key ideas

- An expert system separates a knowledge base of if-then rules, a working memory of case facts, and a general inference engine.
- The engine repeats a cycle: find the rules whose conditions match, choose one by conflict resolution, and fire it to add a fact or an action.
- In the houseplant case, preferring the rule with more conditions made the repotting advice fire before the advice to let the soil dry, and the chain of fired rules served as the explanation.
- Expert systems are brittle outside the cases their authors foresaw, as the missing advice for underwatering showed.
- Knowledge acquisition from experts was slow and contradictory, and large rule bases such as XCON's needed constant maintenance.

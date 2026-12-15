# Expected Value and Decision Trees

Imagine a city council deciding whether to spend money on a flood barrier. Floods are rare, but when they come, they are ruinous. The barrier is costly, and it might never be needed. How should anyone choose? A gut feeling is not much help. Logic offers something better: a way to weigh how likely each outcome is against how much each outcome matters.

In the last lesson, you learned to update a probability when new evidence arrives. Bayes theorem tells you what to believe. This lesson asks a different question: given what you believe, what should you do? Beliefs alone do not settle action. A one percent chance of disaster may deserve more attention than a fifty percent chance of a minor annoyance.

To handle this, we need a second ingredient beside probability. That ingredient is utility. Utility is a measure of how good or bad an outcome is for the person deciding. Money is the easiest stand-in, because it comes in numbers. But utility can also stand for health, time, safety, or anything people care about, so long as we can compare outcomes by how much they matter.

Now we can define the central idea. Expected value is the average result you would get if you could repeat a decision many times. To compute it, take each possible outcome, multiply its value by its probability, and add the results together. Notice the pattern. Each outcome is weighted by its chance, so likely outcomes count for more, and unlikely ones count for less.

Here is a worked example. Suppose a game costs you two dollars to play. A fair coin is flipped. If it lands heads, you win five dollars. If it lands tails, you win nothing. The chance of heads is one half. So half of the time you gain five dollars, and half of the time you gain nothing. The expected winnings are two dollars and fifty cents. Subtract the two dollar cost, and the expected net value is fifty cents. Played many times, you would come out ahead.

Complicated choices have several stages, and expected value alone gets tangled. That is where a decision tree helps. A decision tree is a map of choices and chances, drawn as branches. You start at a choice point, where you decide. Each option leads to a chance point, where the world decides. Each branch from a chance point carries a probability, and each end carries a value.

Return to the flood barrier, with invented round numbers for illustration. Suppose the barrier costs ten million dollars. Suppose the chance of a damaging flood this decade is five percent, and such a flood would cause two hundred million dollars in damage without the barrier, but none with it. Without the barrier, the expected loss is five percent of two hundred million, which is ten million dollars. With the barrier, the cost is ten million for certain. On this arithmetic the options tie.

That tie teaches something important. The numbers do not decide for you. They show you where the decision hangs. If the flood probability were eight percent, the barrier would clearly win. If it were two percent, the barrier would lose. So a good analyst asks how sensitive the answer is to the estimates, and checks the estimates against evidence, using the Bayesian habits you have already practiced.

Expected value also has limits, and philosophers and economists have said so plainly. One famous puzzle, the St. Petersburg game, offers a payoff with an infinite expected value, yet almost no one would pay much to play it. One response is that people value extra money less and less as they gain more, so utility is not the same as dollars. Another concern is risk: a single catastrophic loss may be unrecoverable, so averaging over many repeated trials misleads when you only get one trial. Thinkers disagree about how much to adjust for this.

So the method has two parts. List the outcomes, estimate their probabilities and their utilities, and compute the weighted average. Then examine your assumptions honestly. Done well, this turns a vague worry into a clear argument whose premises can be questioned. And questioning premises leads naturally to the next lesson. When two things happen together, what tells us that one caused the other? That is the problem of telling correlation from causation.

## Key ideas

- Utility measures how much an outcome matters to the decider, and it combines with probability to guide rational choice.
- Expected value is found by multiplying each outcome's value by its probability and adding the results.
- A decision tree maps choice points and chance points so that multistage decisions can be worked out step by step.
- Close results show that conclusions depend on estimates, so test how sensitive the answer is to your assumptions.
- Expected value has limits, such as diminishing value of money and one-time catastrophic risks, and thinkers disagree about how to adjust for them.

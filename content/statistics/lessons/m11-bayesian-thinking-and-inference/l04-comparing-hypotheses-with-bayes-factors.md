# Comparing Hypotheses with Bayes Factors

In 1939 the Cambridge geophysicist Harold Jeffreys, who in 1926 had argued that the Earth's core is liquid, published a book called Theory of Probability. It set out to rebuild scientific inference on Bayesian lines, and one of its central tools answers a question a p-value never asks: by how much should this evidence shift us between two hypotheses? The tool is a ratio now called the Bayes factor, and Jeffreys offered a scale for reading it.

Start from the first lesson of this module. Each hypothesis's posterior is its prior times its likelihood, divided by a common total. Now divide one hypothesis's posterior by the other's. The common total cancels, and what remains is a short rule. The posterior odds of the first hypothesis against the second equal the prior odds times the ratio of the likelihoods. That ratio, the probability of the observed data under the first hypothesis divided by the probability of the same data under the second, is the Bayes factor. Odds, as module nine defined them, compare two probabilities: odds of three to one mean three times as probable.

The rule splits the problem cleanly. The prior odds hold what you believed before. The Bayes factor holds what the data say, and only the data. A Bayes factor of one means the data were equally probable under both hypotheses and should change nothing.

Here is a worked case with made-up numbers. A board-game maker learns that a faulty mold produced some dice that land on six half the time. About one die in twenty came from that mold. A shop owner rolls one suspect die six times and gets three sixes.

Step one: the two hypotheses. Under the fair hypothesis, a six comes up with probability one sixth. Under the loaded hypothesis, with probability one half.

Step two: the likelihoods. Any particular order of three sixes and three other faces has probability one sixth cubed times five sixths cubed under the fair hypothesis, which is one hundred twenty-five divided by 46,656, about point zero zero two seven. Under the loaded hypothesis it is one half to the sixth power, one sixty-fourth, about point zero one five six. Both should be multiplied by the twenty possible orders, but that count is the same for both, so it cancels from the ratio.

Step three: the Bayes factor. Dividing the loaded likelihood by the fair one gives about five point eight. Three sixes in six rolls are nearly six times as probable from a loaded die as from a fair one. On Jeffreys's scale, a factor below about three is barely worth mentioning, about three to ten is substantial, ten to about thirty is strong, about thirty to one hundred is very strong, and above one hundred is decisive. This is substantial evidence.

Step four: the prior odds. With one die in twenty loaded, the prior odds of loaded against fair are one to nineteen.

Step five: the posterior odds. Five point eight divided by nineteen is about point three one, roughly three to ten. The probability that the die is loaded is now about point two three. The evidence raised it more than fourfold, yet the die is still more likely fair, because loaded dice were rare to begin with.

Step six: the p-value for comparison. Assuming the die is fair, the probability of three or more sixes in six rolls is about point zero six two. That is not significant at the point zero five level.

Notice what each number used. The p-value looked only at the fair hypothesis and added in results more extreme than the one observed, four, five or six sixes. The Bayes factor looked at both hypotheses and only at the data actually seen. They answer different questions, so they need not agree.

The usual mistake is to read the Bayes factor as the posterior odds and announce that the die is now nearly six to one likely to be loaded. That ignores the prior odds, and it is the base rate neglect of module three in a new form. A Bayes factor says how much to move, not where you end up.

One complication matters in practice. Here each hypothesis named a single probability of a six. If the second hypothesis said only that the die is biased by some unknown amount, its probability for the data becomes an average of the likelihood over a prior for that amount, called the marginal likelihood. The Bayes factor then depends on that prior, and a very spread-out prior lowers the average and penalizes the vaguer hypothesis.

Your turn. The shop owner rolls the same die six more times and gets no sixes at all. What is the Bayes factor for this new batch, and which hypothesis does it favor? Answer before going on.

Under the fair hypothesis, six non-sixes have probability five sixths to the sixth power, about point three three five. Under the loaded hypothesis, one half to the sixth power, about point zero one five six. The ratio is about twenty-one in favor of the fair hypothesis. Bayes factors from independent batches multiply, so all twelve rolls together give five point eight divided by twenty-one, about point two seven, or roughly three point seven to one for fair. The posterior probability of a loaded die falls to about one and a half percent.

You can now compute a Bayes factor for two simple hypotheses, turn prior odds into posterior odds, and explain why a Bayes factor is not a p-value.

## Key ideas

- The Bayes factor is the probability of the observed data under one hypothesis divided by its probability under another.
- Posterior odds equal prior odds times the Bayes factor, so the Bayes factor carries the evidence of the data and nothing else.
- In the made-up dice case, three sixes in six rolls give a Bayes factor of about five point eight for loaded over fair, but prior odds of one to nineteen leave the probability of loaded at only about point two three.
- A p-value uses one hypothesis and results more extreme than those observed, while a Bayes factor compares two hypotheses on the observed data alone.
- When a hypothesis allows a range of parameter values, its likelihood is averaged over a prior for them, so the Bayes factor depends on that prior.

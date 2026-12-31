# Estimating a Proportion the Bayesian Way

In his Philosophical Essay on Probabilities of 1814, Pierre-Simon Laplace posed a question that sounds like a joke. Suppose the sun has risen every day for five thousand years, which he counted as 1,826,213 days. What is the probability that it rises tomorrow? His answer was odds of 1,826,214 to one. He added at once that anyone who understood the laws that govern the sun would be far more certain; his number described a reasoner who knew nothing but the count. Where does such an exact figure come from? From a Bayesian estimate of an unknown proportion.

The previous lesson updated a few competing explanations. An unknown proportion, such as the share of seeds in a batch that will sprout, can take any value from zero to one, so the prior must spread belief over all of those values at once. The usual tool is the beta distribution. It is a family of density curves on the stretch from zero to one, set by two positive numbers called its shape numbers, often named alpha and beta. Its height at any proportion is proportional to the proportion raised to the first shape number minus one, times one minus the proportion raised to the second shape number minus one. Its mean is the first shape number divided by the sum of the two. When both shape numbers are one, the curve is flat, the uniform density of module four. Larger shape numbers pile the belief more tightly around the mean.

Why this family? Look at the likelihood. If seeds sprout independently, the probability of one particular sequence of sprouts and failures is the true proportion raised to the number of sprouts, times one minus the proportion raised to the number of failures. That has the same form as the beta curve, so multiplying prior by likelihood, as Bayes' theorem demands, simply adds the powers. So the posterior is another beta distribution: add the number of successes to the first shape number and the number of failures to the second. The shape numbers behave like counts of earlier successes and failures, and their sum says how many observations the prior is worth.

Here is a worked case with made-up numbers. A grower is testing a new batch of tomato seeds.

Step one: the prior. Earlier batches from this supplier sprouted about four times in five. The grower encodes that as a beta prior with shape numbers eight and two. Its mean is eight divided by ten, point eight, and it is worth ten seeds of evidence.

Step two: the data. The grower plants ten seeds, and five sprout. The sample proportion is one half.

Step three: the update. Adding five sprouts to eight and five failures to two gives a beta posterior with shape numbers thirteen and seven.

Step four: the posterior mean. Thirteen divided by twenty is point six five.

Step five: check it as a balance. The posterior mean is a weighted average of the prior mean and the sample proportion, each weighted by the number of seeds it is worth. The prior is worth ten seeds and the data are worth ten, so the posterior mean sits halfway between point eight and point five, at point six five.

Now Laplace's sunrise. He used a flat prior, the beta with shape numbers one and one, worth just two observations. After some number of successes in some number of trials, the posterior mean is the number of successes plus one, divided by the number of trials plus two. This is called Laplace's rule of succession. With every one of 1,826,213 days a success, the probability of another is 1,826,214 divided by 1,826,215. The chance of failure is one part in 1,826,215, which is odds of 1,826,214 to one. Laplace's warning stands: the flat prior pretends to know nothing about suns.

The usual mistake is to judge a prior by its mean alone. A beta prior with shape numbers eighty and twenty also has a mean of point eight, but it claims the evidence of one hundred seeds. Feed it the same five sprouts in ten, and the posterior shape numbers are eighty-five and twenty-five, with a mean of eighty-five divided by one hundred ten, about point seven seven. The data barely move it. Both priors agree about the likely value; they disagree about how sure to be. So the honest question when choosing a prior is not only what value past experience suggests, but how many observations of this batch that experience is really worth.

Your turn. Starting from the posterior with shape numbers thirteen and seven, the grower plants forty more seeds, and twenty sprout. What is the new posterior, and what is its mean? Answer before going on.

Add twenty sprouts and twenty failures to get shape numbers thirty-three and twenty-seven. The mean is thirty-three divided by sixty, point five five. As a check, the original prior was worth ten seeds at point eight, and all the data together are fifty seeds at point five. Ten times point eight is eight, fifty times point five is twenty-five, and thirty-three divided by sixty is point five five. The prior's share of the weight has fallen from one half to one sixth. With enough data, any prior that does not rule values out ends up mattering little.

You can now update a beta prior with successes and failures, compute the posterior mean, and read it as a balance between prior and data.

## Key ideas

- A beta distribution with two positive shape numbers describes belief about a proportion, and its mean is the first shape number divided by their sum.
- A beta prior combined with independent successes and failures gives a beta posterior: add the successes to the first shape number and the failures to the second.
- The posterior mean is a weighted average of the prior mean and the sample proportion, weighted by how many observations each is worth.
- In the made-up seed case, a prior with shape numbers eight and two and five sprouts in ten seeds give a posterior with shape numbers thirteen and seven and a mean of point six five.
- A flat prior gives Laplace's rule of succession, successes plus one over trials plus two, and two priors with the same mean can differ greatly in how far data move them.

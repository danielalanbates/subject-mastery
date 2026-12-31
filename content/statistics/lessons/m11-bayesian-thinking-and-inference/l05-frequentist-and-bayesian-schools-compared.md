# The Frequentist and Bayesian Schools Compared

The English translation of Bruno de Finetti's Theory of Probability, published in 1974, opens its preface with a sentence in capital letters: probability does not exist. The Italian mathematician did not mean that probability theory is useless. He meant that probability is not a physical property of a coin or a die, the way mass is. It is a person's degree of belief, which must obey the rules of probability to hang together. Most frequentist statisticians would answer that probability exists perfectly well: it is the long-run relative frequency of module three. What follows from that difference?

The first real disagreement is what may carry a probability. For the frequentist school, probability belongs to repeatable processes, so it attaches to data and to procedures. A parameter, such as the true share of late ferry crossings, is a fixed unknown number and has no probability distribution. The school's tools follow: confidence intervals, p-values, and error rates that hold over repeated samples. Its founders include Ronald Fisher, Jerzy Neyman and Egon Pearson; Fisher, like Galton and Karl Pearson before him, also promoted eugenics. In 1925 Fisher wrote that the theory of inverse probability, as Bayesian reasoning was then called, rests on an error and should be rejected entirely. For the Bayesian school, anything uncertain can carry a probability, including a parameter or a hypothesis. Its tools are this module's priors, posteriors, credible intervals and Bayes factors.

The second disagreement is where priors come from. Bayesians themselves take several positions. Subjective Bayesians, following de Finetti and Leonard Savage, let the prior express informed judgment, as the seed grower did with an earlier record. Objective Bayesians, following Harold Jeffreys, seek default priors chosen by rule, meant to let the data speak. Many applied workers now use weakly informative priors, which only rule out absurd values, and they rerun the analysis with other priors to see whether the conclusion survives. The frequentist objection is that science should not depend on anyone's beliefs. The Bayesian reply is that frequentist methods also rest on choices, and that some of those choices seem beside the point.

Here is a worked case with made-up numbers. Two engineers test a robot arm that picks parcels from a bin, asking whether it succeeds more than half the time. The null hypothesis is a success rate of one half. Both watch the same trials: five successes, then a failure.

Step one: the first engineer had planned exactly six trials. Assuming a rate of one half, the probability of five or more successes in six is seven sixty-fourths, about point one one. Not significant.

Step two: the second engineer had planned to stop at the first failure. The result at least as extreme is that the first failure comes on the sixth trial or later, which needs the first five trials all to succeed. That probability is one thirty-second, about point zero three one. Significant at the point zero five level.

Step three: the Bayesian view. Under either plan, the probability of this exact sequence is the success rate to the fifth power times one minus the success rate. The plan changes only a constant multiplier that cancels from the posterior. With a flat prior, both engineers get a beta posterior with shape numbers six and two. The posterior probability that the rate exceeds one half is fifteen sixteenths, about point nine four, for both.

Step four: the two defenses. Frequentists say the plan is part of the experiment. An engineer free to stop whenever the results looked good would raise the false positive rate well above five percent, and an error rate can only be computed for a stated plan. Bayesians say the evidence lies in the data actually observed, not in intentions that might have been different. The principle that only the likelihood of the observed data should matter is called the likelihood principle, and the two schools divide over it.

The usual mistake is to think the schools disagree about Bayes' theorem. Every statistician accepts the theorem; module three used it on screening tests with no controversy, because there the base rate was a known frequency. The dispute is whether the theorem may be applied to a fixed parameter or a hypothesis, and where the prior comes from when no frequency supplies it. A second mistake is to call one school objective and the other subjective. A significance level, a stopping plan and a choice of model are judgments too.

Your turn. With a flat prior, what posterior mean does each engineer get for the success rate? Answer before going on.

Both get the same answer, because both have the same posterior with shape numbers six and two. Its mean is six divided by eight, point seven five. That is Laplace's rule of succession from earlier in this module: five successes plus one, over six trials plus two.

In practice the two schools divide the work rather than the world. Confirmatory drug trials judged by regulators are mostly frequentist, with error rates fixed in advance. Bayesian methods are common where earlier evidence must be combined with new data: the search for the Air France wreck, spam filters, and medical device trials. The United States Food and Drug Administration issued guidance on Bayesian methods for device trials in 2010. Since the 1990s, computer simulation has made Bayesian models practical at large scale. Many statisticians use both, and with plenty of data and a mild prior the numbers usually agree.

You can now state each school's meaning of probability, explain why priors are contested, and show how a stopping plan divides them.

## Key ideas

- Frequentists define probability as long-run relative frequency, so a fixed parameter has no probability distribution, while Bayesians treat probability as a coherent degree of belief that can attach to parameters and hypotheses.
- Both schools accept Bayes' theorem; they disagree about applying it to parameters and about how priors should be chosen.
- Priors may be subjective, objective by rule, or weakly informative, and a careful Bayesian analysis checks whether the conclusion survives other reasonable priors.
- Five successes then a failure give a p-value of about point one one if six trials were planned but about point zero three one if the plan was to stop at the first failure, while the Bayesian posterior is the same under both plans.
- Frequentist methods dominate regulated confirmatory trials and routine testing, and Bayesian methods are common where earlier evidence must be combined with new data.

# Bayesianism and Probabilistic Reasoning

Imagine you open a letter from a clinic and read that a screening test for a rare disease has come back positive.

In the previous lesson we examined how rational agents should react when equally informed peers disagree. That discussion left open the question of whether there is a precise rule for changing the strength of a belief when new data arrive. Bayesianism offers such a rule by treating degrees of belief, often called credences, as probabilities that obey the calculus of chance.

Bayesianism holds that a rational agent assigns a prior probability to each hypothesis before seeing fresh evidence. The likelihood is the probability of observing the evidence if the hypothesis is true. Bayes' theorem combines the prior and the likelihood to produce the posterior probability, which is the updated credence after the evidence is taken into account. In words, the posterior is proportional to the prior times the likelihood.

An equivalent formulation uses odds. The prior odds of a hypothesis are the ratio of its prior probability to the probability of its negation. The likelihood ratio, sometimes called the Bayes factor, is the ratio of the likelihood of the evidence under the hypothesis to the likelihood under its negation. Multiplying the prior odds by the likelihood ratio yields the posterior odds, from which the posterior probability follows directly.

Return to the medical test. Suppose the disease affects one person in ten thousand. The test correctly identifies the disease ninety nine percent of the time when it is present, and it incorrectly signals disease one percent of the time when the disease is absent. The prior probability of having the disease is therefore one in ten thousand. The likelihood of a positive result given the disease is ninety nine percent. The likelihood of a positive result given no disease is one percent. Applying Bayes' theorem yields a posterior probability of roughly one percent. Even with a positive result, the chance that you actually have the disease remains low because the disease is so rare. This calculation shows how a high accuracy test can still leave most positive results as false alarms when the prior is very small.

A second illustration comes from email filtering. The prior probability that any incoming message is spam might be twenty percent. Certain words such as free or winner appear in eighty percent of spam messages but only five percent of legitimate mail. Updating on the presence of those words raises the posterior probability of spam to eighty percent, justifying automatic diversion to a junk folder.

Critics point out that the choice of prior can be subjective, and that different reasonable priors can lead to different posteriors. Objective Bayesians reply that principles such as indifference or maximum entropy can single out a unique prior in many problems. Defenders also note that repeated updating on shared evidence tends to wash out initial differences, a phenomenon known as convergence.

A classic coherence argument, the Dutch book theorem, shows that any system of credences violating the probability axioms can be exploited for a guaranteed loss in a series of bets. This result ties Bayesian rationality to decision theory: if your credences are not probabilities, a clever bookie can construct a set of wagers that you will accept but that ensures you lose money no matter what happens.

The problem of old evidence asks how Bayesian conditionalization can explain why data already known with certainty before a hypothesis is formulated can still confirm that hypothesis, since updating on evidence with probability one leaves the prior unchanged. Bayesian responses include evaluating what the probability would have been before learning the evidence, or distinguishing between logical learning, deriving new consequences of a theory, and empirical learning, acquiring fresh observations. Both moves preserve the formal machinery while addressing the intuitive worry.

The Bayesian framework also clarifies the peer disagreement problem. If two agents share a common prior and likelihood model yet arrive at different posteriors—because they hold different private evidence or suspect a calculation error—learning a peer's posterior gives each new information to update on. Under results such as Robert Aumann's agreement theorem, iteratively updating on one another's posteriors can drive rational agents toward consensus.

Next we will turn from formal updating rules to the habits of mind that make good reasoning possible, exploring virtue epistemology and intellectual character.

## Key ideas
- Bayesianism treats degrees of belief as probabilities that are updated by Bayes' theorem when new evidence arrives.
- The prior probability captures background knowledge before seeing the data, and the likelihood measures how well the evidence fits the hypothesis.
- Coherence arguments such as the Dutch book show that any system of credences violating the probability calculus can be exploited for sure loss.
- The framework also models rational responses to peer disagreement by treating a peer's judgment as additional evidence.

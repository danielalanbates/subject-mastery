# Probability and Bayesian Thinking

To describe your uncertainty about thirty yes-or-no facts completely, in the most direct way, you would need a probability for every combination of them: just over a billion numbers, a count that doubles with each fact you add. That arithmetic is one reason many researchers in the 1970s judged probability too costly for artificial intelligence. In 1988 Judea Pearl's book Probabilistic Reasoning in Intelligent Systems showed how to avoid most of those numbers, and in 2011 Pearl received the Turing Award, partly for that work. What makes probability the right way to reason under uncertainty, and how can a machine afford it?

Probability measures a degree of belief on a scale from zero, impossible, to one, certain, with rules that keep beliefs consistent with one another. The central rule for learning from evidence is Bayes' theorem. In words: your belief in a hypothesis after seeing evidence is proportional to your belief before, times how likely that evidence would be if the hypothesis were true. The belief before is the prior, the chance of the evidence under each hypothesis is the likelihood, and the belief after is the posterior. Unlike the certainty factors of the previous lesson, this rule uses the starting rate of each hypothesis, and, as the worked case shows, it makes its independence assumptions explicit.

Here is the worked case, a made-up planetary rover deciding whether the ground ahead is soft sand that could trap it. Orbital maps show that about one patch in five on this plain is soft. The rover has a wheel-slip sensor. On soft sand the sensor reports slip three times in four; on firm ground it falsely reports slip one time in eight.

Step one: picture four hundred patches like this one. By the prior, eighty are soft and three hundred twenty are firm.

Step two: apply the likelihoods. Of the eighty soft patches, three quarters, sixty, would give a slip reading. Of the three hundred twenty firm patches, one eighth, forty, would give one.

Step three: the sensor reports slip. The rover is on one of the hundred patches that give that reading, and sixty of them are soft. The posterior is sixty in a hundred, sixty percent.

Step four: the rover takes a second, independent reading, and again it reports slip. The posterior from step three becomes the new prior. Of the sixty soft patches, three quarters, forty-five, give a second slip; of the forty firm patches, one eighth, five, do. Forty-five out of fifty is ninety percent, and the rover backs away.

Step four shows the habit that suits Bayesian reasoning to machines: each posterior becomes the next prior, so a robot can update its belief after every reading without storing its whole history.

Now a check. Go back to the end of step three, with belief at sixty percent, and suppose the second reading shows no slip. What is the new probability that the patch is soft? Answer before going on.

Thirty percent. Of the sixty soft patches, one quarter, fifteen, give no slip; of the forty firm patches, seven eighths, thirty-five, give no slip. Fifteen out of fifty is thirty percent. Evidence against lowers belief by the same rule by which evidence for raises it.

The usual mistake is to throw away the prior and start from fifty-fifty because it seems neutral. A rover that ignored the orbital map would conclude after one slip reading that the patch is soft with probability about eighty-six percent instead of sixty. Fifty-fifty is not an absence of assumptions; here it is a wrong assumption, that soft and firm ground are equally common. Priors come from somewhere: here from orbital maps, elsewhere from rates measured earlier. When nothing is known, a deliberately broad starting guess is used, and its influence shrinks as readings accumulate.

The word independent in step four carried weight. It means that once we know whether the ground is soft, the first reading tells us nothing more about the second. If both readings came from the same wheel stuck in the same rut, they would not be independent, and multiplying their likelihoods would overstate the evidence, the same double counting that undermined certainty factors.

This is where Pearl's insight enters. Independence that holds once some other fact is known is called conditional independence, and the world is full of it. A Bayesian network links each fact only to the few facts that directly influence it, and each fact needs probabilities only for the combinations of those few. If each of thirty yes-or-no facts depends directly on at most three others, the network needs at most eight numbers per fact, two hundred forty in all, instead of just over a billion. Efficient algorithms then compute any posterior from those numbers.

Probability now runs through the whole field. Many methods in the coming module on machine learning can be read as estimating probabilities from data, and language models, later in the course, assign a probability to each possible next word.

You can now apply Bayes' theorem with counts, chain updates so each posterior becomes the next prior, explain why the prior cannot be dropped, and say how conditional independence makes probabilistic reasoning affordable.

## Key ideas

- Bayes' theorem makes the posterior proportional to the prior times the likelihood of the evidence under each hypothesis.
- In the rover case, a prior of one in five, with slip readings three times in four on sand and one in eight on firm ground, gave sixty percent after one slip reading and ninety percent after two.
- Each posterior becomes the next prior, so a machine can update its belief after every reading without storing its whole history.
- Replacing a real prior with fifty-fifty is a hidden assumption, and in the rover case it inflated sixty percent to about eighty-six.
- Conditional independence lets a Bayesian network for thirty yes-or-no facts use at most two hundred forty numbers, instead of over a billion, when each fact has at most three direct influences.

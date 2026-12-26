# Prior, Likelihood, and Posterior

On the first of June 2009, Air France Flight 447 disappeared over the Atlantic on its way from Rio de Janeiro to Paris, with two hundred twenty-eight people aboard. Floating debris was found within days, but the aircraft lay somewhere on a rugged sea floor about four kilometers down. Three seasons of searching found nothing. The French accident investigators then asked an American firm, Metron, to combine all the evidence into one probability map. Its analysts, led by Lawrence Stone, gave every patch of sea floor a starting probability and lowered it for each search that had covered that patch without success. They lowered it, but not to zero, because a search can miss what is there. In April 2011, about a week after searching resumed, the wreck was found close to the top of the updated map. How much should a probability fall when you look and find nothing?

The answer is Bayes' theorem, which module three met as counting people who test positive. Here it becomes a general rule for updating belief. It needs three ingredients. First, a set of competing explanations, of which exactly one is true: the wreck is in this patch or in that one; a coin is fair or it is not. Second, the prior: the probability of each explanation before the new evidence arrives. Third, the likelihood: for each explanation, the probability of the evidence actually observed, computed as if that explanation were true. The result is the posterior, the probability of each explanation after the evidence.

The rule, said in words, is this. Each explanation's posterior is its prior times its likelihood, divided by the sum of those products over all the explanations. The division only makes the products add to one. So the heart of the theorem is the multiplication: an explanation gains ground when it predicted the evidence better than its rivals did, and it starts from wherever the prior put it.

Here is a worked case with made-up numbers. A kayak has gone missing, and the searchers believe it drifted into one of three bays.

Step one: the priors. From the tides and the last sighting, the searchers put the probability at one half for the north bay, three tenths for the middle bay and one fifth for the south bay.

Step two: the evidence. A boat sweeps the north bay and finds nothing. If the kayak is in the north bay, a sweep spots it four times in five, so it misses with probability one fifth.

Step three: the likelihoods. Under the north bay explanation, the probability of finding nothing is one fifth. Under the middle and south explanations, a sweep of the north bay was certain to find nothing, so each likelihood is one.

Step four: multiply. Prior times likelihood gives one tenth for the north bay, three tenths for the middle and one fifth for the south.

Step five: add and divide. The three products add to six tenths, which is the overall probability that the sweep would come up empty. Dividing each product by six tenths gives posteriors of one sixth for the north bay, one half for the middle and one third for the south. They add to one.

Step six: read the result. The north bay fell from one half to one sixth, but not to zero, as on the Atlantic floor. The other two bays rose, each multiplied by the same factor of five thirds, so their ratio is unchanged. An empty sweep of the north bay says nothing about middle versus south.

The usual mistake is to treat the likelihood as the probability of the explanation. The likelihoods here were one fifth, one and one. They add to two and one fifth, so they cannot be probabilities of the three bays. A likelihood answers a different question: how well did this explanation predict what we saw? The middle and south bays predicted the empty sweep equally well, yet their posteriors differ, one half against one third, because their priors differed. Confusing the two is the transposed conditional of module three again: the probability of the evidence given the explanation is not the probability of the explanation given the evidence.

A second caution follows from the multiplication. If a prior is exactly zero, no likelihood can raise it, because zero times anything is zero. Bayesians therefore advise keeping a small probability on any explanation that is genuinely possible.

Your turn. The next morning the posteriors become the new priors: one sixth, one half and one third. A boat sweeps the middle bay, with the same four-in-five chance of spotting the kayak, and finds nothing. What are the new probabilities for the three bays? Answer before going on.

The likelihoods of an empty sweep are now one for the north bay, one fifth for the middle and one for the south. The products are one sixth, one tenth and one third, which add to three fifths. Dividing gives five eighteenths for the north bay, about point two eight, one sixth for the middle, about point one seven, and five ninths for the south, about point five six. The south bay, never searched, is now the best bet. Updating one day at a time gives the same answer as treating both empty sweeps as a single piece of evidence.

You can now name the prior, the likelihood and the posterior in a problem, carry out an update with a few competing explanations, and explain why a failed search lowers a probability without erasing it. The next lesson applies the same multiplication to every possible value of an unknown proportion.

## Key ideas

- Bayes' theorem updates belief: each explanation's posterior is its prior times its likelihood, divided by the sum of those products over all the competing explanations.
- The likelihood of an explanation is the probability of the observed evidence computed as if that explanation were true, and likelihoods need not add to one.
- In the made-up kayak search, priors of one half, three tenths and one fifth became posteriors of one sixth, one half and one third after an empty sweep of the north bay that would have found the kayak four times in five.
- Evidence that two explanations predict equally well leaves their ratio unchanged, and a prior of exactly zero can never be raised by any evidence.
- Today's posterior serves as tomorrow's prior, and updating step by step gives the same result as updating on all the evidence at once.

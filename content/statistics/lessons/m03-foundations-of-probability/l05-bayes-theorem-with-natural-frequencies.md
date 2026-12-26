# Bayes' Theorem with Natural Frequencies

A routine screening test comes back positive. The leaflet says the test detects eighty percent of people who have the condition and wrongly flags only ten percent of people who do not. How likely is it that you have the condition? Many people answer eighty percent. That answer uses the wrong conditional probability, and it leaves out the one fact that matters most: how common the condition is among people like you.

The base rate, also called the prevalence, is the share of the group being tested who actually have the condition. The sensitivity is the probability of a positive result given the condition; a sensitivity of eighty percent leaves a false negative rate of twenty percent, people with the condition whom the test misses. The specificity is the probability of a negative result given no condition. A specificity of ninety percent leaves a false positive rate of ten percent, healthy people the test wrongly flags. The question you care about is none of these. It is the probability of the condition given a positive result.

The clearest way to combine the pieces is with natural frequencies: turn every percentage into a count of people in a round-numbered group, and then count. Here is a worked case with made-up numbers. The condition has a base rate of five percent, and the test has the sensitivity and false positive rate from the leaflet. Take 1,000 people being screened.

Step one: apply the base rate. Five percent of 1,000 is fifty people who have the condition, which leaves nine hundred fifty who do not.

Step two: follow the fifty. The test catches eighty percent of them, so forty test positive. These are the true positives. The other ten are false negatives.

Step three: follow the nine hundred fifty. Ten percent of them, ninety-five people, test positive anyway. These are the false positives. The remaining eight hundred fifty-five are true negatives.

Step four: gather everyone who tested positive. That is forty true positives plus ninety-five false positives, one hundred thirty-five people.

Step five: answer the question. Of the one hundred thirty-five people holding a positive result, forty have the condition. Forty out of one hundred thirty-five is about point three, so a positive result means roughly a thirty percent chance of having the condition, not eighty.

Why so low? Because the healthy group is nineteen times larger than the sick group. A small error rate applied to a big group produces more positives than a high detection rate applied to a small one. The base rate is not background detail; it decides the answer.

The same counts give the meaning of a negative result. Eight hundred sixty-five people tested negative, and only ten of them have the condition, so a negative result here means about a ninety-nine percent chance of being free of it. That is why a positive screening result is usually followed by a second, more specific test.

What you just did by counting is Bayes' theorem. In words: the probability of the condition given a positive result equals the sensitivity times the base rate, divided by the overall probability of a positive result. Here that is point eight times point zero five, which is point zero four, divided by point one three five, the share of everyone who tests positive, giving about point three again. Textbooks usually print the theorem with the letters A and B; this course says it in words. It is named for Thomas Bayes, an English minister whose essay on chance was published in 1763, two years after his death, by his friend Richard Price. Pierre-Simon Laplace later developed the idea into the general form used today.

The usual mistake is called base rate neglect: reading the sensitivity, the probability of a positive given the condition, as if it were the probability of the condition given a positive. It is the swapped conditional from two lessons back. In a well-known 1978 study at Harvard teaching hospitals, doctors and medical students were told of a test with a five percent false positive rate for a disease affecting one person in a thousand. Their most common answer for the chance that a positive patient had the disease was ninety-five percent. The right answer is about two percent. The psychologists Gerd Gigerenzer and Ulrich Hoffrage reported in 1995 that people solve such problems far more often when the information arrives as natural frequencies rather than percentages.

Your turn. The same test is used in a specialist clinic where forty percent of patients have the condition. Using a group of 1,000 patients, what is the chance that a positive patient has the condition? Answer before going on.

Forty percent of 1,000 is four hundred with the condition and six hundred without. The test catches eighty percent of the four hundred, which is three hundred twenty true positives. It wrongly flags ten percent of the six hundred, sixty false positives. That makes three hundred eighty positives, of whom three hundred twenty have the condition. Three hundred twenty out of three hundred eighty is about point eight four. Same test, same error rates: only the base rate changed, and thirty percent became eighty-four.

You can now turn a base rate, a sensitivity and a false positive rate into counts, read off what a positive or negative result really means, and say Bayes' theorem in words. Module eleven returns to the theorem as a general way of updating beliefs with evidence.

## Key ideas

- The meaning of a positive result depends on the base rate, the sensitivity and the false positive rate together, not on the sensitivity alone.
- Natural frequencies turn each percentage into a count of people in a round-numbered group, so the answer can be found by counting.
- With a five percent base rate, eighty percent sensitivity and a ten percent false positive rate, forty of one hundred thirty-five positives have the condition, about thirty percent.
- Bayes' theorem says the probability of the condition given a positive is the sensitivity times the base rate, divided by the overall probability of a positive.
- Base rate neglect confuses the probability of a positive given the condition with the probability of the condition given a positive.

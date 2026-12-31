# The Binomial and Geometric Distributions

In 1977, in the case Castaneda versus Partida, the United States Supreme Court looked at how grand juries were chosen in Hidalgo County, Texas. About seventy-nine percent of the county's people were Mexican-American, but over eleven years only about thirty-nine percent of the 870 people summoned for grand jury service were. The Court asked what random selection would produce, and its opinion did the arithmetic: about 688 Mexican-American jurors expected, with a standard deviation of about twelve. The observed 339 fell about twenty-nine standard deviations short. The Court added, in substance, that a gap of more than two or three standard deviations makes a random explanation suspect. Where do an expected count and its standard deviation come from?

They come from a model for counting successes. A Bernoulli trial, named after Jacob Bernoulli, is a chance process with two outcomes, called success and failure without any judgment implied. The binomial setting has four conditions: each trial has two outcomes, the number of trials is fixed in advance, the trials are independent, and the probability of success is the same on every trial. The binomial random variable is the number of successes.

A worked case with made-up numbers. A five-person panel is drawn at random from a large pool in which thirty percent of people are under thirty-five. Count how many panel members are under thirty-five.

Step one: check the conditions. Each draw is under thirty-five or not, there are five draws, and because the pool is large, one draw barely changes the chances for the next, so the draws are close to independent with success probability point three each time.

Step two: the chance that nobody is under thirty-five. By the multiplication rule for independent events, that is point seven multiplied by itself five times, about point one six eight.

Step three: the chance of exactly one. One particular order, say the young person drawn first and four older people after, has probability point three times point seven to the fourth power, which is about point zero seven two. But the young person could be any of the five, so there are five such orders, all equally likely and mutually exclusive. Five times point zero seven two is about point three six. In general, the binomial probability of exactly k successes is the number of ways to choose which k trials succeed, times the success probability to the power k, times the failure probability to the power of the remaining trials. The number of ways to choose is the count of combinations from the Mathematics course.

Step four: the center and spread. The expected number of successes is the number of trials times the success probability, here five times point three, one and a half. The standard deviation is the square root of the number of trials times the success probability times the failure probability. Five times point three times point seven is one point zero five, whose square root is about one point zero two. The same two formulas produced the Court's figures: 870 times point seven nine one is about 688, and the square root of 870 times point seven nine one times point two zero nine is about twelve.

Step five: a different question about the same pool. Draw people one at a time and stop at the first person under thirty-five. The number of draws needed has a geometric distribution. The first success comes on the third draw only if the first two draws fail and the third succeeds, so its probability is point seven times point seven times point three, about point one four seven. On average the wait is one divided by the success probability, here about three and a third draws. The binomial fixes the number of trials and counts successes; the geometric fixes the number of successes at one and counts trials.

Step six: a small pool. Suppose the pool holds only twenty people, six of them under thirty-five, and five are drawn without replacement. Now each draw changes the next, so the binomial's independence fails. The right model is the hypergeometric distribution, which counts selections directly. The chance of no one under thirty-five is the number of ways to choose five of the fourteen older people, 2,002, divided by the number of ways to choose any five of the twenty, 15,504. That is about point one two nine, against point one six eight from the binomial. A common rule of thumb says the binomial is close enough when the sample is less than about a tenth of the population, as 870 was for a county of many thousands.

The usual mistake is to forget the number of orders. Point three times point seven to the fourth, about point zero seven two, is the chance of one particular arrangement. The chance of exactly one young panelist is five times as large, about point three six.

Your turn. For the five-person panel from the large pool, what is the probability that at least one member is under thirty-five? Answer before going on.

"At least one" is the complement of "none". The chance of none was about point one six eight, so the chance of at least one is one minus point one six eight, about point eight three two.

You can now check the four binomial conditions, find binomial probabilities with their mean and standard deviation, answer waiting questions with the geometric model, and recognize when sampling without replacement from a small group calls for the hypergeometric instead.

## Key ideas

- The binomial model counts successes in a fixed number of independent trials that share one success probability.
- The probability of exactly k successes is the number of ways to choose the k successful trials times the success probability to the power k times the failure probability to the power of the remaining trials.
- A binomial count has mean equal to the number of trials times the success probability, and standard deviation the square root of that mean times the failure probability.
- In Castaneda versus Partida in 1977, 339 Mexican-American grand jurors against about 688 expected was about twenty-nine standard deviations short.
- The geometric model counts trials until the first success, with an average wait of one divided by the success probability.
- Drawing without replacement from a small population calls for the hypergeometric model, since the draws are no longer independent.

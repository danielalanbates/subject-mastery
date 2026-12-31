# Sampling Variability and Sampling Distributions

In 1908 a chemist at the Guinness brewery in Dublin, William Sealy Gosset, published a paper under the pen name Student. Before he could solve his problem with mathematics, he attacked it by hand. He took a published set of measurements of 3,000 criminals, the height and the length of the left middle finger of each man, and wrote each man's figures on a piece of card. He shuffled the cards thoroughly, dealt them into groups of four, and worked out the average of every group, 750 samples in all. Why would a scientist deal out thousands of cards by hand? Because he wanted to see what no single sample can show: how far a sample's average jumps around from one sample to the next.

That jumping has a name. Sampling variability is the change in a statistic from one random sample to another, caused only by which individuals happen to be drawn. The first module met it with five shops on one street, where every pair of shops gave a different average. Now the question grows. If we could take every possible sample of a given size, what pattern would the statistic's values make?

That pattern is the statistic's sampling distribution: the values the statistic takes over all possible samples of one size, together with how often each value occurs. Gosset's 750 averages were a hand-built picture of one. Three distributions are now in play, and they must be kept apart. The population distribution describes the individuals in the whole population. The data distribution describes the individuals in one sample. The sampling distribution describes a statistic, one value per sample, across many samples.

A computer can deal cards much faster than Gosset could. Here is a worked case with made-up figures. A school district has 5,000 students, and exactly 3,000 of them ride a bus, so the parameter, the population proportion of bus riders, is point six. The statistic is the proportion of riders in a random sample of twenty-five students.

Step one: draw one random sample. In one run of the software, fourteen of the twenty-five rode the bus, a sample proportion of point five six.

Step two: draw a second sample. This time seventeen rode the bus, a proportion of point six eight. Neither sample did anything wrong. That gap is sampling variability.

Step three: repeat until there are 1,000 samples, recording each proportion. The software does this in under a second.

Step four: describe the pile of 1,000 proportions. It has a single peak at point six and is roughly symmetric, thinning out on both sides. The lowest value was point two four and the highest point nine two. Exactly 158 samples landed on point six, and 685 fell within ten percentage points of it.

Step five: find the center. The 1,000 sample proportions averaged point five nine nine, almost exactly the parameter.

Step six: change the sample size to one hundred and run it again. The pile still centers at point six, but it is much narrower: 966 of the 1,000 proportions now fall within ten percentage points of the truth.

Why does the pile center on the parameter? Because every student has the same chance of being drawn, each draw has a sixty percent chance of being a bus rider. From the binomial lesson, the expected number of riders in twenty-five draws is twenty-five times point six, which is fifteen, and fifteen out of twenty-five is point six. A statistic is called unbiased when the center of its sampling distribution, the average over all possible samples, equals the parameter it estimates. Under random sampling, the sample proportion and the sample mean are both unbiased. Any one sample misses, but the misses have no lean.

Not every statistic is unbiased. Suppose you used the largest value in a sample to estimate the largest value in the population. The sample's largest value can never exceed the population's, so its sampling distribution sits below the target. The variance computed by dividing by the sample size is another biased statistic: it runs low on average, which is why the lesson on spread divided by one less. A biased method of choosing the sample shifts the whole pile too, and a larger sample only narrows the pile around the wrong value.

The usual mistake is to confuse the sampling distribution with the population or the data. A student asked to describe the sampling distribution of the bus proportion says it has two bars, riders and walkers. That is the population, or one sample's data. The sampling distribution has one entry per sample, a proportion between zero and one, and in this district it piles up near point six.

Your turn. A friend repeats the simulation with samples of four hundred students. Where will the friend's pile of 1,000 proportions center, and will more or fewer than 966 of them fall within ten percentage points of point six? Answer before going on.

That pile centers at point six, because being unbiased does not depend on the sample size. And more of them will be that close, in practice all 1,000, because larger samples make a narrower pile. Gosset used his 750 hand-dealt samples to check a formula he had worked out, a story this module returns to.

You can now tell a sampling distribution apart from a population and a data set, build one by simulation, and judge whether a statistic is unbiased by where its pile centers. How narrow the pile gets, measured exactly, is the subject of the next lesson.

## Key ideas

- Sampling variability is the change in a statistic from one random sample to the next, caused only by which individuals are drawn.
- A sampling distribution gives the values a statistic takes over all possible samples of one size and how often each occurs, and simulation approximates it.
- A statistic is unbiased when its sampling distribution centers on the parameter, as the sample proportion and sample mean do under random sampling.
- In the made-up district with sixty percent bus riders, 1,000 simulated samples of twenty-five averaged point five nine nine, and samples of one hundred clustered more tightly.
- The sample maximum and the variance divided by the sample size are biased, and a biased sampling method stays biased however large the sample.

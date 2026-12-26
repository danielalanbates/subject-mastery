# One-Sample Tests for Means and Proportions

In January 2002 the British newspaper The Guardian reported that a Belgian one-euro coin, spun on its edge 250 times, had come up heads 140 times. A statistician quoted in the story called the result suspicious. Was it? A one-sample test answers in five moves: hypotheses, conditions, test statistic, p-value, and a conclusion in the words of the problem. This lesson makes the moves twice, for a proportion and for a mean.

The first worked case is the coin, with a one-sample z test for a proportion.

Step one: state the hypotheses. The parameter is the true probability that this coin, spun this way, lands heads. The null hypothesis says it is one half. No direction was predicted in advance, so the alternative is two-sided: the probability is not one half.

Step two: check the conditions. The spins are separate events, so they are independent. If the null is true, the expected counts are one hundred twenty-five heads and one hundred twenty-five tails, both well above ten, so the normal curve describes the sample proportion well.

Step three: compute the test statistic. The sample proportion is 140 divided by 250, which is point five six. The standard error comes from the null value, because the whole test is worked out as if the null were true: the square root of point five times point five divided by 250, about point zero three one six. The z statistic, the gap of point zero six divided by that standard error, is about one point nine.

Step four: find the p-value. A two-sided alternative counts both tails, results at least one point nine standard errors from one half either way. Software gives about point zero five eight.

Step five: conclude in context. The p-value is above the significance level of point zero five, so we fail to reject the null hypothesis. One hundred forty heads in 250 spins is not convincing evidence that the coin favors either side. An exact binomial calculation, which avoids the normal approximation, gives about point zero six six and the same verdict.

Now the second worked case, with made-up figures, using a one-sample t test for a mean. A brand of protein bar is labeled as holding twenty grams of protein. A food lab measures six randomly chosen bars and finds twenty-two, twenty-five, twenty-one, twenty-four, twenty and twenty-six grams.

Step one: hypotheses. The parameter is the true mean protein content of all bars of this brand. The null says it is twenty grams. A wrong label in either direction matters, so the alternative is two-sided: the mean is not twenty grams.

Step two: conditions. The bars are a random sample, and the six values spread evenly with no outlier, so a roughly normal population is plausible.

Step three: test statistic. The mean is twenty-three grams. The squared deviations from it add to twenty-eight, and dividing by five gives a variance of five point six, so the standard deviation is about two point three seven grams. The estimated standard error is that divided by the square root of six, about point nine seven grams. The t statistic is twenty-three minus twenty, divided by point nine seven, about three point one, with five degrees of freedom.

Step four: p-value. Software gives a two-sided p-value of about point zero two seven.

Step five: conclusion. The p-value is below point zero five, so we reject the null hypothesis. The data give evidence that the bars' mean protein content is not twenty grams, and the sample points higher. To say how much higher, the t interval from the last module gives about twenty and a half to twenty-five and a half grams.

The usual mistake is to read "fail to reject" as "the null is true", and to announce that the euro coin is fair. Build a ninety-five percent interval for the coin's probability of heads, using the sample proportion: point five six plus or minus about point zero six two. It runs from just under point five to about point six two. A fair coin is plausible, but so is a coin that lands heads six times in ten. The test found too little evidence to decide, which is different from evidence of fairness. The interval only just reaches point five, while the p-value sits just above point zero five: the two tell a consistent story.

Your turn. A school district says one in five of its students walks to school. Before collecting data, a parents' group suspected the share is higher. A random survey of 400 students finds that 100 walk. Carry out the test at the point zero five level. Answer before going on.

The null says the proportion is point two; the one-sided alternative says it is greater. Expected counts of eighty and three hundred twenty are both above ten. The sample proportion is point two five. The standard error from the null value is the square root of point two times point eight divided by 400, which is point zero two. The z statistic is point zero five divided by point zero two, which is two point five. The upper-tail p-value is about point zero zero six, below point zero five, so we reject the null. The survey gives evidence that more than one in five students walk.

You can now carry out a one-sample z test for a proportion and a one-sample t test for a mean, from conditions to a conclusion in context.

## Key ideas

- A one-sample test runs through hypotheses, conditions, test statistic, p-value and a conclusion stated in the words of the problem.
- A z test for a proportion uses a standard error computed from the null value and needs at least ten expected successes and failures under the null.
- A one-sample t test divides the gap between the sample mean and the null value by the estimated standard error and uses the sample size minus one degrees of freedom.
- The Belgian euro's 140 heads in 250 spins gives a two-sided p-value of about point zero five eight, so the evidence of bias is not convincing at the five percent level.
- Failing to reject the null is not evidence that it is true, as the coin's interval from just under point five to about point six two shows.

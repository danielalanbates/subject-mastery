# Robustness, Outliers, and the Idea of Ranks

In 1953 the British statistician George Box published a paper in Biometrika on what happens to standard tests when data are not normal. He found a sharp contrast. Analysis of variance, the test comparing means from module nine, kept close to its stated error rate when the data were moderately non-normal. A widely used test of whether several groups have equal variances did not: with tails slightly heavier than the normal curve's, its real false alarm rate rose far above the stated one. Box is usually credited with giving the word robust its statistical meaning: a procedure is robust when its answers stay roughly right even though its assumptions are only roughly true. So which methods built on the normal model can we lean on, which break, and what do we use when they break?

Methods about means are sturdy, for a reason we already know. The central limit theorem says a sample mean is closer to normal than the data it averages, more so as the sample grows. That is why the guideline of module five accepts t procedures for strongly skewed data once samples pass about forty, and for mild skew from about fifteen. Methods about individual values or spreads get no such help, because nothing is averaged away. A prediction interval for one new case, a test of equal variances and the empirical rule all lean directly on the shape of the population.

Small samples are doubly exposed. The central limit theorem has had little room to work, and with five or six values we cannot even tell whether the population is skewed. Outliers are dangerous at any size.

Here is a worked case with made-up data. Five swimmers finish a training block, and each one's improvement over one hundred meters is recorded: two, three, four, five and six seconds. We test whether the mean improvement is zero.

Step one: the clean data. The mean is four seconds and the standard deviation about one point six. The standard error is about point seven one, so the t statistic is about five point seven on four degrees of freedom, with a two-sided p-value of about point zero zero five.

Step two: one wild value. Suppose the fifth swimmer's improvement was mistyped as thirty seconds instead of six. Now the mean is eight point eight seconds, more than double.

Step three: the standard deviation. The thirty sits more than twenty seconds from the new mean, and because deviations are squared, that one value dominates. The standard deviation jumps to about eleven point nine, and the standard error to about five point three.

Step four: the verdict. The t statistic falls to about one point six five, and the p-value rises to about point one seven. We would fail to reject the null hypothesis. A bigger improvement has produced weaker evidence, because the outlier inflated the noise estimate far faster than it raised the mean.

Statistics that resist this are called resistant. The median of both data sets is four seconds; the mistyped value did not move it at all. The breakdown point is the smallest share of the data that, made wild enough, can drag a statistic anywhere at all. For the mean it is a single value, however large the sample. For the median it is about half the data, since the median stays among the ordinary values until the wild ones are the majority.

Ranks carry that resistance into testing. To rank data, list the values from smallest to largest and replace each by its position: the smallest gets rank one, the next rank two, and so on. Ranks work like finishing places in a race: first place is first whether the margin is a tenth of a second or a full minute. In the swimming data the largest improvement has rank five whether it is six seconds, thirty or three hundred, so the ranks of the clean and the mistyped data are identical. When values tie, each gets the average of the positions they share: values of three, five, five and nine get ranks one, two and a half, two and a half, and four. Methods built on ranks are called nonparametric, because they assume no particular population shape.

Ranks have a price. They discard how far apart the values are, and when the data really are normal, that costs some power. The cost is small: for the rank tests in the next two lessons, about ninety-five percent of the efficiency of the t test on normal data, and often far better than the t test on data with heavy tails.

The usual mistake is to delete an outlier because it spoils a result. Here the thirty was a typing error, so correcting it is right. A genuine extreme value is information. Check how it arose, correct it if it is an error, and otherwise keep it and use a method that resists it, reporting the analysis with and without it, as module eight advised for influential points.

Your turn. A data set has seven values. At least how many must be replaced by wild values before the median can be dragged anywhere you like? Answer before going on.

Four. The median of seven values is the fourth in order. If three go wild, the fourth value in order is still an ordinary one. Replace a fourth, and the median can be made as extreme as you wish. For the mean, one would do.

You can now say which normal-based methods tolerate modest departures, show how one outlier can weaken a t test, and explain why ranks resist it.

## Key ideas

- A robust procedure gives roughly correct answers when its assumptions hold only roughly, and methods about means are robust because the central limit theorem pulls sample means toward normal.
- Methods that rely on the shape of individual values or on spreads, such as prediction intervals and tests of equal variances, get no help from averaging and break more easily.
- In the made-up swimming data, mistyping one improvement as thirty seconds instead of six raised the mean but cut the t statistic from about five point seven to about one point six five.
- The mean can be dragged anywhere by one wild value, while the median resists until about half the data are wild.
- Replacing values by their ranks keeps their order but not their distances, so an extreme value counts only as the largest, at a small cost in power when data are normal.

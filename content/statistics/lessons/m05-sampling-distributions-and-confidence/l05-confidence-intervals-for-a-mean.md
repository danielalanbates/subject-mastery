# Confidence Intervals for a Mean

Measure something three times, estimate the standard deviation from the readings, and build a ninety-five percent interval with the critical value one point nine six from the last two lessons. Repeat the whole procedure many times on a normal population, and the interval misses the true mean not one time in twenty but about one time in five. This was the problem facing William Sealy Gosset, the Guinness chemist who dealt cards in the first lesson of this module. Brewing experiments gave him small samples, and his 1908 paper as Student showed how to repair the method.

Why does the recipe fail? Two lessons ago the balance's standard deviation was known from long records. Usually it is not, so we estimate the standard error of the mean as the sample standard deviation divided by the square root of the sample size. But the sample standard deviation is itself a statistic, and it varies from sample to sample. In a small sample it often comes out too small, and then the interval is too short in just the samples where we most need it to be long. Distances measured in estimated standard errors therefore stray farther than a normal curve allows.

Gosset found how far. The distance from the sample mean to the true mean, divided by the estimated standard error, follows what is now called the Student t distribution, provided the population is normal. A t curve is symmetric, single-peaked and centered at zero, like the standard normal, but with heavier tails, so extreme values are more likely. There is a whole family of t curves, indexed by a number called the degrees of freedom, which for one sample is the sample size minus one. That is the same one less you divided by when computing the sample variance, and for the same reason. The deviations from the sample mean must add to zero, so once all but one are known, the last is fixed.

Few degrees of freedom mean heavy tails and large critical values. For ninety-five percent confidence, software gives about four point three for two degrees of freedom, two point two six for nine, and two point zero five for twenty-nine, closing in on the normal curve's one point nine six.

Here is a worked case with made-up figures. A reviewer tests five randomly chosen phones of one model and records the hours of video each plays on a single charge: twelve, fifteen, fourteen, ten and fourteen.

Step one: the sample mean. Sixty-five hours divided by five is thirteen hours.

Step two: the sample standard deviation. The deviations from thirteen are negative one, two, one, negative three and one. Their squares are one, four, one, nine and one, which add to sixteen. Dividing by the sample size minus one, four, gives a variance of four, and its square root is a standard deviation of two hours.

Step three: the estimated standard error. Two divided by the square root of five is about point eight nine hours.

Step four: the critical value. With four degrees of freedom and ninety-five percent confidence, software gives about two point seven eight.

Step five: the margin of error. Two point seven eight times point eight nine is about two point four eight hours.

Step six: the interval and its meaning. Thirteen minus two point four eight is about ten point five, and thirteen plus is about fifteen point five. We are ninety-five percent confident that the mean playback time for all phones of this model lies between about ten and a half and fifteen and a half hours. That is, this method captures the true mean in about ninety-five percent of samples.

Using one point nine six would have given a margin of only about one point seven five hours, claiming more precision than five phones can give.

When is the t interval reliable? It needs a random sample and independent observations. It assumes a normal population but tolerates moderate departures, more so as the sample grows, because the central limit theorem pulls the sample mean toward normal. Guidelines differ; this course uses a common one. Under about fifteen observations, use it only for roughly symmetric data without outliers. From fifteen to about forty, avoid only strong skew or outliers. Beyond that, even skewed data are fine. Outliers are the danger at any size, dragging the mean and inflating the standard deviation.

The usual mistake is to read the interval as the range where ninety-five percent of individual phones fall. The five phones alone ran from ten to fifteen hours. The interval is about the mean of all phones; an interval for one new phone, called a prediction interval, is wider and returns in the module on regression.

Your turn. Suppose twenty phones were tested, with the same mean of thirteen hours and the same standard deviation of two. With nineteen degrees of freedom the critical value is about two point zero nine. Will the margin of error be more or less than half of two point four eight hours? Answer before going on.

Less than half. The standard error is two divided by the square root of twenty, about point four five, half the old value because the sample is four times larger. The critical value also drops, from two point seven eight to two point zero nine. The margin is about point nine four hours, well under half.

You can now explain why an estimated standard deviation calls for the t distribution, build and interpret a t interval for a mean, and judge when to trust it.

## Key ideas

- Estimating the standard deviation from the sample adds uncertainty, so intervals built with one point nine six from small samples miss the true mean too often.
- The Student t distribution, published by Gosset in 1908, is symmetric like the normal curve but has heavier tails that shrink as the degrees of freedom grow.
- For one sample the degrees of freedom are the sample size minus one, because deviations from the sample mean must add to zero.
- Five made-up phones averaging thirteen hours with a standard deviation of two give a ninety-five percent t interval from about ten and a half to fifteen and a half hours.
- The t interval needs a random sample and roughly normal data or a larger sample, and outliers can distort it at any size.

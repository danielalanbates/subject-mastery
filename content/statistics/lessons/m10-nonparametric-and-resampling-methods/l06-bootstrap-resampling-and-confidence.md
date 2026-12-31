# Bootstrap Resampling and Confidence Intervals

In 1979 Bradley Efron of Stanford University published a paper in the Annals of Statistics titled "Bootstrap Methods: Another Look at the Jackknife." It gave an answer to questions that had no tidy formula. What is the standard error of a median from a small skewed sample? Of a ratio, or of a correlation from data that are far from normal? Efron's answer was to let a computer resample the data, and he named the method after the old phrase about pulling yourself up by your own bootstraps, because it seems to get something from nothing. It does not, and seeing why is the way to use it well.

Recall what a standard error describes. Module five built a sampling distribution by drawing many samples from a population and computing the statistic for each one; its spread is the standard error. In practice we have one sample and cannot draw more. Efron's idea was to use the one sample as a stand-in for the population. Draw a new sample of the same size from the data, with replacement, so that each value can be picked again, once, or not at all. Compute the statistic. Repeat thousands of times. The spread of those resampled statistics, the bootstrap distribution, estimates how much the statistic would vary from sample to sample.

Why should that work? If the sample is random, its values are a rough miniature of the population. Drawing from the miniature mimics drawing from the population, so the way resampled statistics scatter around the sample's own statistic mimics the way sample statistics scatter around the true parameter. The method needs that resemblance and nothing else, no normal curve and no formula.

Here is a worked case with made-up data. A company times seven replies on its customer support chat, in minutes: three, four, four, six, eight, twelve and thirty-one. The data are skewed by the thirty-one, so we summarize the typical wait by the median.

Step one: the statistic. Seven values in order put the median at the fourth, six minutes. The mean, nearly ten minutes, is dragged up by the long wait.

Step two: one resample. Draw seven values from the seven, with replacement. One such draw is four, four, six, twelve, three, four and thirty-one. In order, its fourth value is four, so this resample's median is four minutes. Notice that thirty-one came up once and eight did not come up at all.

Step three: repeat. A computer drew ten thousand resamples, with a fixed starting seed, and recorded each median.

Step four: describe the bootstrap distribution. It is lumpy, because the median of seven values from this list can only be one of the listed values. About a third of the resampled medians are four, about thirty-one percent are six, about twenty-three percent are eight, and about one in ten are twelve. Roughly one percent each land on three and on thirty-one.

Step five: the standard error. The standard deviation of the ten thousand medians is about three and a half minutes. That is the bootstrap standard error of the median.

Step six: the interval. The percentile method takes the middle ninety-five percent of the bootstrap medians, cutting two and a half percent from each end. Here that runs from four to twelve minutes. Other seeds give about the same result.

How should that interval be read? Exactly as module five read confidence intervals: it comes from a method that, in repeated samples, captures the true median about ninety-five percent of the time. That promise holds only approximately, and well only for samples larger than seven; with so few values this interval is a rough guide. It is not a ninety-five percent probability that the true median lies between four and twelve. That reading belongs to the Bayesian credible interval of module eleven.

The usual mistake is to think resampling manufactures information. The bootstrap distribution is centered on the sample's own median, not on the true one, so it cannot correct a sample that is unrepresentative. If the company had timed only replies sent during quiet hours, every resample would inherit that bias. And a very small sample is a poor miniature: these seven values cannot reveal a wait longer than thirty-one minutes, however often they are resampled. The bootstrap measures the uncertainty the data contain; it does not reduce it. Contrast it with the permutation test of the previous lesson. Shuffling without replacement builds the world of the null hypothesis to get a p-value. Resampling with replacement mimics fresh samples to measure variability.

Your turn. When seven values are resampled with replacement, what is the chance that one particular value, say the eight, is left out of a resample entirely? Answer before going on.

Each of the seven draws misses the eight with probability six sevenths, and the draws are independent, so the chance it is missed every time is six sevenths to the seventh power, about point three four. About a third of the original values are absent from any given resample. As samples grow, the share approaches about point three seven, one divided by e. That steady churning of which values appear is exactly what produces the spread of the bootstrap distribution.

You can now resample a data set with replacement, read a bootstrap standard error and percentile interval, and say what the bootstrap cannot fix.

## Key ideas

- The bootstrap estimates a statistic's sampling variability by drawing many samples of the same size from the data with replacement and recomputing the statistic each time.
- It works because a random sample is a rough miniature of the population, so resampled statistics scatter around the sample statistic roughly as sample statistics scatter around the parameter.
- For seven made-up chat reply times with median six minutes, ten thousand resamples gave a bootstrap standard error of about three and a half minutes and a percentile interval from four to twelve minutes.
- A bootstrap percentile interval is a frequentist confidence interval, and its coverage is only approximate, especially for small samples.
- The bootstrap is centered on the sample's own statistic, so it cannot correct a biased sample or add information a small sample lacks.

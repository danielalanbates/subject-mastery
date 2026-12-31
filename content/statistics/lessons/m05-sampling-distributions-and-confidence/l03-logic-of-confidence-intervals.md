# The Logic of Confidence Intervals

In 1937 the statistician Jerzy Neyman, then working at University College London, published a theory of what he called confidence intervals. He faced an awkward puzzle. The number we want to estimate, such as a true average, is fixed. Nothing about it is random. What, then, could it mean to be ninety-five percent confident about it? Neyman's answer moved the probability off the unknown number and onto the method used to estimate it.

Start with the parts. A confidence interval is an estimate plus or minus a margin of error. The estimate is a statistic, such as a sample mean. The margin of error is a critical value times the standard error of the statistic. The critical value is the number of standard errors needed to reach the confidence level you want, and the confidence level is the share of samples in which the method captures the true value.

Why does adding and subtracting a margin work? The last lesson showed that a sample mean is approximately normal, centered on the true mean, with spread equal to its standard error. From the lesson on standard normal areas, the middle ninety-five percent of any normal curve lies within about one point nine six standard deviations of its center. So in ninety-five percent of samples, the sample mean lands within one point nine six standard errors of the true mean. Distance runs both ways. Whenever the sample mean is that close to the truth, the truth is that close to the sample mean, so an interval reaching one point nine six standard errors either side of the sample mean contains it. The interval succeeds in exactly the samples where the mean lands close, which is ninety-five percent of them.

Here is a worked case with made-up figures. A laboratory balance has readings that scatter around an object's true weight with a standard deviation of ten milligrams, known from years of calibration records. A technician weighs one object twenty-five times, and the readings average four hundred ninety-seven milligrams.

Step one: find the standard error. Ten milligrams divided by the square root of twenty-five, which is five, gives two milligrams.

Step two: choose the confidence level and its critical value. For ninety-five percent, software gives one point nine six.

Step three: find the margin of error. One point nine six times two milligrams is three point nine two, about three point nine milligrams.

Step four: build the interval. Four hundred ninety-seven minus three point nine is four hundred ninety-three point one, and plus three point nine is five hundred point nine. The interval runs from about four hundred ninety-three point one to five hundred point nine milligrams.

Step five: test the method where the truth is known. In software, give an object a true weight of exactly five hundred milligrams, simulate one hundred sets of twenty-five readings, and build an interval from each set. In one run, ninety-four of the hundred intervals contained five hundred. The six misses came from samples averaging more than three point nine milligrams from the truth. Over many runs, the share settles near ninety-five percent.

So the phrase "ninety-five percent confident" describes the method's long-run success rate. Think of rings tossed at a peg. The peg stays put while the rings land in different places, and any single ring either circles the peg or does not. The true weight is the peg; each interval is a ring.

The usual mistake is to say there is a ninety-five percent probability that the true weight lies between four hundred ninety-three point one and five hundred point nine. Once the interval is computed, nothing random is left: the true weight is inside it or it is not, and we cannot tell which. In this frequency view, the ninety-five percent belongs to the procedure before the data arrive. A Bayesian credible interval, met again in module eleven, starts from a prior belief about the parameter and does allow a probability statement about one interval. A second slip is to think the interval holds ninety-five percent of the individual readings. Single readings scatter about ten milligrams either way; the interval concerns only the true mean.

Confidence is not free. A ninety-nine percent interval uses a critical value of about two point five eight, giving a margin of about five point two milligrams. Higher confidence means a wider interval. The way to buy both high confidence and a narrow interval is more data, which shrinks the standard error by the square root of the sample size.

Your turn. For the same twenty-five readings averaging four hundred ninety-seven milligrams, build a ninety percent interval. The critical value for ninety percent is about one point six four five. Is the interval wider or narrower than the ninety-five percent one? Answer before going on.

One point six four five times two milligrams is about three point three milligrams, so the interval runs from about four hundred ninety-three point seven to five hundred point three milligrams. It is narrower, because a method that only has to succeed ninety percent of the time can afford a shorter reach. The price is that it misses one time in ten instead of one time in twenty.

You can now build an interval as an estimate plus or minus a critical value times a standard error, explain why it captures the truth in the stated share of samples, and state what the confidence level does and does not mean.

## Key ideas

- A confidence interval is an estimate plus or minus a margin of error, and the margin of error is a critical value times the standard error.
- A ninety-five percent interval works because the sample mean lands within one point nine six standard errors of the true mean in ninety-five percent of samples.
- The confidence level is the long-run share of samples in which the method captures the true value, not the probability that one computed interval contains it.
- For the made-up balance, twenty-five readings averaging four hundred ninety-seven milligrams with a standard error of two give about four hundred ninety-three point one to five hundred point nine.
- Raising the confidence level widens the interval, while a larger sample narrows it.

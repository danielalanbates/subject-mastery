# Decision Errors and Statistical Power

In 1933 Jerzy Neyman and Egon Pearson published a paper in the Philosophical Transactions of the Royal Society that treated a significance test as a rule for choosing between two hypotheses. Any such rule, they stressed, can go wrong in two different ways, which became known as errors of the first and second kind. Today they are called type one and type two errors, and the balance between them shapes how studies are designed.

Name them carefully. A type one error is rejecting a null hypothesis that is actually true: a false alarm, announcing an effect that is not there. A type two error is failing to reject a null hypothesis that is actually false: a miss, overlooking an effect that is there. If the null is true, the chance of a type one error is the significance level, because the rejection region was built to catch only that share of results when the null holds. The chance of a type two error has no single value. It depends on how large the real effect is. Its complement, the probability of correctly rejecting a false null, is the test's power.

Here is a worked case with made-up figures. In a greenhouse, plants of one variety reach an average height of fifty centimeters after six weeks, with a standard deviation of ten centimeters known from years of records. A grower tests a new fertilizer on twenty-five plants. The null hypothesis is that the fertilizer leaves the mean at fifty centimeters. The one-sided alternative is that it raises the mean. The significance level is point zero five.

Step one: find the standard error. Ten centimeters divided by the square root of twenty-five is two centimeters.

Step two: write the decision rule. For a one-sided test at point zero five, the critical value is about one point six four five standard errors. Fifty plus one point six four five times two is about fifty-three point three. The grower will reject the null if the sample mean exceeds fifty-three point three centimeters.

Step three: the type one error. If the fertilizer does nothing, sample means center on fifty with a standard error of two, and only five percent of them exceed fifty-three point three. That is the false alarm rate, exactly as designed.

Step four: power against a real effect. Suppose the fertilizer really adds five centimeters, so sample means center on fifty-five. The cutoff of fifty-three point three now sits about point eight five standard errors below the center, and the area above it is about point eight. The power is eighty percent, and the chance of a type two error is twenty percent.

Step five: power against a smaller effect. Suppose the fertilizer adds only two centimeters, so sample means center on fifty-two. Now the cutoff sits about point six five standard errors above the center, and the area beyond it is only about point two six. Roughly three experiments in four would miss this real effect.

Step six: tighten the significance level. Change it to point zero one, and the critical value becomes about two point three three standard errors, so the cutoff rises to about fifty-four point seven. Against the five-centimeter effect, power falls from about eighty to about fifty-seven percent. The false alarm rate dropped from five percent to one percent, but the miss rate rose from twenty percent to forty-three.

That is the trade-off. With the data fixed, one cutoff controls both errors, so moving it to make false alarms rarer makes misses more common.

Only a better experiment escapes the trade-off. Power depends on four things. The first is the effect size, the true distance from the null value, often measured in standard deviations; here five centimeters is half a standard deviation. The second is the sample size, which shrinks the standard error. The third is the significance level. The fourth is the variability of the measurements. Before collecting data, researchers run a power analysis to find the sample size that gives a chosen power against the smallest effect worth detecting. A common target is eighty percent, a convention popularized by the psychologist Jacob Cohen.

The usual mistake is to read a result that is not significant as evidence that there is no effect. In step five a real two-centimeter gain goes undetected about three times in four. A low-power study that finds nothing has learned little, so always ask what power a study had against an effect that would matter.

Your turn. The grower now cares about an effect of only two and a half centimeters, half of the five-centimeter effect, and wants power of about eighty percent at the point zero five level. Roughly how many plants are needed? Answer before going on.

Power was eighty percent when the effect was two and a half standard errors away, five centimeters against a standard error of two. Halving the effect means halving the standard error to keep the same distance in standard errors. Because the standard error shrinks with the square root of the sample size, halving it takes four times the sample: one hundred plants. Check: the standard error is then one, the cutoff about fifty-one point six, and power against a mean of fifty-two and a half about eighty percent.

You can now name both decision errors, explain why tightening the significance level trades one for the other, and compute and plan power from the effect size, sample size, significance level and variability.

## Key ideas

- A type one error rejects a true null hypothesis, and its probability when the null is true equals the significance level.
- A type two error fails to reject a false null hypothesis, and power, the probability of rejecting a false null, is one minus its probability.
- With the data fixed, lowering the significance level reduces type one errors but raises type two errors, because one cutoff controls both.
- In the made-up fertilizer test with a standard error of two centimeters, power is about eighty percent against a five-centimeter gain but only about twenty-six percent against two centimeters.
- Power grows with the effect size, the sample size and the significance level and falls with variability, so a nonsignificant result from a low-power study shows little.

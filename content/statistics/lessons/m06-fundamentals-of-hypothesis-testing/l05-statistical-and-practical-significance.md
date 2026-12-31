# Statistical and Practical Significance

In March 2016 the American Statistical Association published a statement on p-values. Its board had never before taken a position on a specific matter of statistical practice. The statement set out six principles. The fifth reads: "A p-value, or statistical significance, does not measure the size of an effect or the importance of a result." How can a result be statistically significant and still not matter?

Start with what the word means. In statistics, a significant result is one whose p-value falls at or below the chosen significance level: the data would be surprising if the null hypothesis were true. That is all. In everyday speech significant means important, and the usual mistake is to blur the two, reading "statistically significant" as "large" or "worth acting on".

Why do the senses come apart? Recall the standard form of a test statistic: the observed effect divided by its standard error. The standard error shrinks with the square root of the sample size. So the same p-value can come from a large effect measured on a few people or a tiny effect measured on a great many. A p-value mixes the size of the effect with the size of the sample, and it cannot tell you which one produced it.

Two tools pull them apart. An effect size measures how large the effect is, either in the original units, such as points on a test, or in standard deviations, a standardized measure often called Cohen's d after the psychologist Jacob Cohen. Cohen offered point two as small, point five as medium and point eight as large, and cautioned that these were rough guides. A confidence interval then gives the range of effect sizes that fit the data.

Here is a worked case with made-up figures. A national reading test is scaled so that scores have a mean of five hundred and a standard deviation of one hundred. Two places try the same new reading program, and each asks whether its students' mean differs from five hundred.

Step one: a large district tests a random sample of 10,000 students in the program, who average five hundred two. The standard error is one hundred divided by the square root of 10,000, which is one point.

Step two: the test statistic is five hundred two minus five hundred, divided by one, which is two. The two-sided p-value is about point zero four six, so the result is statistically significant at the point zero five level.

Step three: the effect size is two points, or two hundredths of a standard deviation, a tenth of Cohen's small.

Step four: the ninety-five percent interval is five hundred two plus or minus one point nine six, about five hundred to five hundred four. Suppose teachers agree that a gain under ten points makes no difference in a classroom. The whole interval lies far below ten. The district has strong evidence that the effect is real and equally strong evidence that it is too small to matter.

Step five: a single school tests sixteen students in the program, who average five hundred forty. The standard error is one hundred divided by four, twenty-five points. The test statistic is forty divided by twenty-five, one point six, and the two-sided p-value is about point one one. Not significant.

Step six: the school's interval is five hundred forty plus or minus about forty-nine, from about four hundred ninety-one to five hundred eighty-nine. It includes no gain at all, and it includes gains near ninety points. The school's result is not evidence of no effect. It is evidence of not enough data.

The significant result describes an effect known to be trivial; the nonsignificant one leaves open an effect that could be large. The p-values alone would have ranked them backward.

Other misreadings follow the same pattern. A p-value is not the probability that the null hypothesis is true, and one minus the p-value is not the probability that the alternative is true. A p-value is not the probability that the result arose by chance. A large p-value does not show that the null is true. And a p-value of point zero four nine is not different in kind from one of point zero five one. The statement's third principle says, in substance, that conclusions and decisions should not rest only on whether a p-value crosses a threshold.

Your turn. A made-up fuel additive tested on 40,000 cars raises mileage by a tenth of a mile per gallon on average, with a p-value below point zero zero one and an interval from about point zero seven to point one three. A second additive, tested on twelve cars, raises mileage by three miles per gallon on average, with a p-value above point one and an interval from about negative one to seven. What does each result show, and which deserves a larger follow-up study? Answer before going on.

The first additive very likely has a real effect, and its interval shows the effect is tiny, at most about an eighth of a mile per gallon. The second is inconclusive, its interval running from a small loss to a sizable gain. The second deserves the larger study: its data cannot rule out an effect worth having, while the first has been measured precisely and found too small to matter.

You can now explain why statistical significance is not practical importance, report an effect size and interval beside a p-value, and avoid the common misreadings.

## Key ideas

- Statistical significance means only that the data would be surprising if the null hypothesis were true, not that the effect is large or important.
- Because a test statistic divides the effect by a standard error that shrinks with the sample size, huge samples make trivial effects significant.
- Effect sizes, in original units or as Cohen's d in standard deviations, and confidence intervals show how large an effect plausibly is.
- In the made-up reading case, 10,000 students two points above average gave a p-value near point zero four six but an effect of only two hundredths of a standard deviation.
- A p-value is not the probability that the null is true, a large p-value does not prove the null, and point zero four nine is not different in kind from point zero five one.

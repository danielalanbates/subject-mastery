# One-Way Analysis of Variance

In 1923 Ronald Fisher and Winifred Mackenzie, at the Rothamsted Experimental Station north of London, published a study of potato varieties grown with different manures. Its new kind of table split the total variation in the yields into pieces, each tied to one source, with a final piece left over for chance. Fisher, who as module six noted also promoted eugenics, called this bookkeeping the analysis of variance. Its simplest job is this. When three or more groups have different sample means, are the population means really different, or is the scatter among the sample means just the noise we would expect anyway?

The setting is called one-way because there is one categorical factor, such as a treatment with three versions, and one quantitative response. The null hypothesis says all the population means are equal. The alternative says they are not all equal: at least one differs. Why not run t tests two groups at a time? The next lesson explains.

The idea is to estimate the noise in two ways. The first looks inside each group. Values in the same group got the same treatment, so their scatter around their own group mean can only be noise. Pooled across groups, that gives the within-group estimate, which measures noise whether or not the null hypothesis is true.

The second looks at the group means. Recall from the lesson on the central limit theorem that the variance of a mean is the population variance divided by the number of values averaged. So if the null hypothesis is true, the variance of the group means, multiplied by the group size, estimates the same population variance. That is the between-group estimate. If the null is false, real differences push the group means apart and the between-group estimate grows. The F statistic divides the between-group estimate by the within-group one. When the null is true, F tends to land near one. When the means differ, F tends to be large.

Here is a worked case with made-up data. Nine volunteers assemble the same flat-pack bookshelf, three per instruction sheet. With words only they take fourteen, sixteen and eighteen minutes. With pictures only, eleven, thirteen and fifteen. With words and pictures, eight, ten and twelve.

Step one: the means. The group means are sixteen, thirteen and ten minutes, and the grand mean of all nine times is thirteen.

Step two: the between-group sum of squares. The group means sit three above, at, and three below the grand mean. The squared distances are nine, zero and nine, and each counts once per volunteer in its group, so the total is three times eighteen, or fifty-four. Its degrees of freedom are the number of groups minus one, which is two. A mean square is a sum of squares divided by its degrees of freedom, so the between-group mean square is twenty-seven.

Step three: the within-group sum of squares. In every group the times sit two below, at, and two above their own mean, giving squares of four, zero and four, or eight per group, and twenty-four in all. Its degrees of freedom are the total count minus the number of groups, nine minus three, or six. The within-group mean square is four.

Step four: the F statistic. Twenty-seven divided by four is six point seven five.

Step five: the p-value. Under the null hypothesis, F follows an F distribution, a curve that starts at zero, is skewed to the right, and has its shape fixed by the two degrees of freedom, here two and six. George Snedecor named it after Fisher in 1934. Software gives the area to the right of six point seven five as about point zero two nine. Only the right tail counts, because a small F means the means are closer together than noise predicts. At the point zero five level we reject the null hypothesis: the sheets do not all produce the same mean time.

Step six: the check. Measured from the grand mean, the nine squared distances add to seventy-eight, exactly fifty-four plus twenty-four. The between share, about sixty-nine percent, is an effect size called eta squared.

The test asks for independent random samples or random assignment, roughly normal values within each group, and similar spreads. A common rule of thumb says the largest group standard deviation should be at most twice the smallest; beyond that, a version due to Welch, like the t test of module seven, is safer.

The usual mistake is to take the name literally and think the test compares variances. It compares means. Variances are only the yardstick against which the gaps between means are judged.

Your turn. Keep the same three group means but double every distance from them, so the times become twelve, sixteen and twenty, then nine, thirteen and seventeen, then six, ten and fourteen. Find the F statistic and the verdict. Answer before going on.

The between-group mean square stays at twenty-seven. Within each group the squares are now sixteen, zero and sixteen, so the within-group sum of squares is ninety-six and the mean square is sixteen. F is twenty-seven divided by sixteen, about one point seven, and software gives a p-value of about point two six. We fail to reject the null hypothesis. The same means, judged against noisier groups, no longer count as evidence.

You can now split variation into between and within parts, compute F, and explain why it hovers near one under the null hypothesis.

## Key ideas

- One-way analysis of variance tests the null hypothesis that three or more population means are all equal against the alternative that at least one differs.
- The F statistic divides the between-group mean square, built from the scatter of the group means, by the within-group mean square, built from the scatter inside groups.
- Because a mean has variance equal to the population variance divided by the number averaged, both mean squares estimate the same noise when the null is true, so F tends to be near one.
- In the made-up bookshelf data, sums of squares of fifty-four and twenty-four give F of six point seven five on two and six degrees of freedom, with a p-value of about point zero two nine.
- Analysis of variance compares means, not variances, and its p-value is the right-tail area of the F distribution.

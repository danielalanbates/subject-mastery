# The Sign Test and Wilcoxon Signed-Rank Test

In 1945 Frank Wilcoxon, a chemist at the American Cyanamid Company, published a short paper in Biometrics Bulletin called "Individual Comparisons by Ranking Methods." It proposed quick tests built on ranks instead of the normal curve. One of his tests, for paired data, keeps a promise from module seven: when the differences within pairs are clearly skewed, the paired t test is untrustworthy, and something else is needed. This lesson builds two such tests, one from the signs of the differences alone and one from signs together with ranks.

Both apply to one sample or to the differences within matched pairs, which module seven showed is the same thing. The null hypothesis is that the differences are centered at zero.

The simpler is the sign test, and it is old. John Arbuthnot's argument from 1710, met in module six, counted years with more boys christened than girls: a sign test in all but name. Record only whether each difference is positive or negative, and drop any that are exactly zero. If the null hypothesis is true and the median difference is zero, each nonzero difference is positive with probability one half, independently, like a fair coin toss. So the count of positive signs follows a binomial distribution, and its p-value comes from counting.

The sign test throws away size. A difference of one and a difference of one hundred each count as a single plus. Wilcoxon's signed-rank test keeps some of that information. Rank the differences by their size, ignoring sign, from smallest to largest. Then give each rank the sign of its difference, and add up the ranks that carry a minus. If the null hypothesis holds and the differences are spread symmetrically around zero, each rank is equally likely to carry a plus or a minus, so the null distribution comes from listing every possible pattern of signs.

Here is a worked case with made-up data. Seven households install a smart thermostat and compare their weekly electricity use before and after. The savings, in kilowatt hours per week, are negative two, three, four, six, eight, eleven and thirty-five. The thirty-five comes from a household that also replaced an old freezer that week, so the differences are strongly skewed.

Step one: the paired t test, for comparison. The mean saving is about nine point three, but the standard deviation is about twelve, swollen by the thirty-five. The t statistic is about two point zero four on six degrees of freedom, with a two-sided p-value of about point zero eight eight. With seven skewed differences, that p-value cannot be trusted.

Step two: the sign test. Six of the seven differences are positive. Under the null, the chance of six or seven plus signs in seven fair tosses is eight out of one hundred twenty-eight, because seven patterns have exactly one minus and one pattern has none. That is point zero six two five, and doubling for a two-sided test gives point one two five. We fail to reject.

Step three: the ranks. By size, the differences are two, three, four, six, eight, eleven and thirty-five, so they take ranks one to seven in that order. The only negative difference, negative two, is the smallest, and its rank is one.

Step four: the signed-rank statistic. The ranks carrying a minus add to just one. All seven ranks add to twenty-eight, so the null hypothesis would put the minus total near fourteen.

Step five: the p-value. With seven ranks there are two to the seventh power, or one hundred twenty-eight, equally likely sign patterns. A minus total of one or less happens in only two of them: no minus at all, or a minus on rank one alone. That is two out of one hundred twenty-eight. Doubling for two sides gives four out of one hundred twenty-eight, about point zero three one. At the point zero five level we reject the null hypothesis: the savings are centered above zero.

Why the disagreement? The sign test saw one minus in seven. The signed-rank test also saw that the minus belonged to the smallest difference, and it counted the thirty-five only as rank seven.

The usual mistake is to think that nonparametric means free of assumptions. Both tests need the pairs to be independent of one another. The signed-rank test also assumes that the differences are roughly symmetric around their center; that is what makes every sign pattern equally likely. The sign test needs no symmetry and tests the median directly, so it survives any shape, at some cost in power. Tied sizes share the average of their ranks, and for large samples software uses a normal approximation.

Your turn. Suppose the one negative difference had been negative forty instead of negative two, with the other six unchanged. What does the sign test say now, and what is the minus total for the signed-rank test? Answer before going on.

The sign test does not change at all: still six plus signs out of seven, still a p-value of point one two five. But negative forty is now the largest difference in size, so it takes rank seven, and the minus total is seven instead of one. Nineteen of the one hundred twenty-eight sign patterns give a minus total of seven or less, so the two-sided p-value is about point three, and we fail to reject.

You can now carry out a sign test and a signed-rank test on paired differences, and explain what each uses and assumes.

## Key ideas

- The sign test counts positive and negative differences, dropping zeros, and uses the binomial distribution with probability one half to get its p-value.
- The Wilcoxon signed-rank test ranks the differences by size, attaches their signs, and compares the sum of the negative ranks with its null distribution over all equally likely sign patterns.
- For the seven made-up thermostat savings, the sign test gives a two-sided p-value of point one two five while the signed-rank test gives four out of one hundred twenty-eight, about point zero three one.
- The signed-rank test assumes differences symmetric around their center, while the sign test needs only independent pairs and tests the median of any shape.
- Ranking stops one extreme difference from inflating the result, as the thirty-five that weakened the paired t test counted only as rank seven.

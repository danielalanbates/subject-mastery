# The Wilcoxon Rank-Sum and Kruskal-Wallis Tests

In 1947 Henry Mann, a mathematician at Ohio State University, and his student Donald Ransom Whitney published a test of whether one of two random variables tends to be larger than the other. Frank Wilcoxon had proposed the same idea two years earlier, in the paper behind the previous lesson, for two groups of equal size. Mann and Whitney allowed groups of any sizes. That is why one test carries two names, the Wilcoxon rank-sum test and the Mann-Whitney test. In 1952 William Kruskal and Allen Wallis, at the University of Chicago, extended the same idea to three or more groups. All of them answer one question: how can independent groups be compared when outliers or skew make means and t tests untrustworthy?

The answer is to rank all the observations together. Pool every value from every group, rank the pooled list from smallest to largest, then return each rank to its group. If group membership makes no difference, the ranks are scattered among the groups at random. If one group tends to produce larger values, its ranks pile up at the top.

Here is a worked case with made-up data. Two bicycle shops each repair four bikes. Shop one takes two, three, four and five days. Shop two takes six, seven, eight and forty days, the forty for a bike awaiting a back-ordered part.

Step one: the Welch t test, for comparison. The means are three and a half days and about fifteen days, but the forty swells shop two's standard deviation to about sixteen and a half. The t statistic is only about one point four, and the p-value is about point two five. Yet every shop-two repair took longer than any shop-one repair.

Step two: rank the pooled values. The eight times in order are two, three, four, five, six, seven, eight and forty, so they get ranks one to eight. Shop one holds ranks one, two, three and four, which add to ten. Shop two holds five, six, seven and eight, which add to twenty-six. The forty counts only as rank eight, the same as if it had been nine.

Step three: the null distribution. If the shop makes no difference, every way of handing four of the eight ranks to shop one is equally likely. There are eight choose four, or seventy, such ways. A rank sum of ten is the smallest possible, and only one of the seventy ways produces it. The largest possible sum, twenty-six, also arises one way.

Step four: the p-value. A result at least as extreme in either direction happens in two of seventy ways, so the two-sided p-value is two seventieths, about point zero two nine. At the point zero five level we reject the null hypothesis.

Mann and Whitney described the same evidence as a count. Take every pair made of one bike from each shop, sixteen pairs in all, and count the pairs in which shop two's repair took longer. Here it is all sixteen; under the null hypothesis we would expect about eight. Their count always equals a group's rank sum minus the smallest sum that group could have had: twenty-six minus ten is sixteen. So the test asks: is a randomly chosen value from one population more likely than not to exceed one from the other? Ties get average ranks, and large groups use a normal approximation.

The usual mistake is to report the rank-sum test as a comparison of medians. It compares whole distributions through that pairwise chance. Only when the two populations have the same shape, one simply shifted from the other, does a difference in location mean a difference in medians. Two groups with equal medians but very different shapes can still differ in this test.

Your turn. Two groups of three are compared by the rank-sum test. What is the smallest two-sided p-value the test can possibly give? Answer before going on.

Six choose three is twenty, so there are twenty ways to split the ranks. Even complete separation, with one group holding ranks one, two and three, happens in one way at each extreme, two out of twenty. The smallest possible p-value is point one, so with three and three the test can never reject at the point zero five level.

For three or more groups, Kruskal and Wallis ranked everything together and compared each group's average rank with the overall average rank. Their statistic adds up the squared gaps between each group's average rank and that overall average, weighting each by its group size and scaling the total. For large samples it approximately follows a chi-square distribution with degrees of freedom one fewer than the number of groups; for small ones software counts exactly. Suppose three groups of three do not overlap at all. Their average ranks are two, five and eight, around an overall average of five. The statistic is seven point two, and of the one thousand six hundred eighty equally likely ways to deal nine ranks into three groups of three, only six reach it, so the exact p-value is about point zero zero four.

The Kruskal-Wallis test is the rank-based partner of one-way analysis of variance. Like it, a small p-value says only that the groups are not all alike. To find which differ, compare pairs with rank-sum tests and a correction such as Bonferroni's, as in module nine.

You can now compare independent groups by ranking them together, two at a time or several at once.

## Key ideas

- The Wilcoxon rank-sum test, also called the Mann-Whitney test, ranks two independent groups together and compares one group's rank sum with its distribution when labels do not matter.
- In the made-up repair data, ranks one to four in one shop give a rank sum of ten and a two-sided p-value of two seventieths, about point zero two nine, while a Welch t test gives about point two five.
- The Mann-Whitney count of pairs in which one group's value is larger equals a rank sum minus its smallest possible value.
- The rank-sum test compares medians only when the two distributions have the same shape.
- The Kruskal-Wallis test compares the average ranks of three or more groups with the overall average rank, using a chi-square distribution for large samples and exact counts for small ones.

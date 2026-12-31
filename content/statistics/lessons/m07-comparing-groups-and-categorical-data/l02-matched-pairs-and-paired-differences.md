# Matched Pairs and Paired Differences

In his 1908 paper as Student, William Sealy Gosset tested his new t distribution on a small set of hospital records, published in 1905 by the pharmacologist Arthur Cushny and a colleague. Ten patients had each tried two sleep-inducing drugs, and the records gave the sleep each patient gained on each drug, compared with nights without one. On average the first drug added about three quarters of an hour, the second about two and a third hours. Treated as two separate groups of ten, they give a two-sided Welch p-value of about point zero eight, short of convincing. Gosset instead used each patient's difference between the drugs, and the same numbers then give a p-value of about point zero zero three. Why should the choice of analysis change the verdict so sharply?

The answer lies in how much the patients differed from one another. One patient gained more than three and a half hours on both drugs. Another lost over an hour and a half of sleep on the first drug. Within each drug the standard deviation was nearly two hours, which inflated the Welch standard error. Yet nine of the ten patients slept longer on the second drug than on the first, and the tenth slept the same. The drug effect was consistent within patients and buried between them.

This is a matched-pairs design: each observation under one condition is linked to one particular observation under the other. The link can be one subject measured twice, as with the sleep patients, or two subjects matched closely, such as twins or two neighboring plots of land. Subtracting within each pair cancels whatever the two members share, such as a person's general sleepiness or illness. What survives is the treatment effect plus a little noise. The ten sleep differences had a standard deviation of only about one point two hours.

The Welch formula failed because it adds the two variances, a rule that holds only for independent measurements. A patient who sleeps well on one drug tends to sleep well on the other, so the two measurements rise and fall together, and their difference varies much less than that sum suggests.

The method is short. Compute one difference per pair, always subtracting in the same order. Then treat the list of differences as a single sample and run the one-sample t procedure from the last module, with a null hypothesis that the mean difference is zero and degrees of freedom equal to the number of pairs minus one.

Here is a worked case with made-up numbers. Five mechanics each change a tire once with an old wrench and once with a new one, in a randomly chosen order. With the old wrench they take twelve, nine, fifteen, eleven and thirteen minutes. With the new one, in the same order, nine, eight, thirteen, seven and thirteen.

Step one: the differences, old minus new, are three, one, two, four and zero minutes.

Step two: their mean is ten divided by five, two minutes.

Step three: the deviations from two are one, negative one, zero, two and negative two. Their squares add to ten, and dividing by four gives a variance of two and a half, so the standard deviation is about one point five eight minutes.

Step four: the standard error is one point five eight divided by the square root of five, about point seven one minutes.

Step five: the t statistic is two divided by point seven one, about two point eight three, on four degrees of freedom. Software gives a two-sided p-value of about point zero four seven, just under point zero five, so we reject the null hypothesis.

Step six: with a critical value of about two point seven eight, the margin is about one point nine six minutes, so the ninety-five percent interval for the mean saving runs from just above zero to about four minutes.

The usual mistake is to analyze paired data as two independent groups. The mean of the differences, two minutes, equals the difference of the two means, twelve and ten, so the estimate is the same either way. The standard error is not. Treated as independent, the mechanics' times give a Welch t statistic of about one point two and a p-value of about point two five, because the gap between fast and slow mechanics swamps the wrench effect. The reverse error, subtracting two unrelated lists, creates fake pairs; pairing must come from the design.

The conditions are that the pairs are independent of one another and the differences roughly normal, which with five pairs means no outlier among them. Randomizing the order within each pair keeps practice or fatigue from posing as a treatment effect. When the differences are clearly skewed, module ten offers the sign test and the Wilcoxon signed-rank test.

Your turn. Which of these designs is paired? First, twelve volunteers each test one sunscreen on the left arm and a second sunscreen on the right. Second, thirty city dogs and thirty farm dogs are weighed. Third, twenty pairs of twins are studied, with one twin in each pair given a new reading program. Answer before going on.

The first and third are paired: each arm is matched to the other arm of the same person, and each twin to the other twin. The second is two independent groups, since no city dog is linked to a particular farm dog, so it calls for the Welch procedure.

You can now recognize a matched-pairs design and analyze it as a single list of differences.

## Key ideas

- A matched-pairs design links each observation under one condition to one particular observation under the other, by measuring one subject twice or by matching similar subjects.
- Subtracting within pairs cancels what the two members share, so the differences vary far less than the raw measurements.
- Paired data are analyzed by a one-sample t procedure on the differences, with degrees of freedom equal to the number of pairs minus one.
- In Student's 1908 sleep example, ten patients' differences gave a p-value of about point zero zero three, while a two-group analysis of the same data gave about point zero eight.
- Analyzing paired data as independent groups keeps the same estimate but inflates the standard error, because the rule that variances add needs independence.

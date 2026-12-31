# Comparing Two Population Proportions

In October 1948 the British Medical Journal published the Medical Research Council's trial of streptomycin, a new antibiotic, for tuberculosis of the lungs. The statistician Austin Bradford Hill had arranged for random numbers, sealed in envelopes, to decide which patients received the drug with bed rest and which received bed rest alone. Within six months, four of the fifty-five patients given streptomycin had died, and fourteen of the fifty-two given bed rest alone. That is about seven percent against about twenty-seven percent. With groups this small, could chance alone have produced so wide a gap, and if not, how big is the true difference?

Those are two questions, and they need two slightly different calculations. The parameter is the difference between two population proportions: the death rate among all such patients without the drug, minus the death rate with it. The estimate is the difference between the two sample proportions. A significance test asks whether that estimate is far from zero. A confidence interval asks where the true difference plausibly lies. Both divide or multiply by a standard error, and the standard error is built differently for each.

For the test, recall the logic from module six: work out what the data would look like if the null hypothesis were true. Here the null says the two population proportions are equal, so both groups share one death rate. The best estimate of a shared rate uses every patient at once. That combined figure, total deaths divided by total patients, is called the pooled proportion, and the test's standard error is built from it.

Step one: the sample proportions. Four divided by fifty-five is about point zero seven three, and fourteen divided by fifty-two is about point two six nine. The difference is about point one nine seven, roughly twenty percentage points.

Step two: the pooled proportion. Eighteen deaths among one hundred seven patients gives about point one six eight.

Step three: the standard error under the null. Multiply the pooled proportion by one minus itself, which gives about point one four. Multiply that by the sum of one over fifty-five and one over fifty-two, then take the square root. The result is about point zero seven two.

Step four: the z statistic and p-value. Point one nine seven divided by point zero seven two is about two point seven. Software gives a two-sided p-value of about point zero zero seven.

Step five: the conditions. The groups were randomly assigned. This course asks for at least ten expected successes and ten expected failures in each group, and the pooled rate predicts about nine deaths in each, just short. So the z test is a little rough here. An exact calculation, which counts every possible split of the eighteen deaths the way the tea-tasting lesson counted cup choices, gives about point zero zero nine. The verdict stands: chance alone is not a plausible explanation, and the randomization lets us credit the drug.

Step six: the interval. Now there is no null hypothesis to lean on, and assuming one shared rate would describe neither group if the rates really differ. So each group's own proportion goes into its own term. Point zero seven three times point nine two seven, divided by fifty-five, plus point two six nine times point seven three one, divided by fifty-two, has a square root of about point zero seven one. Multiplying by one point nine six gives a margin of about point one three nine. The ninety-five percent interval runs from about point zero six to about point three four. With only four deaths in the drug group, this interval too is approximate.

In words, streptomycin cut the six-month death rate by somewhere between about six and thirty-four percentage points. The interval excludes zero, agreeing with the test, and it adds what the p-value cannot: a range for the size of the benefit.

The usual mistake is to confuse percentage points with percent. Deaths fell from about twenty-seven percent to about seven percent. That is a drop of about twenty percentage points, the difference this lesson estimates. Relative to the starting rate, deaths fell by nearly three quarters, since seven is about a quarter of twenty-seven. A headline saying the drug cut deaths by twenty percent garbles both. When you report a comparison of proportions, say which scale you mean.

Your turn. In a made-up trial, two hundred patients receive a new bandage and thirty develop infections. Two hundred receive the standard bandage and fifty develop infections. Find the pooled proportion, the standard error for the test and the z statistic. Answer before going on.

The pooled proportion is eighty infections among four hundred patients, point two. Point two times point eight is point one six. Multiply by one over two hundred plus one over two hundred, which is point zero one, to get point zero zero one six, whose square root is point zero four. The sample proportions are point two five and point one five, a difference of point one zero, so the z statistic is point one zero divided by point zero four, which is two point five. The two-sided p-value is about point zero one two. Built with the separate proportions, the ninety-five percent interval runs from about two to eighteen percentage points.

You can now test whether two population proportions differ, using the pooled proportion, and estimate the difference with an interval built from the separate proportions.

## Key ideas

- The test for two proportions uses a pooled proportion, total successes divided by total observations, because the null hypothesis says both groups share one rate.
- The confidence interval uses each group's own sample proportion, because it cannot assume the rates are equal.
- In the 1948 streptomycin trial, four of fifty-five treated patients and fourteen of fifty-two controls died, giving z about two point seven and a two-sided p-value of about point zero zero seven.
- The streptomycin interval for the difference in death rates runs from about six to thirty-four percentage points.
- A fall from twenty-seven percent to seven percent is a drop of twenty percentage points but a relative drop of nearly three quarters.

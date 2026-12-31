# Comparing Two Independent Means

Twenty volunteers chewing caffeinated gum averaged a reaction time of zero point two eight seconds. Twenty others chewing placebo gum averaged zero point three one. The first module ran that made-up experiment, and the module on hypothesis testing stated its hypotheses, then left the question open. Is a gap of three hundredths of a second larger than the luck of the shuffle would plausibly produce? The Welch two-sample t procedure, the standard tool for comparing two independent means, settles it.

Two groups are independent when the measurements in one tell us nothing about the measurements in the other. The gum volunteers qualify: random assignment split forty separate people, and no caffeine chewer is linked to any particular placebo chewer. The parameter is the difference between the two population means, and the estimate is the difference between the two sample means.

That calls for the standard error of a difference. Each sample mean wobbles from sample to sample, with a variance equal to its group's variance divided by its group size. When two independent quantities are subtracted, their wobbles do not cancel. Their variances add, the fact behind the square root rule in the lesson on the central limit theorem. So the standard error of the difference is the square root of a sum: the first group's variance divided by its size, plus the second group's variance divided by its size. Dividing the observed difference by that standard error gives the t statistic, the number of standard errors between the data and a difference of zero.

The experiment gave only the means, so we must supply standard deviations, made up for the purpose: forty milliseconds for the caffeine group and fifty for the placebo group. In milliseconds the two means are two hundred eighty and three hundred ten.

Step one: the estimate. Three hundred ten minus two hundred eighty is a difference of thirty milliseconds in favor of caffeine.

Step two: the variance terms. Forty squared, divided by twenty, is eighty. Fifty squared, divided by twenty, is one hundred twenty-five.

Step three: the standard error. Eighty plus one hundred twenty-five is two hundred five, and its square root is about fourteen point three milliseconds.

Step four: the t statistic. Thirty divided by fourteen point three is about two point one.

Step five: the p-value. Software gives about thirty-six degrees of freedom and a two-sided p-value of about point zero four three. That is below point zero five, so we reject the null hypothesis of equal means.

Step six: the interval. With thirty-six degrees of freedom the ninety-five percent critical value is about two point zero three. Two point zero three times fourteen point three is a margin of about twenty-nine milliseconds, so the interval runs from about one to about fifty-nine milliseconds.

Because assignment was random, the evidence points to caffeine as the cause, for people like these volunteers. The interval keeps that verdict honest: the true speed-up could be one millisecond, too small to matter, or nearly sixty.

Why Welch, and why those odd degrees of freedom? The older pooled t test assumes the two populations share one standard deviation. When the spreads differ, and especially when the smaller group is the more variable one, the pooled test raises false alarms far more or far less often than its stated five percent. The British statistician Bernard Welch, writing in Biometrika in the late 1930s and in 1947, kept the two variances separate and paid for the extra uncertainty with fewer, usually fractional, degrees of freedom. The number always lies between the smaller group size minus one and the total size minus two, here nineteen and thirty-eight, and a cautious hand method uses the smaller group size minus one. Welch's method costs almost nothing when the spreads are equal, so it is now the default.

The conditions are familiar: independent random samples or randomly assigned groups, and roughly normal data in each group or samples large enough to tolerate some skew.

The usual mistake is to add the two standard errors instead of the two variances. Forty over the square root of twenty is about eight point nine, and fifty over the square root of twenty is about eleven point two. Their sum, twenty point one, gives a t statistic near one point five and a p-value near point one four, a false verdict of no evidence. Standard errors combine like the two short sides of a right triangle, where the long side is shorter than the two added together.

Your turn. In a made-up trial, ten seedlings grown under red light average fifty-two millimeters with a standard deviation of six, and ten under blue light average forty-six millimeters with a standard deviation of eight. Find the standard error of the difference and the t statistic. Answer before going on.

The variance terms are three point six and six point four. Their sum is ten, so the standard error is the square root of ten, about three point one six millimeters. The difference of six divided by three point one six gives a t statistic of about one point nine. Software gives about seventeen degrees of freedom and a two-sided p-value of about point zero seven five, so at the point zero five level we fail to reject the null hypothesis.

You can now compare two independent means with the Welch t test and interval, and explain why variances, not standard errors, are added.

## Key ideas

- The standard error of a difference between two independent sample means is the square root of each group's variance divided by its size, added together.
- The Welch two-sample t test keeps the two variances separate and uses software-computed degrees of freedom between the smaller group size minus one and the total size minus two.
- With made-up standard deviations of forty and fifty milliseconds, the caffeinated gum gap of thirty milliseconds gives t about two point one and a two-sided p-value of about point zero four three.
- The ninety-five percent interval for the gum difference, about one to fifty-nine milliseconds, shows the effect could be trivial or sizable.
- Adding the two standard errors instead of the two variances overstates the standard error and hides real differences.

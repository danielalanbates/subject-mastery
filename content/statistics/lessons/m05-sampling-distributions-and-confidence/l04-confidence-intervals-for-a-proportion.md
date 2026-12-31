# Confidence Intervals for a Proportion

An inspector tests twenty circuit boards chosen at random from a large shipment, and every one of them works. Feed that result into the standard recipe for a ninety-five percent interval and out comes a defect rate of zero, plus or minus zero. Nobody believes a shipment is flawless on the strength of twenty boards. Something in the recipe has broken, and seeing what broke shows when the recipe can be trusted.

The recipe follows the logic of the last lesson. The estimate is the sample proportion, the share of the sample with the trait. The margin of error is a critical value times the standard error, and the standard error of a proportion is the square root of the proportion times one minus the proportion, divided by the sample size. That formula needs the true proportion, which we do not know, so we put the sample proportion in its place and call the result the estimated standard error.

That substitution is where the inspector's recipe broke. With no defects in the sample, the sample proportion is zero, the estimated standard error is zero, and the margin vanishes. The deeper problem is shape. The recipe leans on the normal curve, and a count of successes is close to normal only when there are enough successes and enough failures that neither side is jammed against zero. So the recipe comes with conditions. First, the data come from a random sample. Second, the observations are independent, which holds when the sample is less than about a tenth of the population. Third, the large-counts condition: at least ten successes and at least ten failures in the sample. Textbooks differ here, some asking for five and some for fifteen; this course uses ten.

Here is a worked case with made-up figures. A city surveys 600 randomly chosen households, and 210 say they compost their food scraps.

Step one: find the sample proportion. Two hundred ten divided by 600 is point three five.

Step two: check the conditions. The sample is random, 600 households are a tiny share of a city, and 210 successes and 390 failures are both well above ten.

Step three: find the estimated standard error. Point three five times point six five is point two two seven five. Divided by 600 that is about point zero zero zero three eight, and its square root is about point zero one nine five, just under two percentage points.

Step four: find the margin of error. One point nine six times point zero one nine five is about point zero three eight, or three point eight percentage points.

Step five: build the interval. Point three five minus point zero three eight is point three one two, and plus is point three eight eight.

Step six: interpret in context. We are ninety-five percent confident that between about thirty-one and thirty-nine percent of the city's households compost, meaning that the method used captures the true share in about ninety-five percent of samples.

Often the question comes before the data: how many people must we survey? The required sample size is the critical value divided by the desired margin, squared, then multiplied by the proportion times one minus the proportion. With no guess at the proportion, use one half, where the proportion times one minus itself is largest, so the plan never falls short. For a margin of two percentage points at ninety-five percent confidence, one point nine six divided by point zero two is ninety-eight. Ninety-eight squared is 9,604, and a quarter of that is 2,401 people. If an earlier survey suggested about thirty-five percent, the product is point two two seven five instead, and about 2,185 would do. The same arithmetic explains why a poll of about 1,000 people reports a margin of about three points.

Back to the circuit boards. The large-counts condition failed, so the standard recipe does not apply. Better methods exist for small counts, such as the Wilson interval of 1927, which software computes. For the special case of zero events, a quick rule called the rule of three gives an approximate ninety-five percent upper limit of three divided by the sample size. For twenty boards that is fifteen percent. Twenty clean boards are consistent with a defect rate as high as about one in seven.

The usual mistake is to read the margin of error as covering every kind of error. It covers only the chance variation of random sampling. If the households that answered the survey cared more about the environment than those that refused, the whole interval sits in the wrong place, and the margin cannot show it. Nonresponse, undercoverage and question wording, from the lesson on bias, all lie outside it.

Your turn. A planner wants a margin of error of four percentage points at ninety-five percent confidence and has no idea of the proportion. How many households should be surveyed? Answer before going on.

One point nine six divided by point zero four is forty-nine. Forty-nine squared is 2,401, and a quarter of that is 600 and a quarter. Round up, always, to 601, since 600 would fall just short. That fits the composting survey: 600 households gave a margin under four points because thirty-five percent is not one half.

You can now build and interpret an interval for a proportion, check its three conditions, recognize when the counts are too small, and plan the sample size for a chosen margin of error.

## Key ideas

- An interval for a proportion is the sample proportion plus or minus a critical value times the estimated standard error, which uses the sample proportion in the formula.
- The method needs a random sample, a sample under about a tenth of the population, and at least ten successes and ten failures.
- In the made-up survey, 210 of 600 households composting gives a ninety-five percent interval from about thirty-one to thirty-nine percent.
- The sample size for a chosen margin is the critical value over the margin, squared, times the proportion times one minus it, using one half when no guess exists.
- The margin of error covers only random sampling variation, not nonresponse, undercoverage or biased wording.

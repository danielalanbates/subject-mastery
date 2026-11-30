# One-Sample Tests for Means and Proportions

Imagine you manage a small coffee shop that promises an average wait of three minutes, and a skeptical board suspects the true average is longer. To check, you record the wait times of ten randomly chosen customers one morning. This scenario captures the essence of a one-sample test for a mean: you have one group of observations and a single population parameter to test against a specific claim.

Building on our previous lesson, we use a test statistic to summarize the distance between our observed data and the null hypothesis. Today we apply this logic to two common situations. When the parameter is a population mean and the standard deviation is unknown, we use a one-sample t test. When the parameter is a population proportion, we use a one-sample z test. Both follow the same steps: state hypotheses, check conditions, compute the test statistic, find the p-value, and interpret the result.

Let us test the mean wait time. Suppose your ten morning measurements in minutes are seven, two, three, four, five, three, two, six, three, and four. The sample size is ten. Adding these values yields thirty-nine, giving a sample mean of three point nine minutes. The sample standard deviation measures how far observations typically fall from the mean. Using the standard formula, we obtain a sample standard deviation of about one point six six minutes.

Next, state the hypotheses. The null hypothesis is that the true population mean wait time equals three minutes. The alternative hypothesis is that the true population mean is greater than three minutes. Because our alternative is one-sided, we will examine the upper tail of the t distribution. Before proceeding, we must verify our conditions: a random sample, independent observations, and an approximately normal distribution of wait times since the sample size is small.

Assuming these conditions hold, we compute the test statistic. The one-sample t statistic equals the sample mean minus the hypothesized mean, divided by the standard error of the mean. The standard error is the sample standard deviation divided by the square root of the sample size. Here, one point six six divided by the square root of ten gives about zero point five three. The sample mean of three point nine minus the hypothesized mean of three is zero point nine, and dividing zero point nine by zero point five three gives a t value of about one point seven.

To find the p-value, we ask software for the probability of obtaining a t statistic of one point seven or greater with nine degrees of freedom. This tail probability is approximately point zero six, or six percent. Because this p-value is slightly above our significance level of five percent, we fail to reject the null hypothesis. The data do not provide sufficient evidence to conclude that the average wait time is over three minutes.

Now consider proportions. Suppose you survey fifty customers and find that forty-three would recommend your coffee shop. You want to test whether the true proportion exceeds eighty percent. Here we use a one-sample z test for a proportion. The sample proportion is forty-three divided by fifty, which equals point eight six, or eighty-six percent. The null hypothesis is that the true proportion equals point eight zero, and the alternative hypothesis is that the true proportion is greater than point eight zero.

The conditions for a proportion test require a random sample, independence, and a sufficiently large sample size. Under the null hypothesis, the expected number of successes is forty and failures is ten. Because both are at least ten, the normal approximation is justified. The test statistic is the difference between the sample proportion and the null proportion, divided by the standard error of the proportion. This standard error is the square root of point eight zero times point two zero, divided by fifty, which equals about zero point zero five six six.

Dividing our difference of point zero six by this standard error gives a z value of approximately one point zero six. This value corresponds to a p-value of about fourteen percent, well above the traditional five percent threshold. Consequently, we fail to reject the null hypothesis. We lack sufficient evidence to claim that more than eighty percent of customers would recommend the shop. Both examples follow the exact same logical framework, differing only in the specific sampling distribution used for the test.

## Key ideas
- A one-sample t test evaluates a population mean when the standard deviation is unknown, using the t distribution.
- A one-sample z test evaluates a population proportion using the standard normal distribution when expected success and failure counts are at least ten.
- Both tests require checking conditions such as random sampling, independence, and appropriate data distribution shape.
- The p-value measures the probability of obtaining a test statistic at least as extreme as observed, assuming the null hypothesis is true.
- Conclusions must be interpreted in context, stating whether the evidence is strong enough to reject the null hypothesis.

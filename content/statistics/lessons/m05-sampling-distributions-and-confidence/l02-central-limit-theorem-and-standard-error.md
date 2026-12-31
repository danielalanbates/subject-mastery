# The Central Limit Theorem and Standard Error

Wyoming has fewer than six hundred thousand residents. California has about thirty-nine million. Yet a pollster needs about the same number of interviews in each state for equally precise estimates. The first lesson of this course promised to explain why accuracy depends on how many are measured, not on what fraction of the population they are, and to measure the typical error exactly.

The standard error of a statistic is the standard deviation of its sampling distribution: the typical distance between the statistic and the parameter, across all the samples that could have been drawn. For a sample mean, the standard error is the population standard deviation divided by the square root of the sample size.

Why a square root? Averaging lets errors cancel, but only partly. Take as given one fact: when independent quantities are added, their variances add. With a sample size of n, the total of the values has n times the variance of one value. Dividing the total by n to get the mean divides the variance by n squared, leaving one value's variance divided by n. Its square root is the population standard deviation divided by the square root of n.

Notice what the formula leaves out: the size of the population. Whether 1,000 people are drawn from Wyoming or California, each draw has almost exactly the same chances, because removing a thousand people barely changes the mix in so large a pool. A small correction exists for samples that are a sizable share of the population, but for 1,000 interviews in Wyoming it changes the standard error by less than a tenth of one percent.

A proportion is a mean too: the mean of answers coded one for yes and zero for no. Its standard error is the square root of the proportion times one minus the proportion, divided by the sample size. It is the binomial count's standard deviation from module four, divided by the number of trials. For a poll of 1,000 on a question splitting near half and half, that is the square root of point two five divided by 1,000, about point zero one six, so about one and a half percentage points, in either state.

Now the shape. The central limit theorem concerns random samples of independent observations from a population with a finite standard deviation. It says that the sampling distribution of the sample mean comes closer to a normal curve as the sample size grows, whatever the population's shape. Abraham de Moivre found the special case for coin counts in 1733, and Pierre-Simon Laplace gave a general version in 1810. The reason is counting: an extreme average needs nearly every draw to be extreme in the same direction, while a middling average can arise from countless mixtures of highs and lows.

Here is a worked case with made-up figures. At a café, four customers in five buy only a coffee for two dollars, and one in five adds lunch for a total of twelve dollars. The population of spending has a mean of four dollars and a standard deviation of four dollars, and its shape is two spikes, with a long reach to the right.

Step one: for a single customer, the standard error is just the population standard deviation, four dollars.

Step two: the average of four customers. The standard error is four divided by the square root of four, which is two dollars. The likeliest averages are two dollars and four fifty, about forty-one percent each, then seven dollars at fifteen percent, with a thin tail out to twelve. Still lopsided.

Step three: the average of twenty-five customers. The standard error is four divided by five, eighty cents. The averages now pile into one hump near four dollars, almost symmetric, with a slightly longer right tail.

Step four: the average of one hundred customers. The standard error is four divided by ten, forty cents, and the hump is very close to a normal curve. Quadrupling the sample from twenty-five to one hundred halved the standard error.

Step five: check with a proportion. The share of a hundred customers who buy lunch has standard error the square root of point two times point eight divided by one hundred, which is point zero four. Each lunch adds ten dollars, and ten times point zero four is forty cents, a match.

How large is large enough? Textbooks differ. This course uses the common rule of thumb of about thirty for a moderately skewed population; a symmetric one needs far fewer, and a strongly skewed one, such as incomes, can need many more.

The usual mistake is to think that doubling the sample halves the error. With the sample size under a square root, halving the standard error takes four times the sample. A poll of 4,000 has half the standard error of a poll of 1,000, at roughly four times the cost.

Your turn. What is the standard error of the average spend for 400 café customers, and how many customers would bring it down to ten cents? Answer before going on.

The square root of 400 is twenty, and four dollars divided by twenty is twenty cents. Ten cents is half of that, so the sample must be four times as large: 1,600 customers.

You can now compute the standard error of a mean or a proportion and explain why it shrinks with the square root of the sample size. You can also explain why averages become normal. Those are the two facts an interval estimate needs.

## Key ideas

- The standard error of a statistic is the standard deviation of its sampling distribution, the typical distance between the statistic and the parameter.
- The standard error of a mean is the population standard deviation divided by the square root of the sample size, and the population's size hardly matters when the sample is a small share of it.
- The standard error of a proportion is the square root of the proportion times one minus the proportion, divided by the sample size.
- The central limit theorem says sample means from independent observations become approximately normal as the sample grows, whatever the population's shape.
- Halving a standard error takes four times the sample, as when the made-up café's eighty cents for twenty-five customers became forty cents for one hundred.

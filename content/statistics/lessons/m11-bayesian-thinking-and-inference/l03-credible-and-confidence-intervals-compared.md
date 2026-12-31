# Credible and Confidence Intervals Compared

In 2014 the psychologists Rink Hoekstra, Richard Morey, Jeffrey Rouder and Eric-Jan Wagenmakers gave a short quiz to about one hundred twenty researchers and nearly five hundred students at Dutch universities. Each person read about a study reporting a ninety-five percent confidence interval for a mean, running from point one to point four, and judged six statements about it. One statement said, in effect, that there is a ninety-five percent probability that the true mean lies between point one and point four. All six statements were false. On average every group endorsed more than three of them, and the researchers did no better than first-year students. Why is that natural sentence false, and is there any interval of which it is true?

Module five gave the first half of the answer. A ninety-five percent confidence interval comes from a method that captures the true value in about ninety-five percent of repeated samples. Once the interval is computed, the true mean is either inside it or not; in the frequency view of probability, a fixed number has no probability of being anywhere. The ninety-five percent describes the method, not this interval.

The second half comes from this module. A Bayesian treats the unknown parameter as uncertain in our knowledge, and so describes it with a posterior distribution, as in the previous lesson. A ninety-five percent credible interval is a stretch of values holding ninety-five percent of the posterior probability. The usual choice cuts two and a half percent from each end of the posterior. For that interval, the sentence in the quiz is true, with one condition attached: the probability is computed given the prior and the data.

Here is a worked case with made-up numbers. A ferry company checks one hundred crossings, and thirty leave late.

Step one: the confidence interval. The sample proportion is point three. Its standard error is the square root of point three times point seven divided by one hundred, about point zero four six. The margin is one point nine six times that, about point zero nine. The interval runs from about twenty-one to thirty-nine percent.

Step two: a Bayesian analysis with a flat prior. Start from the beta distribution with shape numbers one and one. Add thirty late crossings and seventy on time, giving a posterior with shape numbers thirty-one and seventy-one.

Step three: the credible interval. Software cuts two and a half percent of the posterior probability from each end, leaving about twenty-two to forty percent.

Step four: compare. The two intervals nearly coincide. That is no accident. With a flat prior, the posterior has the same shape as the likelihood, and with a hundred observations that shape is close to a normal curve centered near the sample proportion, with a spread close to the standard error.

Step five: compare meanings. The company may say: given a flat prior and these data, there is a ninety-five percent probability that the true share of late crossings lies between twenty-two and forty percent. From the confidence interval it may say only that it used a method that captures the true share in about ninety-five percent of samples. Similar numbers, different claims.

Step six: change the prior. Suppose last year's records showed one crossing in five late, and the company treats that record as worth fifty crossings, a beta prior with shape numbers ten and forty. The posterior has shape numbers forty and one hundred ten. Its mean is forty divided by one hundred fifty, about point two seven, and its credible interval runs from about twenty to thirty-four percent. Now the two intervals differ, because the Bayesian one carries last year's information and the confidence interval does not.

The usual mistake is to decide that, because the numbers so often agree, the distinction is pedantry, and to read every confidence interval as a probability statement. Step six shows why that fails. The probability attached to a credible interval is only as sound as its prior, and two analysts with different priors will report different intervals from the same data, each correct given its own starting point. The confidence interval makes a different promise, about long-run performance, and it keeps that promise whatever anyone believes. A credible interval makes no such promise. Built on a badly chosen prior, it can miss the true value far more often than one time in twenty. Each interval answers its own question, and a careful report says which question it is answering.

Your turn. Suppose the company had checked four hundred crossings and found one hundred twenty late, the same share. With a flat prior, will the credible interval and the confidence interval move closer together or further apart, and about how wide will each be? Answer before going on.

They move closer, and both get narrower. Four times as many crossings cut the standard error in half, to about point zero two three, so the confidence interval runs from about twenty-five and a half to thirty-four and a half percent. The flat-prior credible interval runs from about twenty-five point seven to thirty-four point seven percent. The two now differ by only a fraction of a point at each end, because with more data the likelihood dominates the posterior and its shape is even closer to a normal curve.

You can now build a credible interval from a beta posterior, explain why it often matches a confidence interval, and state what each one claims.

## Key ideas

- A ninety-five percent confidence interval comes from a method that captures the true value in about ninety-five percent of repeated samples, and it is not a probability statement about one computed interval.
- A ninety-five percent credible interval holds ninety-five percent of the posterior probability, so it does say the parameter lies inside with probability point nine five, given the prior and the data.
- For thirty late ferry crossings in one hundred, the confidence interval runs from about twenty-one to thirty-nine percent and the flat-prior credible interval from about twenty-two to forty percent.
- With a flat prior and a large sample the two intervals nearly agree in number, because the posterior then follows the likelihood and is close to normal.
- An informative prior moves the credible interval, and only the confidence interval carries a guarantee about how often its method captures the truth.

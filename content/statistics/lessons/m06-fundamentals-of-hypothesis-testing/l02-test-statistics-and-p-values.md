# Test Statistics and p-Values

In The Design of Experiments, published in 1935, Ronald Fisher described a test for a lady who said she could taste whether the milk or the tea had been poured into the cup first. His design served eight cups in random order, four of each kind, and asked her to pick out the four with milk poured first. How well must she do before we stop putting her success down to guessing? Answering takes two tools, a test statistic and a p-value. Fisher, whose methods run through this course, also promoted eugenics, as Francis Galton and Karl Pearson did before him, and that record belongs beside his statistical work.

The null hypothesis is that she cannot tell the difference, so her choice of four cups is as good as a random choice. The alternative, one-sided, is that she does better than random.

A test statistic is a single number computed from the data that measures how far the data fall from what the null hypothesis predicts. Here the natural one is the number of milk-first cups she identifies correctly. If she is guessing, she should get about two of the four right on average.

To judge a score we need the test statistic's sampling distribution when the null is true, its null distribution. Here is the worked case.

Step one: count the possible choices. Choosing four cups out of eight can be done in seventy ways, as the counting of combinations in the mathematics course shows. If she is guessing, all seventy are equally likely.

Step two: count the ways to get all four right. There is exactly one: the four milk-first cups themselves.

Step three: count the ways to get exactly three right. She must choose three of the four milk-first cups, which can be done four ways, and one of the four tea-first cups, also four ways. Four times four is sixteen.

Step four: count the rest. Exactly two right can happen six times six, thirty-six ways. Exactly one right, sixteen ways, and none right, one way. The counts one, sixteen, thirty-six, sixteen and one add to seventy, which checks the work. The null distribution is symmetric around two.

Step five: compute the p-value. The p-value is the probability, computed assuming the null hypothesis is true, of a test statistic at least as extreme as the one observed. If she gets all four right, only one choice in seventy is that extreme, so the p-value is one seventieth, about point zero one four. If she gets three right, the results at least that extreme are three or four correct, seventeen choices, so the p-value is seventeen seventieths, about point two four. A guesser does that well roughly one time in four.

Why "at least as extreme" and not the probability of the exact result? Because exact results become improbable whenever there are many possible outcomes. Toss a fair coin 1,000 times, and the chance of exactly five hundred heads, the single likeliest outcome, is only about point zero two five. Judged by exact probability, the most typical result would look suspicious. The tail asks the right question: how often would chance alone do this well or better?

A small p-value means the data would be surprising if the null were true. How small is small enough? The significance level is a cutoff chosen before seeing the data, and when the p-value falls at or below it, the result is called statistically significant and we reject the null hypothesis. Otherwise we fail to reject it, which is not the same as showing it true. In his 1925 book Statistical Methods for Research Workers, Fisher suggested one in twenty as a convenient line, and point zero five became the usual convention. By that standard a perfect score rejects guessing, and three correct does not.

Most test statistics have a standard form: the statistic minus the value the null predicts, divided by the standard error. It counts standard errors between the data and the null's prediction, and normal or t areas give the p-value, as the next lesson shows.

The usual mistake is to read the p-value as the probability that the null hypothesis is true. A p-value of one seventieth says that if she were guessing, a perfect score would happen about one time in seventy. It does not say there is a one in seventy chance she is guessing. That is the swapped conditional behind the prosecutor's fallacy, from the lesson on conditional probability. How likely she is to be guessing also depends on how believable her claim was beforehand, a question for the module on Bayesian thinking. For the same reason, a p-value is not the probability that the result was due to chance.

Your turn. Suppose the test had used only six cups, three of each, and she picked all three milk-first cups correctly. What is the p-value, and could any score on this smaller test fall below five percent? Answer before going on.

Choosing three cups of six can be done twenty ways, and only one is perfect, so the p-value is one twentieth, exactly point zero five. No score can do better, so a six-cup test can reach the line but never fall below it. A design must give strong evidence room to show itself.

You can now build a test statistic, find its null distribution by counting, compute a p-value from the tail, and say exactly what that p-value does and does not mean.

## Key ideas

- A test statistic measures how far the data fall from what the null hypothesis predicts, often as a number of standard errors.
- The p-value is the probability, computed assuming the null hypothesis is true, of a test statistic at least as extreme as the one observed.
- In Fisher's eight-cup tea test, a perfect score has a p-value of one seventieth, while three correct has a p-value of seventeen seventieths.
- A result is statistically significant when the p-value falls at or below a significance level chosen in advance, by convention point zero five.
- The p-value is not the probability that the null hypothesis is true, and failing to reject the null does not prove it.

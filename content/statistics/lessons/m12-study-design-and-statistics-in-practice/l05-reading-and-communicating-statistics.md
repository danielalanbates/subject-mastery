# Reading and Communicating Statistics Honestly

On the twenty-sixth of October 2015, the International Agency for Research on Cancer, part of the World Health Organization, classified processed meat as carcinogenic to humans. It estimated that each fifty-gram portion eaten daily raises the risk of colorectal cancer by about eighteen percent. Because the agency's classification put processed meat in the same group as tobacco smoking, many headlines set bacon beside cigarettes. But that group describes how strong the evidence is that something causes cancer, not how large the risk is. What does an eighteen percent increase mean for an actual person? Answering that question is the core skill of this lesson: every honest number tells you, in effect, out of how many.

An eighteen percent increase is a relative risk: the risk in one group divided by the risk in another, here one point one eight. A relative risk cannot be turned into a chance of harm without a starting point, the baseline risk. Here is a worked case. The baseline below is made up for clean arithmetic, though it is of a realistic order.

Step one: read the relative risk. An eighteen percent increase means the risk is multiplied by one point one eight.

Step two: choose a baseline. Suppose that in some group, five people in a hundred, or fifty in a thousand, would develop the disease over a lifetime.

Step three: apply the multiplier. Fifty times one point one eight is fifty-nine. Among a thousand similar people who ate the extra portion daily, about fifty-nine would develop it.

Step four: find the absolute difference. Fifty-nine minus fifty is nine in a thousand, nine tenths of a percentage point.

Step five: turn it around. A thousand divided by nine is about one hundred eleven. On these figures, about one hundred eleven people would have to eat the extra portion daily for a lifetime for one additional case to occur.

Step six: report it. "About fifty-nine cases in a thousand instead of fifty" lets a reader weigh the change. "Eighteen percent higher risk" does not. Both are true; only one is complete. And all of it describes the evidence, not advice to any person.

The usual mistake is to hear a relative increase as an absolute chance, as though eighteen percent higher risk meant an eighteen percent chance of cancer. The two can differ by a factor of twenty or more. The same trap works in reverse for benefits. A treatment that halves a risk from two in a thousand to one in a thousand helps one person in a thousand. Module seven drew the related line between percent and percentage points.

Graphs mislead in parallel ways, and the listener should be able to check one in words. A bar chart's bars are meant to have lengths proportional to the values. If the vertical axis starts well above zero, small differences look enormous. A line chart of a trend can be made rising or falling by choosing the starting year, so ask why the window starts where it does. Two lines plotted against two different vertical scales can be made to cross wherever the designer likes. And a single striking number, a best month or the one study out of many that worked, is cherry-picking unless the rest are shown.

Your turn. A bar chart compares two brands' customer ratings, fifty and fifty-two, but its vertical axis starts at forty-eight. How many times taller does the larger bar look, and how much larger is the rating really? Answer before going on.

Measured from forty-eight, the bars are two and four units tall, so the larger one looks twice as tall. The rating is fifty-two divided by fifty, only four percent larger. A bar chart should start at zero; a chart that must zoom in should say so plainly and use dots or lines, which do not invite comparing lengths.

Communicating honestly turns this course into habits. Give absolute risks with their denominators, and natural frequencies as module three did. Give an interval, not just a point estimate, and say whether it is a confidence or a credible interval. Put an effect size beside any p-value. Say whether the data came from an experiment or from observation, how the sample was drawn and how many people answered, and how many analyses were run before the one reported. Each of those habits answers a mistake this course has named.

The same habits carry into data science and machine learning, where prediction models are, at heart, the regression and logistic regression of modules eight and nine fitted to far larger data. Overfitting, from module nine, is why such models are judged on data held back from fitting. A model trained on a biased sample inherits the bias, just as a poll inherits a flawed frame. And a single accuracy figure can hide very different error rates for different groups, so honest reporting breaks results down by group.

The upper-division lessons build on this foundation. They cover the mathematics of joint distributions and limit theorems, the theory behind likelihood and optimal tests, and generalized linear models for counts and yes-or-no outcomes. They go on to time series and forecasting, methods for many variables at once, and computer simulation, including the methods that make large Bayesian models practical.

You can now translate a relative risk into absolute terms, check a graph's scale by ear, and report a finding so that a reader can judge it.

## Key ideas

- A relative risk is the risk in one group divided by the risk in another, and it means little without the baseline risk.
- With a made-up baseline of fifty in a thousand, an eighteen percent increase gives about fifty-nine in a thousand, an absolute rise of nine in a thousand, or one extra case for about every one hundred eleven people.
- A bar chart whose axis starts above zero exaggerates differences: bars for fifty and fifty-two drawn from forty-eight make a four percent difference look like a doubling.
- Honest reports give absolute numbers with denominators, intervals, effect sizes, the study design, the sampling and the number of analyses run.
- Prediction models in machine learning face the same issues of overfitting, biased samples and errors hidden in averages that statistics addresses.

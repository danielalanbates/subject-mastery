# The Normal Curve and the Empirical Rule

In 1924 Walter Shewhart, an engineer at Western Electric, the manufacturing arm of the Bell telephone system, wrote a short memo containing the first control chart. As his method developed, the chart plotted measurements from a production line over time, with limits drawn three standard deviations above and below the process average. A point outside the limits meant: stop and look for a cause. Why three? If the measurements follow a normal curve, a process that is running steadily throws a point outside those limits only about three times in a thousand. What is the normal curve, and where do rules like that come from?

A normal curve is a density curve with one peak, perfectly symmetric, shaped like a bell. Its peak sits at the mean, which is also the median. On each side it falls away, slowly at first, then steeply, then flattening into thin tails that come ever closer to the axis without touching it. Two numbers fix a normal distribution completely: its mean, often written mu, which sets the center, and its standard deviation, often written sigma, which sets the spread. Change the mean and the whole bell slides along the axis. Increase the standard deviation and the bell grows wider and lower, because the area under it must stay one. You can even locate the standard deviation on the curve. Near the peak the curve bends downward like a dome, and farther out it bends upward like the inside of a bowl. The points where the bending changes lie exactly one standard deviation on either side of the mean.

The curve entered mathematics in 1733, when Abraham de Moivre found it as an approximation to binomial probabilities for large numbers of trials. In 1809 Carl Friedrich Gauss used it as a law for errors in astronomical measurements, which is why it is also called the Gaussian curve. Why does it turn up so often? A measurement built from many small, independent influences, each nudging it up or down a little, tends to follow a normal curve whatever the influences are. Module five makes that precise as the central limit theorem.

Every normal curve, whatever its mean and standard deviation, has the same shares of area at the same number of standard deviations from the mean. The empirical rule gives the three that are worth memorizing. About sixty-eight percent of values lie within one standard deviation of the mean, about ninety-five percent within two, and about ninety-nine point seven percent within three. Because the curve is symmetric, each share splits evenly between the two sides.

A worked case with made-up figures. A machine fills bags of rice, and the weights follow a normal curve with a mean of five hundred grams and a standard deviation of four grams.

Step one: one standard deviation. About sixty-eight percent of bags weigh between four hundred ninety-six and five hundred four grams.

Step two: two standard deviations. About ninety-five percent weigh between four hundred ninety-two and five hundred eight grams.

Step three: three standard deviations. About ninety-nine point seven percent weigh between four hundred eighty-eight and five hundred twelve grams. These are Shewhart's limits for single bags, and a bag outside them should send someone to inspect the machine.

Step four: a tail. What share of bags weigh more than five hundred eight grams? Five percent lie beyond two standard deviations, and by symmetry half of that is on the high side, so about two and a half percent.

Step five: a half interval. What share weigh between five hundred and five hundred four grams? That is half of the middle sixty-eight percent, about thirty-four percent.

Step six: the other tail. What share weigh less than four hundred ninety-six grams? Thirty-two percent lie outside one standard deviation, and half of that is on the low side, about sixteen percent.

The usual mistake is to apply the empirical rule to data that are not roughly normal. Take the exponential wait for a help-line call from the previous lesson, with calls at two per hour. Its mean is half an hour, and so is its standard deviation. Within one standard deviation of the mean means waits between zero and one hour, and the chance of that is one minus e to the power negative two, about eighty-six percent, not sixty-eight. Skewed data such as incomes and waiting times break the rule. Before using it, check that a histogram of the data looks roughly symmetric and bell-shaped.

Your turn. For the rice bags, what share weigh between four hundred ninety-two and five hundred four grams? Answer before going on.

Split the interval at the mean. From four hundred ninety-two up to five hundred is two standard deviations below the mean, half of ninety-five percent, so forty-seven and a half percent. From five hundred up to five hundred four is one standard deviation above, half of sixty-eight percent, so thirty-four percent. Together that is about eighty-one and a half percent.

You can now describe a normal curve by its mean and standard deviation, explain why it appears so often, and use the empirical rule and symmetry to find approximate shares at whole numbers of standard deviations. For distances that are not whole numbers, software turns any z-score into an exact area.

## Key ideas

- A normal distribution is a symmetric, single-peaked bell curve fixed completely by its mean and standard deviation.
- The curve changes from bending downward to bending upward exactly one standard deviation on each side of the mean.
- The empirical rule says about sixty-eight, ninety-five and ninety-nine point seven percent of values lie within one, two and three standard deviations of the mean.
- With a mean of five hundred grams and a standard deviation of four, about two and a half percent of bags weigh more than five hundred eight grams.
- Measurements built from many small independent influences tend to be normal, which is why de Moivre and Gauss met the curve in binomial counts and measurement errors.
- The empirical rule fails for skewed data: an exponential wait falls within one standard deviation of its mean about eighty-six percent of the time.

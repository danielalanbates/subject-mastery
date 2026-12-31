# Continuous Distributions and Density Curves

At the 2009 World Championships in Berlin, Usain Bolt ran one hundred meters in a world record nine point five eight seconds. Official times are given to the hundredth of a second, so that figure really stands for a small range of possible times. What is the probability that a sprinter's true time is exactly nine point five eight seconds, with zeros forever after the eight? The answer is zero, and seeing why is the key to every continuous measurement.

A continuous random variable can take any value in an interval: a time, a length, a weight. Its values cannot be listed one by one, because between any two of them lie infinitely many more. Suppose each exact value had some positive probability, however small. Infinitely many of them, all inside one interval, would add up to more than one, which is impossible. So for a continuous variable, probability belongs to intervals, not to single values.

The tool that carries those probabilities is a density curve: a curve that never dips below the horizontal axis and encloses a total area of exactly one beneath it. The probability that the variable falls in an interval is the area under the curve above that interval. One way to see where such a curve comes from is the histogram from the module on describing data. Measure more and more values, make the bars narrower and narrower, and scale each bar so that its area is the share of values it holds. The jagged tops smooth into a curve, and areas under that curve are the long-run shares. An exact value is an interval of zero width, and a strip of zero width has zero area. That is why, for a continuous variable, "less than five" and "at most five" have the same probability.

A worked case with two made-up waits. Trains on a line come every ten minutes, and you reach the platform at a random moment.

Step one: describe the distribution. Your wait is equally likely to fall anywhere between zero and ten minutes, so the density is flat, a level line over that stretch. This is the uniform distribution. For the area under it to be one, a rectangle ten minutes wide must be one tenth high, so the height is one tenth per minute.

Step two: find an interval's probability. The chance of waiting between three and seven minutes is the area of a strip four minutes wide and one tenth high, which is point four.

Step three: find a single value's probability. The chance of waiting exactly five minutes is zero. The chance of waiting less than five minutes is the area of a strip five wide, point five, the same as the chance of waiting at most five.

Step four: find the mean. A flat density balances at its middle, so the mean wait is five minutes.

Now a different wait. A made-up help line receives calls at random, independently, at an average rate of two per hour, so the number of calls in any period follows the Poisson model of the previous lesson. How long until the next call?

Step five: link the wait to the count. Waiting more than half an hour means no calls in that half hour. The Poisson mean for half an hour is one, so the probability of no calls is e to the power negative one, about point three six eight. In general, the chance of waiting longer than some time is e to the power of negative the rate times that time. This wait has the exponential distribution. Its density starts at its highest point at zero and falls steadily, with a long tail to the right.

Step six: find the center. The mean wait is one divided by the rate, half an hour. Because the distribution is skewed right, the median is smaller, about twenty-one minutes, the point that splits the area in half.

Step seven: notice the exponential's odd property. If you have already waited half an hour with no call, the chance of waiting another half hour is still about point three six eight. Calls arrive independently, so the line has no memory of how long it has been quiet. This memoryless property belongs to the exponential alone among continuous distributions.

The usual mistake is to read the height of a density curve as a probability. Heights are probability per unit of measurement, and only areas are probabilities. Measure the train wait in hours instead of minutes, with trains every half hour, and the flat density over that half hour must be two high to enclose an area of one. A height of two is no contradiction, because no probability is ever read from the height alone.

Your turn. A made-up bus comes every twenty minutes and you arrive at a random moment. What is the height of the density for your wait, and what is the probability that you wait less than five minutes? Answer before going on.

The wait is uniform between zero and twenty minutes, so the height is one twentieth per minute, making the total area one. Waiting less than five minutes is a strip five wide and one twentieth high, an area of one quarter.

You can now explain why a single exact value of a continuous variable has probability zero, find probabilities as areas under a density curve, and work with the uniform and exponential distributions. The density curve the rest of the course leans on most is the bell-shaped normal curve.

## Key ideas

- A continuous random variable takes any value in an interval, and probabilities are areas under a density curve whose total area is one.
- Any single exact value of a continuous variable has probability zero, so "less than" and "at most" give the same probability.
- A uniform distribution on an interval has a flat density whose height is one divided by the interval's width, as one tenth per minute for a wait of up to ten minutes.
- The exponential distribution describes the wait between Poisson events, the chance of waiting longer than a time is e to the power of negative the rate times that time, and its mean is one divided by the rate.
- A density's height is probability per unit, not a probability, and it can exceed one.

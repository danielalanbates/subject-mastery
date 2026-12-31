# Measures of Spread and Standard Deviation

Around 1950 Gilbert Daniels, a young researcher working for the United States Air Force, studied body measurements of more than four thousand pilots. Cockpits had been built to fit the average pilot. Daniels picked ten dimensions that matter in a cockpit, such as height, chest circumference and arm length, and counted how many pilots were near the average on all ten. Even with a generous idea of "near", the answer was none. An average alone hides how much individuals differ. How do we put a number on that spread?

The simplest answer is the range, the largest value minus the smallest. It is easy, but it rests on just two values, the most extreme ones, so a single odd value can double it.

A sturdier answer uses quartiles. The first quartile is the median of the lower half of the ordered data, and the third quartile is the median of the upper half. Textbooks and software differ on how to split the halves when the number of values is odd; this course leaves the median out of both halves. The interquartile range is the third quartile minus the first, the width of the middle half of the data. Because it ignores the outer quarters, extreme values cannot move it much.

The third answer uses every value, by asking how far each one sits from the mean. Here is a worked case with made-up data: how many minutes late a bus was on five mornings, namely two, four, four, five and ten.

Step one: the mean. The values add to twenty-five, so the mean is five minutes late. For comparison, the range is ten minus two, eight minutes, and the quartiles are three and seven and a half, so the interquartile range is four and a half minutes.

Step two: the deviations, each value minus the mean. They are negative three, negative one, negative one, zero and positive five. Notice that they add to zero. That always happens, because the mean is the balance point, so the plain average of the deviations is useless as a measure of spread.

Step three: square each deviation, which removes the signs. The squares are nine, one, one, zero and twenty-five, and they add to thirty-six. Call this the sum of squares.

Step four: divide the sum of squares by one less than the number of values. Thirty-six divided by four is nine. This is the sample variance, and its units are squared minutes.

Step five: take the square root to return to minutes. The square root of nine is three, so the sample standard deviation is three minutes. In words: on a typical morning, the bus's lateness differs from its average of five minutes by roughly three minutes.

Why divide by four, one less than the five values? The deviations were measured from the sample mean, and the sample mean is not the true long-run mean of this bus; it is the center of these particular five mornings. Of all possible centers, the sample mean is the one that makes the sum of squares smallest. Suppose the bus's true long-run average were six minutes late. Measured from six, the squared deviations are sixteen, four, four, one and sixteen, which add to forty-one, more than thirty-six. So deviations from the sample mean run small, and dividing by the full sample size would understate the spread on average. Dividing by one less makes up for it exactly on average, so the sample variance neither overstates nor understates the population variance in the long run. There is a second way to see it. The deviations must add to zero, so once four of them are known the fifth is forced. Only four of the five carry independent information, a count statisticians call the degrees of freedom.

This course follows the usual convention. For a sample, divide by one less than the sample size. For a whole population, measured completely, divide by the population size itself. Calculators often offer both. Dividing the bus data by five would give a variance of seven point two and a standard deviation of about two point seven minutes.

The usual mistake is to treat the standard deviation as resistant, like the interquartile range. It is not. In the bus data, the one ten-minute morning contributes twenty-five of the thirty-six in the sum of squares, because squaring magnifies large deviations. For skewed data or data with outliers, the median and interquartile range together give a fairer summary. For roughly symmetric data, the mean and standard deviation are the natural pair. A second slip is to report the variance as if it were in the original units: nine square minutes is not nine minutes.

Your turn. Find the sample variance and sample standard deviation of five made-up values: one, three, five, seven and nine. Answer before going on.

The mean is five. The deviations are negative four, negative two, zero, positive two and positive four. Their squares are sixteen, four, zero, four and sixteen, which add to forty. Divided by four, that gives a sample variance of ten. The sample standard deviation is the square root of ten, about three point one six.

You can now measure spread with the range, the interquartile range, the variance and the standard deviation, and explain why a sample variance divides by one less than the sample size. The next lesson uses the quartiles and the standard deviation to say where a single value stands.

## Key ideas

- The range uses only the two extreme values, while the interquartile range, the third quartile minus the first, measures the middle half and resists outliers.
- Deviations from the mean always add to zero, so the variance averages their squares and the standard deviation is the square root of the variance.
- For bus delays of two, four, four, five and ten minutes, the sum of squares is thirty-six, the sample variance is nine square minutes and the sample standard deviation is three minutes.
- The sample variance divides by one less than the sample size because deviations from the sample mean run smaller than deviations from the true mean.
- The standard deviation is not resistant, because squaring magnifies large deviations.

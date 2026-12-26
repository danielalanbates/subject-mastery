# Percentiles, Box Plots, and z-Scores

At a checkup, a pediatrician may tell parents that their one-year-old is at the seventy-fifth percentile for weight. The number comes from a growth chart built from a large reference group of children, and it says where this child stands among children of the same age and sex. That is the question of this lesson: how do we say where one value stands within a distribution?

The first tool is the percentile. A value's percentile is the percentage of the data that lie at or below it. A child at the seventy-fifth percentile weighs as much as or more than about seventy-five percent of the reference children. Some books count only the values strictly below; this course uses "at or below". The median is the fiftieth percentile.

Three percentiles get their own names. The first quartile is the twenty-fifth percentile, the median is the fiftieth, and the third quartile is the seventy-fifth. They are found as in the previous lesson, as the medians of the lower and upper halves of the ordered data. The smallest value, the first quartile, the median, the third quartile and the largest value together make the five-number summary. Between each neighboring pair lies about a quarter of the data.

Here is a worked case with made-up data: the minutes seven students spent on one homework set, namely twelve, fifteen, sixteen, eighteen, twenty-one, twenty-three and forty-one.

Step one: find the median. The values are in order, and the fourth of the seven is eighteen.

Step two: find the quartiles. The lower half is twelve, fifteen and sixteen, so the first quartile is fifteen. The upper half is twenty-one, twenty-three and forty-one, so the third quartile is twenty-three. The five-number summary is twelve, fifteen, eighteen, twenty-three and forty-one.

Step three: find the interquartile range, the third quartile minus the first. Twenty-three minus fifteen is eight minutes.

Step four: apply the outlier rule. Multiply the interquartile range by one and a half, which gives twelve. Subtract twelve from the first quartile to get a lower fence of three, and add twelve to the third quartile to get an upper fence of thirty-five. Any value beyond a fence is flagged as a possible outlier. Forty-one is beyond thirty-five, so it is flagged. Nothing is below three.

Step five: describe the box plot. A box runs from fifteen to twenty-three on a scale of minutes, with a line inside at the median of eighteen, a little nearer the left end of the box than the right. A line called a whisker runs left from the box to twelve, the smallest value. On the right, the whisker would run to the largest value that is not an outlier, which is twenty-three, the edge of the box itself, so here it has no length. Forty-one is drawn as a lone dot far to the right.

Why one and a half interquartile ranges? John Tukey, who popularized the box plot in the 1970s, chose the multiplier as a practical rule. For data shaped like the symmetric bell curve met later in this course, it flags only about seven values in a thousand, so ordinary data rarely trip it, while values that really are strange usually do. A flag is an invitation to look. It may be a typing error or a real and interesting case, so it is never deleted just for being flagged.

Percentiles and box plots work for any shape. The third tool, the z-score, is most useful when the distribution is roughly symmetric. A z-score is the value minus the mean, divided by the standard deviation. It says how many standard deviations a value sits above or below the mean: positive above, negative below. Because it strips away units, it can compare values from different distributions. Suppose, in a made-up fishing contest, one angler lands a trout fifty centimeters long, in a lake where trout average forty centimeters with a standard deviation of five. Another lands a bass fifty-six centimeters long, where bass average forty-nine with a standard deviation of seven. The trout is ten centimeters above its average, and ten divided by five gives a z-score of two. The bass is seven above, and seven divided by seven gives one. The bass is longer, but the trout is the more exceptional fish for its kind, two standard deviations above its average against one.

The usual mistake is to confuse a percentile with a percent score. A student at the ninetieth percentile on a hard exam may have answered only sixty percent of the questions correctly; the percentile ranks the student against others, while the percent score counts correct answers.

Your turn. In the same made-up lake, perch average twenty-five centimeters with a standard deviation of two. What is the z-score of a perch twenty centimeters long? Answer before going on.

Twenty minus twenty-five is negative five, and negative five divided by two is negative two point five. The perch is two and a half standard deviations below the average perch, a very small fish for its kind.

You can now place any value within its distribution by its percentile, read a five-number summary and a box plot, flag outliers with the one and a half interquartile range rule, and compare values across distributions with z-scores. In the module on random variables, the normal curve turns z-scores into percentiles directly.

## Key ideas

- A value's percentile is the percentage of the data at or below it, and the quartiles are the twenty-fifth, fiftieth and seventy-fifth percentiles.
- The five-number summary of minimum, first quartile, median, third quartile and maximum is the skeleton of a box plot.
- The one and a half interquartile range rule flags values beyond fences set one and a half interquartile ranges outside the quartiles, as forty-one minutes is beyond the upper fence of thirty-five.
- A z-score is the value minus the mean, divided by the standard deviation, and it allows comparison across different distributions.
- A percentile is a rank among others, not a percentage of questions answered correctly.

# Residuals and the Coefficient of Determination

In 1897 Amos Dolbear, a physics professor at Tufts College, published a short note called "The Cricket as a Thermometer" in The American Naturalist. His rule, in the form still repeated today, says to count a cricket's chirps in fifteen seconds and add forty to get the temperature in degrees Fahrenheit. That is a straight line, and a straight line will always produce an answer. Two questions decide whether to trust it. Is a straight line the right shape for this relationship? And how much of the variation in temperature does the line account for? Residuals answer the first, and a number called r squared answers the second.

Here is a worked case with made-up data, built so that its least-squares line is exactly Dolbear's rule. On five evenings a cricket chirps twenty, twenty-five, thirty, thirty-five and forty times in fifteen seconds, and the temperatures are sixty-two, sixty-four, sixty-eight, seventy-four and eighty-two degrees. The least-squares line predicts the temperature as forty plus the chirp count.

Step one: the predictions. Forty plus each count gives sixty, sixty-five, seventy, seventy-five and eighty degrees.

Step two: the residuals, observed minus predicted. They are two, negative one, negative two, negative one and two degrees. They add to zero, as residuals from a least-squares line with an intercept always do.

Step three: the leftover variation. Square the residuals and add: four, one, four, one and four make fourteen. Call this the residual sum of squares.

Step four: the total variation. Suppose we ignored the chirps and predicted every evening at the mean temperature, seventy degrees. The misses would be negative eight, negative six, negative two, four and twelve. Their squares, sixty-four, thirty-six, four, sixteen and one hundred forty-four, add to two hundred sixty-four. Call this the total sum of squares.

Step five: the share explained. Using the chirps cut the squared misses from two hundred sixty-four to fourteen, removing two hundred fifty. Two hundred fifty divided by two hundred sixty-four is about point nine five.

That proportion is the coefficient of determination, written r squared. It is the share of the variation in the response, measured by the sum of squared deviations from its mean, that the straight-line relationship accounts for. In simple regression it equals the square of the correlation, so these five evenings have a correlation of about point nine seven, positive because the slope is positive. Here about ninety-five percent of the evening-to-evening variation in temperature is accounted for by the linear relationship with chirp rate. The remaining five percent is left in the residuals. "Accounted for" is a statement about prediction, not about cause.

Step six: the residual plot. Put the chirp counts on the horizontal axis and the residuals on the vertical axis, with a reference line at zero. The residuals start at two, dip to negative two in the middle, and climb back to two, a U shape like a smile. That pattern is a warning. The line runs too low at both ends and too high in the middle, so the true relationship in these data bends upward. A straight line is not quite the right form, even with r squared near point nine five.

A residual plot magnifies what the scatterplot shows faintly, because it strips away the trend and leaves only the misses. A healthy plot is a shapeless horizontal band centered on zero. A curve, like this U, says the form is wrong; try a curved model or transform a variable. A fan, with residuals spreading wider as the explanatory variable grows, says the scatter is not constant, which matters for the inference in the next lesson. A single residual far from the rest flags an unusual point.

The usual mistake is to treat a high r squared as proof that a straight line fits. The cricket data have r squared near point nine five and a clearly curved residual plot. The reverse error is to dismiss a low r squared. A weak but real straight-line trend, buried in wide scatter, can have r squared of point one and a perfectly patternless residual plot. That line is the right shape; it simply leaves most of the variation unexplained. Shape comes from the residual plot, and strength from r squared, so check both.

Your turn. A made-up regression of apartment rents on distance from a city center has a total sum of squares of two hundred and a residual sum of squares of fifty, and its slope is negative. What are r squared and the correlation? Answer before going on.

The line removes one hundred fifty of the two hundred, so r squared is one hundred fifty divided by two hundred, point seven five: three quarters of the variation in rent is accounted for by the linear relationship with distance. The correlation is the square root of point seven five, about point eight seven, given a negative sign because rent falls with distance. So r is about negative point eight seven. Squaring hides the direction, which is why the slope's sign must be checked.

You can now compute and read residuals, judge a residual plot, and calculate and interpret r squared.

## Key ideas

- A residual is observed minus predicted, and the residuals from a least-squares line with an intercept always add to zero.
- The coefficient of determination, r squared, is the share of the total sum of squares that the line removes, and in simple regression it equals the square of the correlation.
- Five made-up evenings fitted by Dolbear's rule of forty plus the chirps in fifteen seconds leave a residual sum of squares of fourteen out of a total of two hundred sixty-four, so r squared is about point nine five.
- A residual plot should be a shapeless band around zero; a curve signals the wrong form and a fan signals changing scatter.
- A high r squared does not show that a straight line is the right shape, and a low r squared does not show that it is the wrong one.

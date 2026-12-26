# Inference for the Regression Slope

In 1929 the astronomer Edwin Hubble published a scatterplot in the Proceedings of the National Academy of Sciences. For two dozen galaxies he plotted the speed of recession against estimated distance and fitted a straight line. The points scattered widely, yet the line rose: farther galaxies were receding faster. Two questions follow any such line. Could the true slope be zero, with the rise produced by chance scatter alone? And if not, how precisely does the sample pin the slope down? This lesson answers both, then keeps module five's promise of a prediction interval for one new case.

Think of the least-squares line from a sample as an estimate of a true regression line. That true line gives the mean response at each value of the explanatory variable, and individual responses scatter around it. The sample slope is a statistic; another sample would give another slope. Its standard error depends on two things. More scatter around the line makes the slope less certain. Wider spread in the explanatory values makes it more certain, because a line through points spread far apart is hard to tilt. So the standard error of the slope is the residual standard deviation divided by the square root of the sum of squared deviations of the explanatory variable. The residual standard deviation is the square root of the residual sum of squares divided by the sample size minus two. Two, because the slope and the intercept were both estimated, just as estimating a mean cost one degree of freedom.

Here is a worked case with made-up data from an experiment. Five rows of young trees in an orchard are randomly assigned one, two, three, four and five liters of extra water a day. Over a season they grow thirteen, twelve, sixteen, twenty and nineteen centimeters.

Step one: the line. The means are three liters and sixteen centimeters. The products of deviations add to twenty, and the squared water deviations add to ten, so the slope is two centimeters per liter. The intercept is sixteen minus two times three, which is ten centimeters.

Step two: the residuals. The line predicts twelve, fourteen, sixteen, eighteen and twenty, leaving residuals of one, negative two, zero, two and negative one. Their squares add to ten.

Step three: the residual standard deviation. Ten divided by three, the sample size minus two, is about three point three three, and its square root is about one point eight three centimeters.

Step four: the standard error of the slope is one point eight three divided by the square root of ten, about point five eight centimeters per liter.

Step five: the test. The null hypothesis says the true slope is zero, meaning extra water does not change mean growth. The t statistic is two divided by point five eight, about three point four six, with three degrees of freedom. Software gives a two-sided p-value of about point zero four, so we reject the null hypothesis. Because the water was randomly assigned, the evidence supports water as a cause of growth.

Step six: the interval for the slope. With three degrees of freedom the ninety-five percent critical value is about three point one eight, so the margin is about one point eight four. The true slope lies between about point one six and three point eight four centimeters per liter. Five rows show the effect is positive but barely measure its size.

Now the promise. At three liters the line predicts sixteen centimeters, and two questions need two intervals.

Step seven: the confidence interval for the mean response, the average growth of all rows given three liters. Its standard error here is the residual standard deviation divided by the square root of five, about point eight two. Multiplying by three point one eight gives a margin of about two point six, so the interval runs from about thirteen point four to eighteen point six centimeters.

Step eight: the prediction interval for one new row given three liters. That row has its own scatter around the true line on top of the line's uncertainty. The standard error becomes the residual standard deviation times the square root of one plus one fifth, which here is exactly two. The margin is about six point four, so the interval runs from about nine point six to twenty-two point four centimeters, more than twice as wide. Both intervals widen away from three liters, where the line's position is less certain.

These procedures need a straight-line form, independent observations, roughly constant scatter and roughly normal residuals, all checked with a residual plot. They also cover only chance scatter. Hubble's slope was about seven times today's accepted value because his distances were systematically wrong, an error no interval built from the scatter can detect.

The usual mistake is to read the interval for the mean response as the range where individual cases will fall. It is not, and the gap grows with data. Your turn: suppose the orchard had five hundred rows with the same scatter. What happens to each interval at three liters? Answer before going on.

The interval for the mean response shrinks almost to nothing, a margin under two tenths of a centimeter. The prediction interval stops shrinking at about plus or minus three and a half centimeters, roughly two residual standard deviations, because no amount of data removes one new row's own scatter.

You can now test whether a true slope is zero, build an interval for it, and tell an interval for a mean response from a prediction interval for one new case.

## Key ideas

- The standard error of the slope is the residual standard deviation divided by the square root of the sum of squared deviations of the explanatory variable.
- Inference for the slope uses a t distribution with the sample size minus two degrees of freedom, because the slope and intercept are both estimated.
- Five made-up orchard rows give a slope of two centimeters per liter, a p-value of about point zero four, and an interval of about point one six to three point eight four.
- At three liters the prediction interval for one new row, about nine point six to twenty-two point four centimeters, is far wider than the interval for the mean response, about thirteen point four to eighteen point six.
- More data shrink the interval for a mean response toward zero width, but a prediction interval never narrows below about two residual standard deviations either side.

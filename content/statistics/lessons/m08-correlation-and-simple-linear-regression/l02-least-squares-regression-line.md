# The Least-Squares Regression Line

In 1886 Francis Galton published a study of the heights of adult children and their parents, nearly a thousand children from about two hundred families. Tall parents tended to have tall children, but on average the children's distance above the population mean was only about two thirds of their parents'. Short parents had short children who were, on average, closer to the mean than their parents. Galton called this regression towards mediocrity. The word stuck, and every straight line fitted to predict one variable from another is now called a regression line. Galton, who coined the word eugenics in 1883, drew from such data conclusions about breeding people that the field has long rejected. His geometric insight survives, and this lesson shows where it comes from.

The question is which straight line to draw through a scatterplot. Any line gives a predicted value of the response for each value of the explanatory variable. The vertical gap between an observed value and its prediction is called a residual: observed minus predicted. Points above the line have positive residuals, points below have negative ones. A good line should make the residuals small, but simply adding them fails, because positive and negative residuals cancel, and a badly tilted line through the middle of the data can total zero.

The fix, published by Adrien-Marie Legendre in 1805 and by Carl Friedrich Gauss in 1809, is to square each residual before adding. Squares are never negative, so nothing cancels, and a miss of four costs sixteen times as much as a miss of one. The least-squares regression line is the one line that makes the sum of squared residuals as small as possible. Calculus gives its formula, and two facts carry the meaning. The line always passes through the point given by the two means. And its slope is the correlation multiplied by the standard deviation of the response divided by the standard deviation of the explanatory variable.

Here is a worked case with made-up data. Five used cars of one model are two, four, six, eight and ten years old, and sell for nineteen, eighteen, thirteen, twelve and eight thousand dollars. The scatterplot falls from left to right along a nearly straight path.

Step one: the means. The average age is six years, and the average price is fourteen thousand dollars.

Step two: the deviations. For age they are negative four, negative two, zero, two and four. For price they are five, four, negative one, negative two and negative six.

Step three: the slope. Multiply each car's two deviations and add, giving negative fifty-six. Divide by the sum of the squared age deviations, which is forty. The slope is negative one point four thousand dollars per year.

Step four: the intercept. Because the line passes through six years and fourteen thousand dollars, the intercept is fourteen minus negative one point four times six, which is fourteen plus eight point four, or twenty-two point four thousand dollars.

Step five: check the fit. The line predicts nineteen point six, sixteen point eight, fourteen, eleven point two and eight point four. The residuals are negative point six, one point two, negative one, point eight and negative point four. They add to zero, and their squares add to three point six. Tilt the line through the means a little either way, to a slope of negative one point five or negative one point three, and the sum of squares rises to four. No other line does better than three point six.

Step six: interpret. The slope says that among these cars, each extra year of age goes with a price about 1,400 dollars lower, on average. The intercept is the predicted price at age zero, 22,400 dollars for a brand-new car. That lies outside the ages observed, so treat it as an anchor for the line rather than a trustworthy prediction. In many problems the intercept has no sensible meaning at all.

Now Galton's discovery follows directly. Measure both variables in standard deviations from their means, and the slope becomes the correlation itself. So the line predicts that an individual one standard deviation above average on the explanatory variable will be r standard deviations above average on the response. Unless the correlation is perfect, that prediction sits closer to the mean. Regression toward the mean is a property of every imperfect straight-line relationship.

The usual mistake is to treat regression toward the mean as a force, as if tall families were shrinking toward the average. Run the regression the other way and tall children turn out, on average, to have parents less tall than themselves. Nothing pulls anyone toward the middle; extreme values partly reflect luck, and luck rarely repeats in full. The same reasoning explains why a team's best season tends to be followed by a worse one.

Your turn. In a made-up course, midterm and final exam scores have a correlation of point six. A student scores two standard deviations above the mean on the midterm. Where does the regression line predict the final score? Answer before going on.

Multiply the correlation by the student's standard score: point six times two is one point two. The line predicts a final score one point two standard deviations above the mean, still well above average but closer to the middle. The prediction says nothing about effort; it reflects only the imperfect link between the two exams.

You can now fit a least-squares line, interpret its slope and intercept in context, and explain why it predicts regression toward the mean.

## Key ideas

- A residual is an observed value minus the value the line predicts, and the least-squares line makes the sum of squared residuals as small as possible.
- The least-squares line passes through the point of the two means, and its slope is the correlation times the response's standard deviation divided by the explanatory variable's standard deviation.
- Five made-up cars give a slope of negative one point four thousand dollars per year and an intercept of twenty-two point four thousand dollars, with residuals whose squares add to three point six.
- The slope is the average change in the response per unit of the explanatory variable, while the intercept is meaningful only when zero lies near the observed values.
- Because predictions in standard units equal the correlation times the explanatory standard score, imperfect correlation produces regression toward the mean, which Galton described in 1886.

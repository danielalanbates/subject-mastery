# Checking Models and Avoiding Overfitting

In November 2008 Google launched Flu Trends, which estimated flu activity in the United States from what people typed into its search engine. Its designers had screened about fifty million search terms against several years of government flu records and kept the forty-five that tracked the records best. For a few seasons it looked impressive. Then in the winter of 2012 to 2013 it estimated more than double the share of doctor visits for flu-like illness that the Centers for Disease Control and Prevention reported. In 2014 David Lazer and colleagues, writing in Science, argued that one problem was the selection itself: with that many candidates, some terms match flu season by coincidence of the calendar, not because they measure flu. A model can fit its past beautifully and still fail on the next case. How do we check a regression before we trust it?

Start with the residuals, the observed responses minus the predicted ones. In multiple regression there are too many predictors to draw the fit itself, so plot the residuals against the predicted values. A healthy plot is a shapeless horizontal band centered on zero. A curve, like the U shape of the cricket data in module eight, means the model is missing a bend, perhaps a squared term. A fan, narrow at one end and wide at the other, means the scatter grows with the response, so standard errors and intervals are wrong. If the data were collected over time, plot residuals in time order too, since neighbors that move together break the independence condition. A normal quantile plot of the residuals checks normality, which matters most for small samples. And single points with high leverage still deserve the with-and-without refit of module eight.

The second danger lives among the predictors. Multicollinearity means that some predictors are strongly correlated with one another. Take the extreme case: a model of weight that includes height in inches and also height in centimeters. Every split of the effect between the two fits the data equally well, a large coefficient on inches with a negative one on centimeters, or the reverse, so the data cannot choose. With two predictors that are merely close, such as a home's floor area and its number of rooms, the data can choose, but barely. A few changed cases swing the coefficients, their standard errors balloon, and a predictor that matters can look useless while the model as a whole still predicts well. Software reports a variance inflation factor for each predictor. A factor of ten means that predictor's standard error is about three point two times larger, the square root of ten, than it would be with unrelated predictors.

The third danger is overfitting: a model with so many terms that it fits the noise in this sample rather than the pattern that will hold in the next one. Here is a worked case with made-up data. A market stall sells three, five, four, seven and six crates of apples in weeks one to five.

Step one: the straight line. Least squares gives an intercept of two point six crates and a slope of point eight crates per week. Its r squared is point six four.

Step two: add predictors. Add week squared, week cubed and week to the fourth power. Now there are five coefficients for five points, and a curve with five coefficients can pass through any five points exactly. Every residual is zero and r squared is one.

Step three: the next week. The line predicts about seven point four crates for week six. The perfect curve, which must swing wildly to hit every point, predicts negative twenty-two crates.

Step four: score both on data they never saw. Suppose week six brings eight crates. The line misses by about six tenths of a crate. The curve misses by thirty.

The reason is general. Adding a predictor can never lower r squared, because least squares could always set the new coefficient to zero and keep the old fit. So r squared rises with every predictor, useful or not, and the extra terms bend the fit toward this sample's accidents. That is how Flu Trends could choose forty-five terms that fit the past and still miss.

The usual mistake is to pick the model with the highest r squared on the data used to fit it. Judge models on data they have not seen. Set aside a hold-out set before fitting. Or use cross-validation, which splits the data into parts, fits on all but one part, predicts the part left out, and rotates. Prefer the simpler model unless the complex one predicts new data better. Adjusted r squared, which charges for each extra predictor, is a rougher guide.

Your turn. One analyst fits twelve houses with eleven predictors and gets r squared of exactly one. Another fits the same houses with two predictors and gets point seven. Which result tells you less, and what would settle which model is better? Answer before going on.

The perfect fit tells you less. Eleven predictors plus an intercept make twelve coefficients for twelve houses, so the model can pass through every point, whatever the predictors are; an r squared of one was almost guaranteed. To settle it, predict houses that neither model saw, by a hold-out set or cross-validation, and compare the errors. The two-predictor model will very likely win.

You can now read a residual plot for curves, fans and dependence, explain why correlated predictors make coefficients unstable, and show why a perfect fit can be a warning.

## Key ideas

- A plot of residuals against predicted values should be a shapeless band around zero; a curve signals a missing term and a fan signals spread that grows with the response.
- Strongly correlated predictors make coefficients and their standard errors unstable, and a variance inflation factor of ten multiplies a standard error by about three point two.
- Adding a predictor can never lower r squared, because least squares can always set the new coefficient to zero.
- Five made-up weeks of apple sales fitted by a five-coefficient curve give r squared of one but a prediction of negative twenty-two crates for week six, while the straight line predicts about seven and a half.
- Overfitting is detected by judging a model on data it has not seen, through a hold-out set or cross-validation.

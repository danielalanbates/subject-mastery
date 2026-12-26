# Multiple Regression and Holding Variables Fixed

Every month the United States Bureau of Labor Statistics records prices for the Consumer Price Index, and every year many of the products change. When this year's television costs more than last year's, how much of the rise is inflation and how much is a bigger, sharper screen? Since the 1990s the Bureau has handled such questions, for goods such as clothing and electronics, with hedonic models. These are regressions with one predictor for each feature, so the price of each feature can be read with the others held fixed. That phrase, held fixed, is the whole idea of multiple regression, and it is easy to misread.

Multiple regression predicts a quantitative response from two or more predictors at once. Software chooses an intercept and one coefficient per predictor by least squares, just as in module eight: it makes the sum of squared residuals as small as possible. Each coefficient estimates how much the predicted response changes when its predictor rises by one unit and every other predictor stays the same.

A predictor can also be categorical. An indicator variable, sometimes called a dummy variable, equals one when a case is in a category and zero when it is not. Its coefficient is then the predicted difference between that category and the baseline category, for cases alike on the other predictors.

Here is a worked case with made-up data. Six televisions are on sale. Three have standard panels, at forty, forty-five and fifty inches, selling for three hundred twenty, three hundred sixty and five hundred twenty dollars. Three have premium panels, at fifty-five, sixty and sixty-five inches, selling for one thousand one hundred eighty, one thousand three hundred forty and one thousand three hundred eighty dollars. The predictors are screen size in inches and an indicator that equals one for a premium panel.

Step one: the fit. Software gives this equation. Predicted price is negative five hundred dollars, plus twenty dollars for every inch of screen, plus six hundred dollars if the panel is premium.

Step two: the size coefficient. Compare two sets with the same kind of panel, one inch apart, and the predicted prices differ by twenty dollars. In this data set you can see it directly. Fit a line to the three standard sets alone, then to the three premium sets alone, and both slopes come out at exactly twenty dollars per inch.

Step three: the indicator coefficient. Compare a premium set and a standard set of the same size, and the prediction differs by six hundred dollars. Geometrically the model is two parallel lines, one for each panel type, with the same slope and six hundred dollars apart.

Step four: predictions. A fifty-inch standard set: negative five hundred plus one thousand, or five hundred dollars. A fifty-inch premium set: one thousand one hundred dollars.

Step five: what holding fixed changes. Ignore the panel and regress price on size alone, and the slope is about fifty-one dollars per inch, more than double. The reason is that in these data the big sets are all the premium ones, so the simple slope gives size the credit for the panel as well. The panel is a lurking variable for the simple regression, as in module eight, and putting it in the model separates the two.

Step six: the intercept. Negative five hundred dollars is the predicted price of a zero-inch standard television. No such set exists, and the value lies far outside the data, so it is only an anchor for the equation, not something to interpret.

A categorical predictor with more than two categories needs one indicator for each category except one. Suppose panels come in standard, premium and a third kind called mid-range. Use two indicators, one for premium and one for mid-range, and standard becomes the baseline. Each coefficient compares its category with standard, for sets of the same size.

The usual mistake is to give every category its own indicator, here one for standard and one for premium. For every set those two add to exactly one, which duplicates the intercept, so the data cannot say how to split the credit among them. Software then refuses or quietly drops one. Leave one category out on purpose, and say which it is, because every indicator coefficient is a comparison with it.

A second caution concerns cause. Holding fixed is a statistical comparison among the cases in hand, not an intervention. The twenty dollars per inch says that, among sets with the same panel, bigger ones cost more. It does not say that adding an inch to a set would raise its price by twenty dollars, and brand or picture quality, left out of the model, may lie behind part of it. In observational data, adjusting for the predictors you measured leaves the ones you did not. Randomized experiments remain what best supports a causal claim.

Your turn. Using the fitted equation, how much more does the model predict for a fifty-inch premium set than for a fifty-five-inch standard set? Answer before going on.

The premium set is predicted at one thousand one hundred dollars. The standard set is predicted at negative five hundred plus one thousand one hundred, or six hundred dollars. The premium set is predicted at five hundred dollars more: six hundred for the panel, minus one hundred for being five inches smaller.

You can now read each multiple regression coefficient as a comparison with the other predictors held fixed, build indicators for categories, and explain why a simple slope and a multiple regression slope can differ.

## Key ideas

- Each coefficient in a multiple regression estimates the change in the predicted response for a one-unit increase in its predictor with the other predictors held fixed.
- In the made-up television data, the fit is negative five hundred dollars plus twenty dollars per inch plus six hundred dollars for a premium panel.
- Ignoring the panel raises the size slope to about fifty-one dollars per inch, because the larger sets are also the premium ones.
- A categorical predictor with several categories enters as one indicator for each category except a baseline, and each indicator coefficient compares its category with that baseline.
- Holding variables fixed in observational data is a statistical comparison, not an intervention, so unmeasured lurking variables can still distort coefficients.

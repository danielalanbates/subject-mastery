# Logistic Regression for Yes-or-No Outcomes

On the evening of January 27th, 1986, engineers at Morton Thiokol, the company that built the space shuttle's solid rocket boosters, argued in a teleconference against launching Challenger the next morning. The forecast was cold, and the rubber O-rings that sealed the joints of the boosters had shown damage on several earlier flights. Their recommendation was overruled. The air temperature at launch was about thirty-six degrees Fahrenheit, fifteen degrees colder than any earlier launch, and seventy-three seconds after liftoff the shuttle broke apart. The presidential commission traced the disaster to a failed O-ring seal in the right booster. For each earlier flight the record held a yes-or-no outcome, damage or no damage, and a temperature. How should a statistician model the chance of a yes as the temperature changes?

A straight line fails at once. Code yes as one and no as zero and fit least squares, and the line will predict values above one or below zero for temperatures far enough out, which cannot be probabilities. A probability is trapped between zero and one, so we need a scale with no walls.

The first step is the odds: the probability that the event happens divided by the probability that it does not. A probability of point eight gives odds of point eight divided by point two, four to one. Odds run from zero up without limit, so one wall is gone. The second step is the natural logarithm of the odds, called the log odds or logit, a name Joseph Berkson introduced in 1944. The log odds run over all numbers, negative and positive, and a probability of one half gives log odds of zero. Logistic regression says that the log odds of a yes are a straight-line function of the predictors: an intercept plus a slope times each predictor. On the probability scale that line becomes an S-shaped curve, steepest at one half and flattening toward zero and one, never crossing either wall.

Software fits the coefficients by maximum likelihood: it picks the intercept and slopes under which the yeses and noes actually observed were most probable.

To read a slope, undo the logarithm. If the slope is b, each extra unit of the predictor adds b to the log odds, and adding to a logarithm multiplies the thing inside. So each unit multiplies the odds by e to the power b, a number called the odds ratio. A negative slope gives an odds ratio below one.

Here is a worked case with a made-up model. An online shop models whether a visitor buys anything from the number of product pages the visitor views. The fitted log odds of buying are negative two point zero eight, plus point six nine three times the number of pages.

Step one: the odds ratio. E to the power point six nine three is, to three decimal places, two. Each extra page viewed doubles the odds of buying.

Step two: a starting point. At three pages the log odds are negative two point zero eight plus three times point six nine three, which is almost exactly zero. Odds of one mean even chances, a probability of one half.

Step three: walk along the curve. At four pages the odds double to two, and a probability with odds of two to one is two thirds. At five pages the odds are four, a probability of four fifths. Going down, at two pages the odds are one half, a probability of one third, and at one page they are one quarter, a probability of one fifth.

Step four: compare the steps. From one page to two, the probability rises about thirteen points. From two to three and from three to four, about seventeen points each. From four to five, about thirteen again. The odds double at every step, but the probability moves most in the middle of the S and less near the walls.

That is the usual mistake: reading an odds ratio of two as twice as likely. At three pages the probability is one half; twice as likely would be a certainty, yet the next page only lifts it to two thirds. Doubling the odds doubles the probability only when the probability is tiny, where odds and probability nearly agree. When listeners need probabilities, compute them at particular values of the predictor.

With several predictors, each odds ratio holds the others fixed, as in multiple regression, and software gives each a standard error, a test and an interval. The previous lesson's warnings about overfitting apply, and an association in observational data still does not show cause.

Your turn. Using the same model, what is the probability of buying at six pages? Answer before going on.

Six pages is one more than five, so the odds double from four to eight. Odds of eight to one mean eight chances in nine, about point eight nine, a rise of only nine points as the curve flattens near its upper wall.

Challenger shows the method at full stakes. In 1989 Siddhartha Dalal, Edward Fowlkes and Bruce Hoadley, in the Journal of the American Statistical Association, fitted logistic regression to O-ring data from the twenty-three earlier flights whose boosters were recovered. The temperature slope was negative, so each colder degree multiplied the odds of damage. The data in hand before the launch already pointed to sharply higher risk on that January morning, far colder than any flight on record.

You can now explain why logistic regression works on the log odds, turn a fitted model into probabilities, and read slopes as odds ratios.

## Key ideas

- The odds of an event are its probability divided by the probability that it does not happen, and the log odds run over all numbers, with zero at a probability of one half.
- Logistic regression models the log odds of a yes as a straight-line function of the predictors, which becomes an S-shaped curve for the probability.
- Each one-unit increase in a predictor multiplies the odds by e to the power of its slope, the odds ratio.
- In the made-up shop model with slope point six nine three, each extra page doubles the odds, moving the probability from one half at three pages to two thirds at four and four fifths at five.
- An odds ratio of two does not mean twice as likely, because doubling the odds moves the probability less as it nears one.

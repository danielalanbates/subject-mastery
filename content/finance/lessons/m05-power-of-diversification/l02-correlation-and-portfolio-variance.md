# Correlation and Portfolio Variance

Many pension funds and savers hold a mix of stocks and high-grade bonds, often around sixty percent stocks and forty percent bonds. Part of the appeal was that, for much of the two decades before 2022, bonds tended to hold up or rise in the years when stocks fell. In 2022 that pattern broke. Large American stocks lost close to a fifth of their value, dividends included, and a broad index of high-grade American bonds lost about an eighth, as inflation and rising interest rates hit both at once. The assets were the same kinds as before. What changed was how they moved together. Why does the way two assets move together matter as much as how much each one moves?

Systematic Versus Unsystematic Risk combined independent risks by adding their variances. Most pairs of assets are not independent, and we need a measure of how far they move together. Correlation is that measure, a number from minus one to plus one, which Statistics introduces in Scatterplots and the Correlation Coefficient. At plus one, two returns always move in the same direction in proportion. At zero, knowing one tells you nothing about the other. At minus one, they always move in opposite directions in proportion. Covariance is the same idea in the units of variance: the correlation times the two standard deviations.

Now the rule. A portfolio's expected return is simply the weighted average of its assets' expected returns, whatever the correlation. Its risk is not. The variance of a two-asset portfolio has three parts. The first is the first asset's weight times its standard deviation, squared. The second is the same for the second asset. The third, the cross term, is two times those two weighted standard deviations times their correlation. The reason is plain algebra. In any year the portfolio's deviation from its average is the sum of the two assets' weighted deviations. Squaring a sum gives each square plus twice the product, as Mathematics shows in Polynomials and Their Arithmetic, and the average of that product is what the cross term measures.

Here is a worked case. The figures are illustrations, not investment advice. A portfolio holds sixty percent in a stock fund with a standard deviation of twenty percent and forty percent in a bond fund with a standard deviation of eight percent. Their correlation is zero point two.

Step one, the weighted pieces. Sixty percent of twenty is twelve. Forty percent of eight is three point two.

Step two, the squares. Twelve squared is one hundred forty-four. Three point two squared is about ten point two four.

Step three, the cross term. Two times twelve times three point two is seventy-six point eight, and times the correlation of zero point two it is about fifteen point three six.

Step four, add and take the root. The variance is about one hundred sixty-nine point six, and its square root is a standard deviation of about thirteen percent.

Step five, compare. The weighted average of the two standard deviations is twelve plus three point two, or fifteen point two. The portfolio is about two points less risky than that, and its expected return is exactly the weighted average. That gap is the reward for combining assets that do not move in lockstep.

Now replay the opening. Suppose the correlation rises to zero point six, as stocks and bonds start to fall together. The cross term becomes about forty-six, the variance about two hundred, and the standard deviation about fourteen point two percent. Neither fund became more volatile on its own, yet the mix became more than a point riskier, because the cushion came from the correlation and the correlation changed.

Now your turn. Keep the same weights and standard deviations, but suppose the correlation is minus one. What is the portfolio's standard deviation? Answer before going on.

The cross term turns negative, minus seventy-six point eight. The variance is one hundred forty-four plus ten point two four minus seventy-six point eight, which is seventy-seven point four four, exactly the square of twelve minus three point two. The standard deviation is eight point eight percent. With perfect negative correlation, the two weighted pieces simply cancel. Shift the weights until the pieces are equal, about twenty-nine percent in stocks and seventy-one in bonds, and the risk would vanish altogether. Real assets almost never come close to minus one.

The same rule extends to many assets. A portfolio of a hundred stocks has a hundred squared terms and thousands of cross terms. As holdings grow, the squared terms shrink toward nothing, and what remains is set by the average covariance between the stocks. That remainder is the systematic risk of the previous lesson, seen from another side: it is what all the assets share.

Here is the usual mistake: averaging the standard deviations to get the portfolio's risk. That shortcut is right only when the correlation is plus one. For any lower correlation, the portfolio is less risky than the average of its parts, and the shortcut overstates risk and hides the benefit of combining. The second mistake follows from the opening. Correlations are estimated from the past, and they change. They often rise in crises, so a mix built on a calm-years correlation can prove riskier than planned exactly when it matters.

You can now define correlation and covariance, compute the variance and standard deviation of a two-asset portfolio, show how a change in correlation alone changes risk, and explain why averaging standard deviations misleads.

## Key ideas

- Correlation runs from minus one to plus one and measures how closely two returns move together, and covariance is the correlation times the two standard deviations.
- A portfolio's expected return is the weighted average of its assets' expected returns, but its risk is lower than the average of their risks whenever the correlation is below plus one.
- Two-asset variance equals each weighted standard deviation squared plus twice their product times the correlation.
- Sixty percent in an asset with a standard deviation of twenty and forty percent in one with eight, correlated at zero point two, gives a standard deviation of about thirteen percent rather than fifteen point two.
- Correlations change and often rise in crises, so a mix's risk can grow even when no single holding becomes more volatile.

# The Efficient Frontier Concept

In 1952 the Journal of Finance printed a paper by Harry Markowitz called Portfolio Selection. Its central claim sounds modest. An investor should judge a security not on its own merits but by what it does to the expected return and the risk of the whole portfolio. The idea earned Markowitz a share of the 1990 Nobel memorial prize in economics. Correlation and Portfolio Variance showed that combining assets changes risk. Out of all the possible combinations, which are worth holding?

Markowitz described every portfolio by two numbers, its expected return and its standard deviation. Treat each portfolio as a point on a map, with risk measured from west to east and expected return from south to north. One portfolio dominates another when it offers at least as much expected return with no more risk, and is strictly better on one of the two. The efficient frontier is the set of portfolios that nothing dominates. For each level of risk, it holds the portfolio with the highest expected return available. Any portfolio below the frontier is inefficient, because some other mix gives more return for the same risk.

Here is a worked case. The figures are illustrations, not investment advice. An investor can split money between two invented funds. The domestic fund holds large American companies, with an expected return of eight percent and a standard deviation of sixteen. The emerging fund holds companies in emerging economies, with an expected return of eleven percent and a standard deviation of twenty-four. Their correlation is zero point two five.

Step one, everything in the domestic fund. The portfolio sits at an expected return of eight percent and a standard deviation of sixteen.

Step two, seventy-five percent domestic and twenty-five emerging. The weighted pieces are twelve and six. Their squares are one hundred forty-four and thirty-six. The cross term is two times twelve times six times zero point two five, which is thirty-six. The variance is two hundred sixteen, so the standard deviation is about fourteen point seven. The expected return is eight point seven five percent. Adding the riskier fund made the portfolio less risky and more rewarding at once.

Step three, half and half. The weighted pieces are eight and twelve. Their squares are sixty-four and one hundred forty-four, and the cross term is forty-eight. The variance is two hundred fifty-six, so the standard deviation is sixteen, exactly that of the domestic fund alone. The expected return is nine and a half percent. For the same risk, the investor earns one and a half points more.

Step four, trace the curve. Start with everything in the domestic fund and shift money into the emerging fund. Risk first falls, reaches its lowest point at the seventy-five, twenty-five mix, and then rises toward the emerging fund's twenty-four. That lowest-risk mix is called the minimum-variance portfolio. Every mix with less than a quarter in the emerging fund lies on the lower branch of the curve, and each has a twin on the upper branch with the same risk and a higher expected return. The efficient frontier is the upper branch alone, running from the minimum-variance mix to the emerging fund.

Now your turn. The investor considers ninety percent domestic and ten percent emerging. Its standard deviation works out to about fifteen point two percent and its expected return to eight point three. Is it efficient? Answer before going on.

It is not. Sixty percent domestic and forty percent emerging has the same standard deviation, about fifteen point two, and an expected return of nine point two percent. The ninety, ten mix sits on the lower branch, and an investor choosing it gives up nearly a point of expected return for nothing.

With many assets, a computer search, called mean-variance optimization, finds for each level of risk the mix of all available assets with the highest expected return. Because correlations are below one, the frontier bows outward, offering more return per unit of risk than any single asset. The frontier does not tell an investor which efficient portfolio to hold. That choice depends on how much risk the investor can bear and for how long. A cautious saver picks a point near the minimum-variance end, a bolder one a point further up. What the frontier does is rule out every portfolio below it.

The method has a practical weakness. Its inputs are estimates, and expected returns are the hardest to estimate. The search leans heavily on any asset whose expected return has been overestimated, so careless inputs can produce extreme, fragile mixes. Practitioners respond by limiting how much any one asset may receive and by tempering their estimates.

Here is the usual mistake: assuming that the least risky asset is also the least risky portfolio, so that a cautious investor should hold only the steadiest fund. The worked case shows otherwise. Everything in the domestic fund was dominated by a mix that included the riskier emerging fund, because the two funds' imperfect correlation cancels part of each one's swings. The safest position among risky assets is usually a blend.

Everything so far uses risky assets only. Adding a riskless asset, such as a government bill, changes which risky mix every investor should want, and The Capital Asset Pricing Model builds on exactly that change.

You can now define dominance and the efficient frontier, find the minimum-variance mix of two assets by testing weights, tell an efficient portfolio from an inefficient one, and explain why the frontier depends on estimates.

## Key ideas

- One portfolio dominates another when it offers at least as much expected return for no more risk, and the efficient frontier is the set of portfolios that nothing dominates.
- In the worked case, a seventy-five, twenty-five mix had less risk and more expected return than the steadier fund alone: a standard deviation of about fourteen point seven against sixteen, and eight point seven five percent against eight.
- The minimum-variance portfolio is the mix with the lowest risk, and mixes on the curve's lower branch are inefficient because a mix with the same risk and higher return exists.
- The frontier rules out inefficient portfolios but does not choose among efficient ones, which depends on the investor's tolerance for risk.
- The frontier is built from estimated inputs, and errors in expected returns can push an optimizer toward extreme mixes.

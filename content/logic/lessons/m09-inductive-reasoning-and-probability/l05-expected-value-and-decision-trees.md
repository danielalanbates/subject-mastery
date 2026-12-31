# Expected Value and Decision Trees

In 1713 the Swiss mathematician Nicolaus Bernoulli, in a letter to Pierre Rémond de Montmort, described a game that has puzzled probability theorists since. A fair coin is tossed until it first lands heads. If that happens on the first toss, you win two ducats; on the second toss, four; on the third, eight; and the prize keeps doubling. How much should you pay to play? Each possible ending adds the same amount, one ducat, to the average payout, and there are endlessly many endings, so the average is unlimited. Yet his cousin Daniel remarked that a reasonable person would gladly sell the chance to play for twenty ducats. Daniel's answer, published in 1738 by the academy at Saint Petersburg, gave the puzzle its name. What should guide a choice when its outcomes are uncertain?

This module has measured belief. A decision also needs a measure of how much each outcome matters. Expected value combines the two. The expected value of an option is the sum, over its possible outcomes, of each outcome's value times its probability. It is the average result you would get if you could repeat the choice many times. The rule of expected value says to choose the option with the highest expected value.

For a choice with stages, a decision tree keeps the bookkeeping straight. A tree has two kinds of branching point. At a choice point, you decide which branch to take. At a chance point, the world decides, and each branch carries a probability. Each end carries a value. You evaluate a tree from the ends backward: at each chance point, compute the expected value of its branches, and at each choice point, take the best branch.

Here is a made-up case, worked in steps.

Step one: the choice. The invented Riverside Summer Theater stages one outdoor gala a year. If the evening is dry, ticket revenue is fifty thousand dollars. If rain forces a cancellation, the theater keeps only ten thousand dollars of advance sales. The forecast gives rain a chance of one in five. An insurer offers a policy costing eight thousand dollars that pays thirty thousand if the gala is rained out.

Step two: draw the tree. A choice point, insure or not, leads on each branch to a chance point: dry, with probability four fifths, or rain, with probability one fifth.

Step three: value the ends. Without insurance, dry gives fifty thousand and rain gives ten thousand. With insurance, dry gives fifty thousand minus the eight thousand premium, which is forty-two thousand. Rain gives ten thousand plus thirty thousand from the policy, minus the premium, which is thirty-two thousand.

Step four: fold back the chance points. Without insurance, four fifths of fifty thousand is forty thousand, and one fifth of ten thousand is two thousand, for an expected value of forty-two thousand. With insurance, four fifths of forty-two thousand is thirty-three thousand six hundred, and one fifth of thirty-two thousand is six thousand four hundred, for an expected value of forty thousand.

Step five: check the difference. The policy pays thirty thousand with probability one fifth, an expected payout of six thousand, but it costs eight thousand. So insuring lowers the expected value by two thousand, the gap in step four.

So expected value says not to insure. Now look at the worst outcomes. Uninsured, the theater faces a one in five chance of ending with ten thousand dollars. Insured, its worst case is thirty-two thousand. Suppose the theater owes twenty-five thousand dollars in bills that must be paid this year. Then going uninsured carries a one in five chance of insolvency, and insuring carries none.

That is Daniel Bernoulli's insight. What matters is not money but utility, the value of an outcome to the person deciding, and the utility of money grows more slowly than the money itself. Bernoulli proposed that each doubling of wealth adds the same amount of utility, and on that measure the Saint Petersburg game is worth only a modest sum. Maximizing expected utility rather than expected dollars explains why buying insurance can be rational even though it loses money on average.

The usual mistake is to read expected value as what will happen. No single gala earns forty-two thousand; it earns fifty thousand or ten. Expected value is a long-run average, and for a choice made once, with ruin on one branch, the spread of outcomes matters too. The other mistake is to trust the tree more than its inputs, such as the forecast.

Your turn. A bakery can repair an old oven for one thousand dollars. There is a seven in ten chance that it lasts the season and saves three thousand dollars in lost sales, and a three in ten chance that it fails anyway and saves nothing. Or the bakery can buy a new oven for two thousand five hundred dollars that is certain to save the three thousand. Which option has the higher expected value? Answer before going on.

Repairing: seven tenths of three thousand is two thousand one hundred, minus the thousand spent, an expected gain of one thousand one hundred dollars. Buying new: three thousand saved minus two thousand five hundred spent, a certain gain of five hundred. Repair has the higher expected value, though a bakery that could not survive a failed season might still prefer the certain option.

You can now compute an expected value, build and fold back a decision tree, and explain with Bernoulli why expected utility, not expected money, guides a rational choice when ruin is possible.

## Key ideas
- The expected value of an option is the sum of each outcome's value times its probability.
- A decision tree is evaluated from the ends backward, averaging at chance points and taking the best branch at choice points.
- In the theater example, insuring has an expected value of forty thousand dollars against forty-two thousand without, yet it removes a one in five chance of insolvency.
- Utility is the value of an outcome to the person deciding, and the utility of money grows more slowly than money itself, as Daniel Bernoulli argued in 1738.
- Expected value is a long-run average, not a prediction of any single outcome.

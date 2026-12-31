# Spearman Rank Correlation

In 1904 the British psychologist Charles Spearman published a paper in the American Journal of Psychology titled "The Proof and Measurement of Association between Two Things." Among its proposals was a way to correlate two variables using only their ranks. Spearman, like Galton and Pearson, supported eugenics. The question it answers is still common. Pearson's correlation from module eight measures how closely points follow a straight line. What should we use when a relationship rises steadily but bends, or when one extreme point controls the number?

A relationship is monotonic when one variable consistently rises as the other rises, or consistently falls, though not necessarily at a steady rate. A curve that climbs steeply and then levels off is monotonic. A straight line is a special case. Spearman's rank correlation measures how monotonic a relationship is, on Pearson's scale. It is positive one for a perfectly rising order and negative one for a perfectly falling order. It is near zero when the order of one variable tells you nothing about the order of the other.

The method is simple to state. Replace each variable's values by their ranks, separately, then compute Pearson's correlation on the ranks. When there are no ties, a shortcut gives the same number. For each case, subtract one rank from the other and square the difference. Add the squares. Multiply that sum by six, and divide by the number of cases times one less than the square of that number. Subtract the result from one.

Why does that work? If the two rankings agree perfectly, every difference is zero and the correlation is one. The more the rankings disagree, the larger the squared differences, and the formula is scaled so that a completely reversed ranking gives exactly negative one.

Here is a worked case with made-up data. A reviewer tests the cameras of six phones priced at two hundred, three hundred, four hundred, six hundred, nine hundred and one thousand five hundred dollars. The camera scores, in the same order, are forty, fifty-five, fifty, seventy, seventy-two and seventy-four out of one hundred.

Step one: rank the prices. They are already in order, so their ranks are one to six.

Step two: rank the scores. Forty is lowest, rank one. Fifty is next, rank two, which belongs to the third phone. Fifty-five is rank three, belonging to the second phone. Seventy, seventy-two and seventy-four take ranks four, five and six. So in price order the score ranks are one, three, two, four, five and six.

Step three: the differences. Subtracting, phone by phone, gives zero, negative one, one, zero, zero and zero. The squares add to two.

Step four: the formula. Six times two is twelve. Six cases times one less than thirty-six is six times thirty-five, or two hundred ten. Twelve divided by two hundred ten is about point zero five seven, and one minus that is about point nine four.

Step five: compare with Pearson. On the raw prices and scores, Pearson's correlation is about point eight two. It is lower because the scores level off as prices climb, so the points bend away from any straight line, and the one-thousand-five-hundred-dollar phone sits far out on the price axis.

Step six: stretch the outlier. Make the dearest phone cost five thousand dollars instead. Pearson's correlation falls to about point five nine, because that point now has enormous leverage, as module eight warned. Spearman's stays at about point nine four, because the phone is still rank six.

How strong is the evidence? If prices and scores were unrelated, all seven hundred twenty orderings of the six score ranks would be equally likely, and only six of them agree at least as closely as the one observed. Doubling for two sides, the p-value is about point zero one seven. For larger samples software gives the p-value directly. As always, a strong correlation in observational data is not cause; here brand or sensor size could lie behind both price and score.

The usual mistake is to read a Spearman correlation near zero as no relationship at all. Spearman measures monotonic relationships only. If a response falls and then rises in a symmetric U, the rankings disagree as much on one side as they agree on the other, and the correlation is exactly zero though the relationship is strong. Describe the shape of the relationship in words before trusting any single coefficient. A second slip: when values tie, give them average ranks and compute Pearson's correlation on the ranks, because the shortcut is exact only without ties.

Your turn. Two judges rank five cakes. The first ranks them one, two, three, four, five. The second, cake by cake, ranks them two, one, three, five, four. Find Spearman's correlation. Answer before going on.

The differences are negative one, one, zero, negative one and one, and their squares add to four. Six times four is twenty-four. Five times one less than twenty-five is one hundred twenty. Twenty-four divided by one hundred twenty is point two, so the correlation is point eight. The judges largely agree, swapping only two neighboring pairs. Data that arrive as ranks, like judges' placings, suit the method naturally.

You can now compute Spearman's correlation from ranks, explain why it ignores curvature and resists outliers, and recognize the relationships it cannot see.

## Key ideas

- Spearman's rank correlation is Pearson's correlation computed on the ranks of each variable, and it measures how consistently one variable rises or falls with the other.
- Without ties, it equals one minus six times the sum of squared rank differences, divided by the number of cases times one less than that number squared.
- For six made-up phones, a curved relationship gives Spearman about point nine four but Pearson about point eight two.
- Raising the dearest phone's price to five thousand dollars cuts Pearson to about point five nine and leaves Spearman unchanged, because ranks ignore distance.
- Spearman's correlation misses relationships that are not monotonic, such as a symmetric U, which gives exactly zero.

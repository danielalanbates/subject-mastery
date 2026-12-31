# Permutation Tests by Shuffling Labels

In his 1935 book The Design of Experiments, Ronald Fisher returned to an experiment Charles Darwin had published in 1876. Darwin had grown fifteen pairs of maize plants, one cross-fertilized and one self-fertilized in each pair, and measured their heights. Fisher asked what the differences would look like if fertilization made no difference at all. Then each pair's difference would be equally likely to have come out positive or negative, and there are two to the fifteenth power, or thirty-two thousand seven hundred sixty-eight, ways to assign the signs. Count how many of those arrangements give a total at least as large as Darwin's, and you have a p-value that needs no normal curve. Fisher, whose support for eugenics module six noted, reported that the count agreed closely with Student's t test. Such full counts were far too laborious for routine use until computers made them easy. How does shuffling build a null distribution, and why can we trust it?

Start with the logic of a randomized experiment. Units are assigned to groups by chance, and the null hypothesis says the treatment has no effect on any of them. If that is true, each unit's response would have been the same whichever group it landed in. The labels are then arbitrary, and the particular split we saw is just one of all the splits the randomization could have produced, each equally likely. A permutation test computes the statistic for every possible split, or for many random ones, and asks where the observed value falls among them. That collection of values is the permutation distribution, the distribution the statistic would have if the null hypothesis were true.

Here is a worked case with made-up data. A baker randomly assigns seven batches of dough: three get a new yeast and four the standard one. After an hour the new-yeast doughs have risen thirty-eight, forty-one and forty-four millimeters, and the standard doughs thirty-two, thirty-four, thirty-five and thirty-nine.

Step one: the observed statistic. The new-yeast mean is forty-one millimeters and the standard mean is thirty-five, a difference of six.

Step two: count the possible splits. Choosing which three of the seven batches carry the new-yeast label can be done in seven choose three ways, which is thirty-five.

Step three: compute the difference for every split. Under the null hypothesis the seven rises stay fixed and only the labels move. The thirty-five differences range from about negative six point eight to about positive six point six.

Step four: find the extreme ones. Two splits beat or match the observed six. One is the split actually seen. The other gives the new-yeast label to forty-four, forty-one and thirty-nine, for a difference of about six point six. In the other direction, giving the new-yeast label to the three lowest rises produces about negative six point eight, larger in size than six.

Step five: the p-value. For a two-sided test, three of the thirty-five splits are at least as extreme as six, so the p-value is three thirty-fifths, about point zero eight six. We fail to reject the null hypothesis. A one-sided test, chosen in advance, would give two thirty-fifths, about point zero five seven.

With larger groups the splits run into millions, so the computer draws random shuffles instead. For these seven rises, a run of ten thousand random shuffles with a fixed starting seed gave eight hundred forty-six that produced a difference at least six in size, an estimate of about point zero eight five, close to the exact answer.

Nothing in this used a normal curve or a formula for a standard error. Any statistic works: a difference in medians, a ratio of spreads, a correlation. That freedom is the point. The rank tests of this module are permutation tests applied to ranks, which is why their p-values came from counting, and the shuffled sign patterns of the signed-rank test are Fisher's sign flips.

The usual mistake is to shuffle in a way the design did not allow. The shuffle must copy the randomization. Darwin's plants came in pairs, so Fisher flipped signs within pairs rather than pooling all thirty plants. Shuffling paired data as if it were two independent groups throws away the pairing, and shuffling with replacement is a different method, the subject of the next lesson. In observational data, where no one randomized, a shuffle can still test whether a variable is associated with group membership, but a small p-value then shows association, not cause.

Your turn. A computer runs ten thousand random shuffles for another experiment, and two hundred thirty of them give a statistic at least as extreme as the observed one. Estimate the p-value, and say roughly how precise the estimate is. Answer before going on.

The estimate is two hundred thirty divided by ten thousand, about point zero two three. It is a sample proportion, so its standard error is the square root of point zero two three times point nine seven seven, divided by ten thousand, about point zero zero one five. The true permutation p-value is very likely within about point zero zero three of the estimate, comfortably below point zero five. More shuffles shrink that uncertainty as far as you like.

You can now build a permutation distribution by reshuffling labels, read a p-value from it, and match the shuffle to the design.

## Key ideas

- If the null hypothesis of no treatment effect is true, the group labels in a randomized experiment are arbitrary, so every possible relabeling of the observed responses is equally likely.
- A permutation test computes the statistic for every relabeling, or for many random ones, and the p-value is the share at least as extreme as the observed value.
- In the made-up yeast data, three of the thirty-five possible splits give a difference at least as large in size as six millimeters, a two-sided p-value of about point zero eight six.
- The shuffle must copy the design: flip signs within pairs for paired data, and shuffle labels across all units for independent groups.
- A p-value from random shuffles is a sample proportion, so its precision improves as the number of shuffles grows.

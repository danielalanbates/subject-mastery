# Multiple Comparisons and Two-Way Designs

In 2009 the researcher Craig Bennett and colleagues presented a brain scan of an Atlantic salmon at a neuroscience conference. The salmon was dead. While it was shown photographs of people, the usual analysis, with no correction for the number of tests, flagged a small cluster in its brain as active. A brain scan runs a separate test for each of tens of thousands of tiny volumes, so some will cross any fixed threshold by chance alone. With a correction for that, the salmon showed nothing. The poster later won an Ig Nobel Prize. The same trap waits after an analysis of variance. Once F says the group means are not all equal, how do we find which ones differ without manufacturing false alarms?

Each test at the point zero five level has a five percent chance of a type one error, a false alarm, when its null hypothesis is true. The familywise error rate is the chance of at least one false alarm across a whole family of tests. If the tests were independent, the chance that all of them stay quiet would be point nine five multiplied by itself once per test, and the familywise rate is one minus that.

Here is a worked case. In a made-up study of reading speed with four typefaces, the analysis of variance is significant.

Step one: count the pairs. Four groups can be paired in four times three, divided by two, which is six ways.

Step two: the risk. Point nine five to the sixth power is about point seven three five, so with all typefaces equal, the chance of at least one false alarm among six uncorrected tests is about twenty-six percent, not five. Pairwise tests share groups, so this is approximate.

Step three: the Bonferroni correction. Run each test at the target level divided by the number of tests: point zero five divided by six, about point zero zero eight three. It rests on an inequality from the Italian mathematician Carlo Bonferroni in the 1930s: the chance that at least one of several events happens is never more than the sum of their separate chances. Six chances of point zero zero eight three add up to point zero five. Olive Jean Dunn turned this into a procedure for comparing means in 1961.

Step four: apply it. Suppose the six made-up p-values are point zero zero three, point zero two, point zero four, point one one, point three eight and point seven one. Uncorrected, three pairs pass. Corrected, only the first does.

Bonferroni works for any family of tests but is cautious, and with many comparisons it misses real differences. For the specific family of all pairs of means, John Tukey at Princeton developed a sharper tool in the early 1950s, the honestly significant difference. The pair that looks most different is always the largest group mean against the smallest, chosen after seeing the data. Tukey asked how far apart the largest and smallest of several sample means typically land when all the population means are equal, a distribution called the studentized range. A gap between any two means larger than its upper tail is significant. Built for exactly the all-pairs family, Tukey intervals come out somewhat narrower than Bonferroni's while holding the familywise rate at five percent.

The usual mistake is to look at the group means, notice the biggest gap, and test that single pair with an ordinary t test as if it had been the only plan. That pair was picked for being extreme, so its ordinary p-value is far too small. Tukey's method charges for the picking.

Your turn. A study compares five groups. How many pairs are there, what level would Bonferroni use for each, and roughly how likely is at least one false alarm without correction? Answer before going on.

Five times four, divided by two, gives ten pairs. Bonferroni uses point zero zero five for each. Point nine five to the tenth power is about point six, so the uncorrected chance of at least one false alarm is about forty percent.

Now add a second factor. A two-way design measures a response under every combination of two factors. In a made-up braking test, cars on summer tires and on winter tires stop on dry and icy roads. On dry roads summer tires stop in forty meters and winter tires in forty-two. On ice summer tires need one hundred twenty meters and winter tires eighty.

Each factor has a main effect, its average effect over the levels of the other factor. Averaged over both roads, winter tires stop in sixty-one meters and summer tires in eighty, nineteen meters shorter. But that average describes neither road. Winter tires cost two meters on dry pavement and save forty on ice. When the effect of one factor depends on the level of the other, the factors have an interaction. Its size here is the difference between the two differences, forty-two meters.

Put road on the horizontal axis and draw one line per tire type through its two cell means. With no interaction the lines run parallel, because each tire's advantage is the same on both roads. Here the lines nearly touch on dry pavement and spread far apart on ice. When an interaction is large, report the effect of one factor separately at each level of the other, because the main effect alone can mislead. Module twelve returns to designing such factorial experiments.

You can now explain why many pairwise tests inflate false alarms, apply Bonferroni and Tukey, and recognize an interaction.

## Key ideas

- The familywise error rate, the chance of at least one false alarm, grows with the number of tests: six uncorrected tests at point zero five give about twenty-six percent if the tests were independent.
- The Bonferroni correction tests each of several comparisons at the target level divided by their number, because the chance of at least one event is at most the sum of their chances.
- Tukey's honestly significant difference uses the distribution of the gap between the largest and smallest of several means, so it accounts for picking the most extreme pair after seeing the data.
- An interaction means the effect of one factor depends on the level of another, as when made-up winter tires cost two meters on dry roads but save forty on ice.
- With a large interaction, main effects averaged over the other factor can mislead, so effects are reported separately at each level.

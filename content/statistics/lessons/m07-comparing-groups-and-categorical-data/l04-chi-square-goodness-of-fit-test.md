# The Chi-Square Goodness-of-Fit Test

In 1936 Ronald Fisher published a paper in the journal Annals of Science about Gregor Mendel's famous pea experiments. Mendel's counts, Fisher argued, agreed with Mendel's theory more closely than chance usually allows. A test built to catch data that fit a model badly had been turned to catch data that fit too well. The test was Karl Pearson's chi-square statistic, published in 1900, and it measures in one number how far a set of observed counts falls from the counts a model predicts. Pearson, like Galton and Fisher, also promoted eugenics, as module six noted.

Start with one of Mendel's crosses, reported in his paper of 1866. He bred pea plants whose parents differed in two traits, seed shape and seed color, and counted five hundred fifty-six seeds in the next generation. Three hundred fifteen were round and yellow. One hundred eight were round and green. One hundred one were wrinkled and yellow. Thirty-two were wrinkled and green. His theory said each trait splits three to one, independently of the other. By the multiplication rule, round and yellow should then make up three quarters of three quarters, nine sixteenths of the seeds. Each mixed type should make up three sixteenths, and wrinkled green one sixteenth.

Step one: the hypotheses. The null hypothesis says the four seed types occur in the ratio nine to three to three to one. The alternative says they do not.

Step two: the expected counts. Five hundred fifty-six times nine sixteenths is three hundred twelve point seven five. Each mixed type expects one hundred four point two five, and wrinkled green thirty-four point seven five.

Step three: one contribution per category. Take the observed count minus the expected count, square the gap, and divide by the expected count. Round yellow is off by two and a quarter, contributing about point zero one six. Round green is off by three and three quarters, contributing about point one three five. Wrinkled yellow is off by three and a quarter, contributing about point one zero one. Wrinkled green is off by two and three quarters, contributing about point two one eight.

Step four: add them. The chi-square statistic is about point four seven.

Why divide by the expected count? Because a gap of three seeds means little when three hundred are expected and a good deal when thirty-five are. Recall from the Poisson lesson that a count's variance roughly equals its mean, so its typical chance variation is the square root of its expected value. Each gap divided by that square root is like a z-score, and each contribution is that z-score squared. The chi-square statistic is a sum of squared z-scores.

A sum of squared standard normal values follows a chi-square distribution, which starts at zero, is skewed to the right, and has a mean equal to its degrees of freedom. For a goodness-of-fit test, the degrees of freedom are the number of categories minus one. The four counts must add to five hundred fifty-six, so once three are known the fourth is fixed, leaving three free to vary.

Step five: the p-value. A chi-square distribution with three degrees of freedom averages three, and Mendel's statistic is far below that. Software gives the area to the right of point four seven as about point nine three. We fail to reject the null hypothesis: the counts are entirely consistent with nine to three to three to one. Only large statistics count against a model, so the p-value is always a right-tail area.

The conditions are independent individuals and expected counts large enough for the approximation. This course asks that every expected count be at least five; some textbooks allow a few smaller ones. Mendel's are all well above five.

The usual mistake is to run the calculation on percentages or proportions instead of counts. The statistic depends on sample size. Had Mendel counted twice as many seeds in the same proportions, every squared gap would quadruple while every expected count only doubled, so the statistic would double to about point nine four. Percentages hide how much data stand behind them, so the formula needs the raw counts.

Now Fisher's argument. One p-value of point nine three is nothing unusual. But across Mendel's experiments, Fisher found, the counts landed close to expectation again and again. Combining the chi-square statistics, he judged that agreement so consistently close would occur by chance well under one time in a thousand. Historians and geneticists still debate why. Suggestions include unconscious bias in sorting borderline seeds, selective reporting of the cleanest runs, and flaws in Fisher's own assumptions. No consensus finds deliberate fraud.

Your turn. A made-up town records thirty bicycle thefts on weekdays: nine on Monday, four on Tuesday, five on Wednesday, four on Thursday and eight on Friday. Test whether thefts are spread evenly. Find the chi-square statistic and its degrees of freedom. Answer before going on.

Even spread predicts six thefts each day. The gaps are three, negative two, negative one, negative two and two. Their squares are nine, four, one, four and four, which add to twenty-two. Dividing each by six and adding gives twenty-two sixths, about three point six seven, with four degrees of freedom, close to that distribution's mean of four. Software gives a p-value of about point four five, and we fail to reject the null hypothesis of an even spread.

You can now test whether one categorical variable's counts fit a hypothesized distribution, and say why the method works.

## Key ideas

- The chi-square statistic adds, over all categories, the squared gap between observed and expected count divided by the expected count.
- Each term behaves like a squared z-score, so the statistic follows a chi-square distribution whose mean equals its degrees of freedom.
- A goodness-of-fit test has degrees of freedom equal to the number of categories minus one, and its p-value is the area to the right of the statistic.
- Mendel's five hundred fifty-six seeds gave a chi-square statistic of about point four seven on three degrees of freedom against the nine to three to three to one ratio, a p-value of about point nine three.
- The statistic must be computed from counts, not percentages, because doubling the counts in the same proportions doubles it.

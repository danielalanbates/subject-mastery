# Polls, Sampling Frames, and Weighting

On election night in November 1948, the Chicago Daily Tribune printed the headline "Dewey Defeats Truman." The major polls had all pointed that way, and Gallup's final survey put Thomas Dewey about five points ahead. Harry Truman won the popular vote by about four and a half points. A review by the Social Science Research Council blamed several things, among them polls that stopped interviewing weeks before the vote, and quota sampling. In a quota sample, interviewers had to fill set numbers of men and women, of age groups and of income levels, but chose for themselves whom to interview, and their choices tilted toward people who were easier to reach. Pollsters moved toward random sampling afterward, yet polls still miss. Where, between a random draw and a published number, can a poll go wrong, and what does the repair cost?

The first place is the sampling frame, the actual list or method from which the sample is drawn. The target population might be everyone who will vote; the frame might be a list of telephone numbers, of postal addresses, or of people who signed up for an online panel. Anyone the frame leaves out cannot be sampled, which is the undercoverage of module one. A perfectly random draw from a flawed frame is a random sample of the wrong population.

The second place is nonresponse. Pew Research Center reported that its telephone surveys reached a response rate of only about six percent in 2018, down from about thirty-six percent in 1997. A modern poll is therefore a sample of the willing, and the willing differ from everyone else in age, education and interest in politics.

The standard repair is weighting: give each respondent a number, the weight, so that the weighted sample matches known population totals, usually from a census, on chosen variables. A respondent from a group the poll caught too few of counts for more than one person; one from an overcaught group counts for less. Here is a worked case with made-up numbers.

Step one: the raw result. A poll of one hundred adults asks about a ballot measure. Sixty respondents have a college degree, and thirty of them support it. Forty do not, and twelve of them support it. In total forty-two of one hundred support it, forty-two percent.

Step two: the target. Census figures say that in this population exactly half of adults have a degree.

Step three: the weights. Graduates should make up fifty of every hundred, but there are sixty, so each graduate gets a weight of fifty divided by sixty, five sixths. Non-graduates should be fifty but number forty, so each gets fifty divided by forty, five quarters.

Step four: the weighted estimate. The graduates now stand for fifty people, half of whom support the measure, which is twenty-five supporters. The non-graduates stand for fifty people, three in ten of whom support it, which is fifteen. The weighted estimate is forty in a hundred, forty percent.

Step five: the cost. Unequal weights make the sample behave like a smaller one, because a few respondents carry extra influence. Software reports an effective sample size, here about ninety-six. The more the weights vary, the more precision weighting costs.

In 2016 many state polls in the United States did not weight by education, though graduates were more likely to answer and voted differently from non-graduates that year. The American Association for Public Opinion Research named that as one cause of the errors in several key states. In 2020 most polls did weight by education, yet they overstated Joe Biden's national lead by several points. The association's task force called it the largest error in national polls in about forty years and could not pin down a single cause.

That points to the usual mistake: believing that weighting cures nonresponse. Weighting fixes the balance only on the variables used. If, within the same age, education and region, the people who answer polls hold different views from those who do not, weighting simply multiplies the wrong people.

And the margin of error? As module five showed, it covers only sampling variability. For a weighted poll it should be computed from the effective sample size, which makes it a little wider. It still says nothing about the frame, nonresponse or question wording. A 2018 study of thousands of state election polls by Houshmand Shirani-Mehr, David Rothschild, Sharad Goel and Andrew Gelman found their actual errors were roughly twice as large as the reported margins implied.

Your turn. A poll of two hundred adults has fifty people under forty-five, of whom thirty support a proposal, and one hundred fifty older people, of whom sixty support it. In the population, the two age groups are equal in size. What weight does each group get, and what is the weighted estimate? Answer before going on.

Each group should stand for one hundred people. The fifty younger respondents each get a weight of one hundred divided by fifty, two. The one hundred fifty older respondents each get one hundred divided by one hundred fifty, two thirds. The younger group then represents one hundred people with sixty percent support, sixty supporters, and the older group one hundred with forty percent, forty supporters. The weighted estimate is one hundred of two hundred, fifty percent, against a raw forty-five percent. Such uneven weights cut the effective sample size to one hundred fifty.

You can now trace a poll from its frame through nonresponse and weighting, compute weights and a weighted estimate, and say what the margin of error leaves out.

## Key ideas

- A sampling frame is the list or method actually used to draw a sample, and anyone it misses cannot be sampled however random the draw.
- Telephone response rates have fallen to a few percent, so modern polls rely on weighting to correct who answers.
- Weighting gives each respondent a weight equal to the group's population share divided by its sample share, so the weighted sample matches known totals.
- In the made-up poll, weights of five sixths for graduates and five quarters for non-graduates turn a raw forty-two percent into a weighted forty percent.
- Weighting cannot fix differences between respondents and nonrespondents within the weighting groups, and the margin of error covers only sampling variability.

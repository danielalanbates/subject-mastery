# Standard Normal Probabilities and Percentiles

Two modules ago, the lesson on box plots made a claim and asked you to take it on trust. For data shaped like a bell curve, it said, the one and a half interquartile range rule flags only about seven values in a thousand as possible outliers. With one more tool, that claim can be checked. The tool turns every question about any normal distribution into a question about a single curve.

The tool is the z-score from that same lesson, the value minus the mean, divided by the standard deviation. If a variable follows a normal distribution, its z-scores follow the standard normal distribution, the normal curve with mean zero and standard deviation one. Subtracting the mean slides the whole curve so that it is centered at zero. Dividing by the standard deviation rescales the axis so that one unit is one standard deviation. Neither step changes the bell's shape, so every normal curve becomes the same curve. An area under the original curve equals the area under the standard normal between the matching z-scores.

Software and statistical calculators find areas under that one curve with a function usually called the normal cumulative distribution. Give it a z-score and it returns the area to the left, the probability of a value below it. Run backward, the inverse function takes an area to the left and returns the z-score that cuts it off, which is how percentiles are found.

A worked case with made-up figures. Apples from an orchard have weights that follow a normal curve with a mean of one hundred eighty grams and a standard deviation of twenty grams.

Step one: what share of apples weigh less than one hundred fifty grams? The z-score is one hundred fifty minus one hundred eighty, which is negative thirty, divided by twenty, which gives negative one point five. Software gives the area to the left of negative one point five as about point zero six seven. So about six point seven percent of apples are that light.

Step two: what share weigh more than two hundred ten grams? The z-score is positive one point five. Software gives the area to the left as about point nine three three, so the area to the right is one minus that, about point zero six seven. By symmetry, it matches step one.

Step three: what share weigh between one hundred seventy and two hundred ten grams? The z-scores are negative point five and positive one point five. The area to the left of one point five is about point nine three three, and the area to the left of negative point five is about point three zero nine. The difference is about point six two, roughly sixty-two percent.

Step four: work backward. Above what weight are the heaviest ten percent of apples? That cutoff is the ninetieth percentile, with ninety percent of the area to its left. The inverse function gives a z-score of about one point two eight. Turn it back into grams: the mean plus one point two eight standard deviations is one hundred eighty plus about twenty-five point six, roughly two hundred five point six grams.

Step five: the claim from the box-plot lesson. The quartiles of the standard normal sit at about negative and positive point six seven four, cutting off a quarter of the area on each side. The interquartile range is about one point three four nine, and one and a half times that is about two point zero two. So the upper fence is at about two point seven, and the lower fence at about negative two point seven. The area beyond each fence is about point zero zero three five, and both tails together hold about point zero zero seven, seven values in a thousand. The claim holds.

All of this assumes the data are roughly normal, so check first. A histogram should look single-peaked and roughly symmetric. The sharper tool is the normal quantile plot. Software sorts the data and pairs each value with the z-score where it would be expected to fall if the data were normal, then plots the values against those z-scores. For roughly normal data the points lie close to a straight line. For right-skewed data the points bend upward at the high end, because the largest values lie farther out than a normal curve predicts. A lone point far from the line at either end is an outlier.

The usual mistake is to forget that software gives the area to the left. The area to the left of one point five is about point nine three three, but that is the share of apples lighter than two hundred ten grams, not heavier. For a share above a value, subtract the software's answer from one.

Your turn. In the box-plot lesson, a trout fifty centimeters long had a z-score of two. If trout lengths in that lake follow a normal curve, at what percentile does that trout stand? Answer before going on.

Software gives the area to the left of a z-score of two as about point nine seven seven. The trout is longer than about ninety-seven point seven percent of the lake's trout, so it stands near the ninety-eighth percentile. The bass with a z-score of one would stand near the eighty-fourth.

You can now standardize any normal question, use software for areas and percentiles in both directions, and judge from a histogram and a normal quantile plot whether the normal model is reasonable.

## Key ideas

- Standardizing a normally distributed value as its z-score turns any normal distribution into the standard normal, with mean zero and standard deviation one.
- Software's normal cumulative function gives the area to the left of a z-score, and its inverse gives the z-score for a chosen percentile.
- For apples averaging one hundred eighty grams with a standard deviation of twenty, about six point seven percent weigh under one hundred fifty grams.
- For normal data, the one and a half interquartile range fences sit about two point seven standard deviations from the mean and flag about seven values in a thousand.
- A normal quantile plot shows roughly normal data as points near a straight line, and skew as a bend.

# Measuring Fairness and Bias

Psychologists have long measured hidden associations with the Implicit Association Test, which times how quickly people pair words such as flower or insect with pleasant or unpleasant ones. In April 2017 Aylin Caliskan, Joanna Bryson and Arvind Narayanan reported in the journal Science that word vectors trained on a huge crawl of web text reproduced every classic result of that test they tried. Flowers sat closer to pleasant words than insects did. Male first names sat closer to career words, and female names to family words. Names more common among European Americans sat closer to pleasant words than names more common among African Americans. And how strongly a job title leaned toward female words tracked the share of women who actually held that job. No one had programmed these associations. They came from the text. How do you turn a suspicion of bias into a number, and what can a number tell you about fixing it?

Start with the measurement, because it is the part that can be done exactly. Recall from the lesson on word embeddings that the similarity of two word vectors is measured by the cosine: the dot product divided by both lengths, near one for words used alike and near zero for unrelated words. To measure a slant, choose two sets of attribute words that define the slant, here he and man on one side, she and woman on the other. Then measure how much closer a target word sits to one set than to the other. Here is a worked case with made-up similarities.

Step one: measure. Suppose the target word engineer has a cosine of five tenths with he, four tenths with man, two tenths with she and one tenth with woman.

Step two: average each side. The male side averages forty-five hundredths. The female side averages fifteen hundredths.

Step three: subtract. The difference, thirty hundredths, is engineer's association score. Positive means it leans toward the male words.

Step four: compare targets. Suppose nurse has the mirror image: one tenth with he, two tenths with man, five tenths with she, four tenths with woman. Its score is minus thirty hundredths. The gap between the two occupations is sixty hundredths. The published test compares whole sets of target words this way, then checks whether a gap that large could arise by chance by reshuffling the target words between the sets many times and seeing how often the shuffled gap is as big.

Now a check. Suppose librarian has cosines of two tenths with he, two tenths with man, thirty-five hundredths with she and twenty-five hundredths with woman. What is its score, and which way does it lean? Answer before going on.

Minus one tenth. The male side averages two tenths and the female side three tenths, so librarian leans toward the female words, but only a third as strongly as nurse does.

The same logic, choosing a comparison and computing it for each group, carries over from representations to decisions. For a model that approves loans or flags cases, you pick a rate and compare it across groups. The rate might be the share of each group approved. It might be an error rate, such as the share of qualified people wrongly rejected, which is one minus the recall of the earlier lesson, computed separately for each group. Or it might be calibration: among everyone given a score of seventy percent, do about seventy in a hundred turn out positive, in every group? Here the arithmetic stops being neutral. When groups differ in how often the outcome really occurs, a score that is calibrated for every group generally cannot also give every group equal error rates, as researchers proved independently in 2016 and 2017. Measuring fairness therefore begins with a choice about which comparison matters most, and that choice is a judgment about values, not a calculation.

Once a gap is measured, it can be attacked at three stages. Before training, the data can be rebalanced, for instance by reweighting under-represented cases or by adding copies of sentences with he and she swapped. During training, a penalty for the chosen gap can be added to the loss, so the optimizer trades a little accuracy for a smaller gap. After training, the decision threshold can be set separately for each group, a method that is simple but legally restricted in some settings.

The usual mistake is to believe that driving a bias measure to zero removes the bias. The 2016 study met in the lesson on word embeddings found a direction separating male from female words and proposed removing it from words such as occupations, which made their scores along that direction zero. In 2019 Hila Gonen and Yoav Goldberg showed that the bias was still there. Occupation words that had leaned male still clustered together, apart from those that had leaned female, and a simple classifier could still sort them by their old lean with high accuracy. The measure had looked along one direction, and the slant lived in many. This is Goodhart's principle again: a measure that becomes the target of a fix stops reporting what it was built to report. A sound evaluation therefore checks several measures, including ones the fix did not aim at.

You can now compute an association score from similarities, name the main rates used to compare a model's decisions across groups, explain why those rates can conflict, and say why zeroing one measure does not prove a model fair.

## Key ideas

- In 2017, word vectors trained on web text reproduced the classic results of the Implicit Association Test, including links between male names and career words and between female names and family words.
- An association score is a target word's average cosine with one set of attribute words minus its average cosine with the other set.
- With cosines of five and four tenths to he and man and two and one tenths to she and woman, engineer scores thirty hundredths toward the male words.
- Fairness in decisions is measured by comparing a chosen rate across groups, such as approval rate, error rate or calibration, and when base rates differ these cannot all be equalized at once.
- Bias can be reduced by rebalancing data, penalizing gaps during training, or adjusting thresholds afterwards.
- Zeroing one bias measure does not remove the bias, as the 2019 finding that debiased word vectors still clustered by their old gender lean showed.

# Algorithmic Bias and Fairness

In October 2018 the news agency Reuters reported that Amazon had abandoned an experimental computer program for rating job applicants. The program had learned from ten years of résumés sent to the company, most of them from men. It taught itself to mark down résumés that contained the word "women's," as in "women's chess club captain," and it downgraded graduates of two women's colleges. No one had told it to prefer men. It found the pattern in the past and repeated it. How can software that no one designed to discriminate end up discriminating, and what would it mean for it to be fair?

An algorithm, in this sense, is a set of rules a computer follows to turn data into a decision, such as a score or a ranking. Many are now built by machine learning: the program finds patterns in past examples and uses them to predict new cases. Values enter at every stage. Designers choose what to predict, and the choice can mislead. A widely used American health program studied in 2019 predicted patients' future medical costs as a stand-in for their medical need. Because less had historically been spent on Black patients with the same illnesses, the program judged them healthier than they were. Designers also choose which data to learn from, and past data carry past injustice, the kind of harm the lesson Structural Injustice and Responsibility described. And they choose a threshold, the score at which a person is flagged.

The hardest problem appears when we try to define fairness itself. In May 2016 the news organization ProPublica analyzed a tool called COMPAS, used in Broward County, Florida, to predict whether defendants would commit another crime. It found that Black defendants who did not reoffend were almost twice as likely as white defendants who did not reoffend to have been labeled higher risk. The company that made the tool replied that its scores meant the same thing for both groups: a given score predicted reoffending at about the same rate whatever the defendant's race. Both claims could be true at once. Here is why, with invented round numbers.

Step one, the groups. Two groups each have one hundred people. In the first, fifty will reoffend. In the second, twenty will.

Step two, the labels. The tool labels fifty people in the first group high risk, and thirty of them reoffend. It labels twenty people in the second group high risk, and twelve of them reoffend. In both groups, sixty percent of those labeled high risk reoffend. The label means the same thing in each group, a property called predictive parity.

Step three, the people wrongly flagged. In the first group, fifty people will not reoffend, and twenty of them were labeled high risk. That is a false positive rate of forty percent. In the second group, eighty will not reoffend, and only eight were labeled high risk, a false positive rate of ten percent.

Step four, compare. Innocent members of the first group are four times as likely to be wrongly flagged, even though the label is equally accurate in both groups. Meanwhile, of the actual reoffenders, the tool misses twenty of fifty in the first group and eight of twenty in the second, forty percent each time.

Step five, the general result. In 2016 and 2017, Jon Kleinberg and colleagues, and separately Alexandra Chouldechova, proved that when two groups reoffend at different rates, no imperfect tool can have predictive parity and equal error rates for both groups at once. The numbers forced the trade-off. Choosing between the kinds of fairness is a moral decision, not a technical one.

The positions follow from the values each kind of fairness protects. Predictive parity protects the meaning of the label: a judge reading "high risk" can trust it equally for everyone. Equal false positive rates protect people who would not reoffend from bearing unequal burdens of suspicion and detention. Some critics argue that such tools should not be used for liberty at all. Defenders reply that human judges are also biased, and less consistent, and that a tool's errors can at least be measured and corrected.

Here is the usual mistake: believing that an algorithm is fair if it never sees race or sex. The Amazon program was never told an applicant's sex. It inferred it from words and colleges. Other features, such as postal code, can stand in for race, because where people live reflects history. Leaving out a protected trait does not remove its influence, and it can make bias harder to detect.

Now a check. Suppose the designers want innocent members of the second group to be flagged as often as those of the first, so they label thirty-two of its eighty non-reoffenders high risk, along with the same twelve reoffenders. What share of the second group's high-risk labels are now correct? Answer before going on. Thirty-two plus twelve is forty-four people labeled high risk, of whom twelve reoffend. Twelve divided by forty-four is about twenty-seven percent. The false positive rates now match at forty percent, but a high-risk label means sixty percent in one group and about twenty-seven in the other. Fixing one kind of fairness broke the other.

The lesson Descriptive Versus Normative Inquiry showed that data cannot by themselves say what we ought to do. You can now explain how bias enters software through targets, data and thresholds, compute predictive parity and false positive rates, and state why both cannot always be equal.

## Key ideas

- Algorithms trained on past data can reproduce past discrimination without anyone intending it, as Amazon's abandoned hiring program did.
- Designers embed values when they choose what to predict, which data to learn from and where to set thresholds.
- Predictive parity means a label predicts the outcome equally well in every group, while equal false positive rates mean innocent people in every group are wrongly flagged equally often.
- When groups have different base rates, no imperfect tool can achieve predictive parity and equal error rates at once, so choosing a kind of fairness is a moral decision.
- Removing race or sex from the inputs does not make a program fair, because other features can stand in for them.

# Accuracy Precision and Recall

Over two days in September 2013, European cardholders made two hundred eighty-four thousand, eight hundred seven card payments, and four hundred ninety-two of them were fraud. Researchers at the Free University of Brussels, working with a payment company, released those records, and they became a standard practice set for fraud detection. Fraud is less than two tenths of one percent of the set. So a program that calls every payment honest, and catches no fraud at all, is right about ninety-nine point eight percent of the time. If being right that often can mean being useless, what should a score measure?

The share of all cases a system gets right is called accuracy. It fails here because it counts every case alike, and almost every case is easy. To see what a detector actually does, sort its answers into four counts. Call fraud the positive class, the thing being searched for. A true positive is a fraud the system flagged. A false positive is an honest payment it flagged by mistake. A false negative is a fraud it let through. A true negative is an honest payment it let through. Together the four counts are called a confusion matrix, and every measure in this lesson is built from them.

Two measures matter most. Precision asks: of the payments the system flagged, what fraction were fraud? It is the true positives divided by everything flagged. Recall asks: of the frauds that really happened, what fraction did the system flag? It is the true positives divided by all actual frauds. Each answers to a different cost. Low precision wastes the time of the analysts who check every flag and annoys customers whose cards are frozen. Low recall lets money walk out the door.

Here is a worked case, made up for clarity. A bank's detector scores ten thousand payments, of which fifty are fraud. It flags every payment whose score passes a cut-off, called the threshold.

Step one: count. The detector flags eighty payments, and forty of them are fraud. So there are forty true positives, forty false positives, ten false negatives, and nine thousand nine hundred ten true negatives.

Step two: accuracy. The detector is right on nine thousand nine hundred fifty payments, which is ninety-nine and a half percent. But a program that flags nothing is also right on nine thousand nine hundred fifty, the honest ones. Accuracy cannot tell a working detector from no detector.

Step three: precision and recall. Precision is forty out of eighty, one half. Recall is forty out of fifty, four fifths. The detector catches most fraud, and half its alarms are false.

Step four: lower the threshold. Now it flags two hundred payments and catches forty-eight frauds. Recall rises to ninety-six percent, but precision falls to forty-eight out of two hundred, twenty-four percent. Catching more fraud meant raising more false alarms.

That trade is built in. The model behind the detector, trained on log loss in the way the module on linear models described, outputs a score for each payment. Training makes the scores good overall; it does not decide where the threshold goes. That choice comes afterwards, on held-out data, and it should follow the measure people actually judge the system by, such as the cost of a missed fraud against the cost of a frozen card. This is the gap between the trained loss and the judged measure. Counts of flags cannot be trained on directly, because a tiny change to the weights almost never changes a count, but they are what the bank lives with.

When one number is wanted, a common choice is the F one score, the harmonic mean of precision and recall: twice their product divided by their sum. For one half and four fifths, it is about sixty-two hundredths. The harmonic mean punishes lopsided pairs. A detector that flags every payment has perfect recall but precision of one in two hundred, and its F one score is about one hundredth. It still weighs both errors equally, which a bank may not.

Now a check. Go back to the original detector and raise the threshold, so that it flags only twenty-five payments, twenty-two of them fraud. What are its precision and recall, and what happens to its accuracy? Answer before going on.

Precision is twenty-two out of twenty-five, eighty-eight percent. Recall is twenty-two out of fifty, forty-four percent. Accuracy rises to about ninety-nine point seven percent, the best of the three settings, even though this setting catches the fewest frauds. When positives are rare, accuracy rewards timidity.

The usual mistake is to treat precision as a fixed property of a detector, carried from one setting to another. Recall is fixed by how the detector treats frauds, and its rate of false alarms is fixed by how it treats honest payments. Precision depends on both, and on how common fraud is. Run the same detector, with the same recall and the same false alarm rate, at a bank where fraud is ten times as common, and its precision rises from one half to about nine tenths. A screening test can look poor in the general population and excellent in a clinic full of patients, with nothing about the test changed.

You can now build a confusion matrix, compute accuracy, precision, recall and the F one score from it, explain why the threshold trades one error for the other, and say why precision moves with the rate of positives.

## Key ideas

- Accuracy counts all correct answers alike, so when positives are rare a system that never flags anything can score as high as a useful detector.
- Precision is true positives divided by all flagged cases, and recall is true positives divided by all actual positives.
- With fifty frauds in ten thousand payments, flagging eighty with forty correct gives precision one half and recall four fifths; flagging two hundred with forty-eight correct gives twenty-four and ninety-six percent.
- Training a model on a smooth loss does not set the threshold; the threshold is chosen afterwards to match the costs of each kind of error.
- The F one score, the harmonic mean of precision and recall, punishes lopsided pairs but weighs both errors equally.
- Precision depends on how common positives are, so the same detector shows higher precision where positives are more frequent.

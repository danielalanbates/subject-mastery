# Training and Testing Data Splits

In June 2015 the organizers of the ImageNet Large Scale Visual Recognition Challenge, a contest in recognizing objects in photographs, barred a team from the search company Baidu for a year. The correct labels for the contest's test images were secret. Teams could submit predictions to a server and get back a score, but only a limited number of times a week, and the team had used extra accounts to get scores far more often than the rules allowed. They never saw a single answer. Why would extra scores count as cheating?

The answer starts with what a model is for. A model is trained on examples but used on new ones, and its value lies in generalization: performing well on inputs from the same source that it has never seen. Training performance cannot measure generalization, because training has already pushed the model to do well on exactly those examples. As the garden case three lessons ago showed, a flexible family can fit every training label and still predict new cases badly.

So before any training, part of the labeled data is set aside as a test set, and the rest becomes the training set. The model never learns from the test set. At the end, its score on the test set estimates how it will do on new data, and the estimate is honest for one reason only: nothing about the model was influenced by those examples.

That reason is fragile. Every time a developer looks at a test score and then changes something, the test set has influenced the model. Here is the worked case, made up but typical, showing how much that matters.

Step one: a team has a test set of one hundred examples and a model that is right eighty percent of the time on data like this. Its test score will not be exactly eighty. By chance alone it wobbles, typically by about four points either way.

Step two: the chance that this one model scores eighty-five or better on the test set is about thirteen percent.

Step three: now the team tries twenty versions of the model, with different settings, all equally good at eighty percent, and keeps whichever scores best on the test set. If their mistakes fall independently, the chance that at least one reaches eighty-five is about ninety-four percent, and the best score averages about eighty-seven.

Step four: the team reports eighty-seven. No version is better than eighty; the extra seven points were luck, harvested by choosing. Real versions make overlapping mistakes, which shrinks the effect but rarely removes it. That is what repeated scoring against the contest's test server could buy.

The cure is a third set. The data are split three ways: a training set for fitting, a validation set for choosing among versions and settings, and a test set used once, at the end, to report. Choices made on the validation set inflate the validation score, just as in step three, but the test score stays clean. When data are scarce, a method called cross-validation reuses them. Split the training data into, say, five equal parts, train five times, each time holding out a different part for validation, and average the five validation scores. Every example then serves for validation exactly once.

How big should the sets be? A common default is around eighty percent for training, with the rest divided between validation and testing, but what matters most is the absolute size of the test set. The wobble in step one shrinks as the test set grows: with ten thousand test examples instead of one hundred, it falls from about four points to about four tenths of a point.

A split must also imitate how the model will be used. Shuffling the examples randomly before splitting keeps the sets alike, but random shuffling is wrong in two common situations. If the model will predict the future, as with sales or prices, train on the earlier period and test on the later one; otherwise the model is tested with knowledge of the future it would never have. And if examples come in related groups, each whole group must go to one side.

Now a check. A made-up hospital has two thousand chest scans from five hundred patients, four scans each, and splits the scans at random into training and test sets. The test score is excellent. What is wrong? Answer before going on.

Almost every patient has scans on both sides of the split, so the model can score well by recognizing patients, from the shape of a rib cage or a surgical clip, rather than by recognizing disease. The test then measures memory of familiar people, not performance on new ones. The fix is to split by patient, so that all four scans of each patient fall on the same side. When information from the test side seeps into training like this, it is called leakage, and it is one of the commonest reasons a model that tested well fails in use.

The usual mistake is to treat the test set as a tool for improving the model. It is a measuring instrument, and each look that changes the model bends it a little. A test score is trustworthy only if the test set was used once.

You can now explain why training scores overstate performance, set up a training, validation and test split, show how choosing among versions inflates a reused score, and spot leakage in a split.

## Key ideas

- Generalization is performance on new inputs from the same source, and only data that played no part in building the model can measure it.
- Choosing the best of twenty equally good models on a one-hundred-example test set raised the reported score from a true eighty percent to about eighty-seven by luck alone.
- A validation set absorbs the choices among versions and settings, so the test set can be used once for an honest final score.
- Cross-validation splits the training data into parts and lets each part serve once for validation, which suits small datasets.
- A split must imitate use: test on later data for forecasts, and keep related examples, such as one patient's scans, on the same side.

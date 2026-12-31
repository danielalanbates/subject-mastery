# Machine Learning

In 1959 Arthur Samuel of IBM published Some Studies in Machine Learning Using the Game of Checkers, a paper often credited with spreading the term machine learning. His program scored board positions with a formula, much like the evaluation functions of the chess programs Shannon had proposed. The difference was who set the formula's weights. Samuel did not choose them by hand. The program adjusted them itself, by comparing its quick score for a position with the score that searching further ahead produced, over many games, including games against itself. In time it played better than Samuel, who was not an expert player. What does it mean for a program to learn a rule from examples rather than be given one, and how do we know it has learned rather than memorized?

Machine learning means building a program's behavior from data. Instead of writing the rule, a programmer supplies examples and a method that searches for a rule fitting them. The result is called a model. Each example is described by features, measurable facts such as a distance or a price. In the most common kind, supervised learning, each example also carries a label, the right answer, and the model learns to predict labels for examples it has never seen.

Here is the worked case, a made-up courier company that wants to predict which deliveries will be late from one feature, the distance in kilometers. It has nine past deliveries. Those of two, three, five and six kilometers were on time. Those of seven and eight kilometers were late. One of nine kilometers was on time. Those of eleven and twelve kilometers were late.

Step one: learn a threshold rule. The model has the form late if the distance is more than some cut-off. The learning method tries a cut-off between every pair of neighboring distances and counts training mistakes. A cut-off of six and a half kilometers does best: it gets eight of the nine right, missing only the nine-kilometer delivery that happened to be on time. Every other cut-off makes at least two mistakes.

Step two: build a memorizer for comparison. For any new delivery, it finds the past delivery with the nearest distance and copies its label. On the nine training deliveries it is perfect, nine out of nine, because each one is its own nearest neighbor.

Step three: test on new data. The company holds back four more deliveries that neither model saw: four kilometers, on time; eight point eight kilometers, late; nine point three kilometers, late; and thirteen kilometers, late. The threshold rule gets all four right. The memorizer looks up the nearest past delivery: for four kilometers that is on time, correct; for thirteen it is twelve, late, correct. But for eight point eight and nine point three, the nearest past delivery is the odd nine-kilometer one, so it predicts on time and is wrong twice. It scores two of four.

Step four: draw the lesson. The memorizer fit its training data better and new data worse. It had learned a quirk, perhaps one quiet day on the roads, as if it were a law. This is overfitting: a model so closely shaped to its training examples, noise included, that it generalizes badly. The opposite failure, underfitting, is a model too simple to capture the real pattern, such as one that predicts on time for everything.

That is why data is split. The training set is used to fit the model. The test set is kept aside, untouched, and used once at the end to estimate how the model will do on new cases. When designers compare many models, they set aside a third portion, often called a validation set, for choosing among them, so that the test set stays a fair final exam.

Supervised learning is one of three main kinds. In unsupervised learning the examples have no labels, and the method looks for structure on its own, such as grouping delivery addresses into clusters that could become new routes; nobody told it what the groups should be. In reinforcement learning, an agent takes actions and receives rewards or penalties, and learns which actions pay off over time, much as Samuel's program improved through its own play rather than from positions labeled by an expert.

The usual mistake is to judge a model by how well it does on its training data. A score on examples the model has already seen measures memory, not learning, and the memorizer's perfect nine out of nine was the most misleading number in the worked case. A subtler version is leakage, when information from the test set slips into training, for instance by cleaning or tuning with the whole data set first. Then the test score looks better than the model will ever perform.

Now a check. Model one scores ninety-nine of every hundred on its training data and seventy-one on test data. Model two scores eighty-eight on training and eighty-six on test. Which would you use, and what is happening to model one? Answer before going on.

Model two. Its test score, the only one that predicts future performance, is fifteen points higher. Model one is overfitting: the large gap between its training and test scores shows it learned details of its particular examples that do not carry over.

You can now explain how a model learns a rule from labeled examples, tell supervised, unsupervised and reinforcement learning apart, use a held-out test set to detect overfitting, and read the gap between training and test scores.

## Key ideas

- Machine learning builds a model from examples instead of hand-written rules, and Samuel's 1959 checkers program learned its own scoring weights.
- Supervised learning fits labeled examples, unsupervised learning finds structure in unlabeled data, and reinforcement learning learns actions from rewards.
- In the courier case, a cut-off of six and a half kilometers got eight of nine training cases and all four test cases right.
- The memorizer scored nine of nine on training but two of four on test, because it treated one odd delivery as a rule, which is overfitting.
- A model must be judged on test data it never saw during training, and a large gap between training and test scores signals overfitting.

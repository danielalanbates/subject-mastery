# Measuring Error with Loss Functions

In October 2006 Netflix offered a prize of one million dollars to anyone who could predict its customers' film ratings, on a scale of one to five stars, ten percent more accurately than its own system. Accuracy was defined by a single number, the root mean squared error of the predictions on secret test ratings, and the prize was won in September 2009 by a combined team called BellKor's Pragmatic Chaos. Thousands of teams spent three years pushing down that one number. Who decides how wrongness is measured, and does the choice change what a model learns?

A loss function turns a model's predictions and the true labels into one number, larger for worse predictions. Training means searching for the parameters with the lowest average loss over the training examples, so the loss is the model's entire definition of success. It is chosen by people, and different choices teach different behavior.

The most common loss for quantities is squared error: square each residual and average the squares, giving the mean squared error. Netflix's measure was its square root, which brings the units back to stars. The main alternative is absolute error: take each residual without its sign and average, giving the mean absolute error. Both are zero for perfect predictions, and both ignore the direction of a miss. They differ in how they treat large misses. Under squared error a miss of ten costs a hundred times as much as a miss of one; under absolute error, ten times as much.

Here is the worked case. The simplest possible model predicts the same number for every example, so the only question is which number. A made-up repair shop took two, three, three, four and thirteen hours to fix five laptops.

Step one: predict five hours, the average. The residuals are minus three, minus two, minus two, minus one and eight. Their squares average sixteen point four. Without signs, they average three point two.

Step two: predict three hours, the middle value when the times are sorted, called the median. The residuals are minus one, zero, zero, one and ten. Their squares average twenty point four. Without signs, they average two point four.

Step three: compare. Squared error prefers five; absolute error prefers three. In fact no constant does better than five under squared error, and none does better than three under absolute error. The average always minimizes the mean squared error, and the median always minimizes the mean absolute error.

Step four: see why. When the prediction is five, the thirteen-hour repair contributes sixty-four of the eighty-two squared units, so squared error drags the prediction toward it. Absolute error lets that repair count only in proportion to its distance, and the three typical repairs win.

Now a check. Suppose the slow repair had taken twenty-three hours instead of thirteen. Which constant prediction does each loss now prefer? Answer before going on.

Squared error prefers the new average, seven hours, which is longer than four of the five repairs. Absolute error still prefers three, the median, unmoved. One unusual example shifted the squared-error answer by two hours and the absolute-error answer not at all. So the choice depends on the stakes. If large misses are disastrous, the harshness of squared error is wanted. If the data contain occasional wild values that should not steer the model, absolute error is safer.

Classification needs a different loss, because the label is a category, not a quantity. Most classifiers output a probability for each category, and the standard loss is log loss, also called cross-entropy: the negative natural logarithm of the probability the model gave to the correct category. Giving the correct category nine tenths costs about one tenth. Giving it one half costs about seven tenths. Giving it one tenth costs about two point three, and one hundredth about four point six. The loss is small for confident correct answers and grows without limit as a model grows confident in a wrong one. Here the probability of the module on reasoning returns. Minimizing log loss is the same as choosing the parameters under which the observed labels were most probable, a principle called maximum likelihood. A classifier trained this way is estimating probabilities from data, as that module promised. The language models of a later module are trained with exactly this loss, one word at a time.

The usual mistake is to assume that the loss a model is trained on is the measure people care about. Often it is not. A spam filter may be trained on log loss but judged by how many real messages it wrongly discards. And a plain count of errors cannot be trained on directly, since nudging the parameters slightly almost never changes the count, which leaves no signal about which way to move. Training needs a loss that changes smoothly; judging needs a measure that matches the purpose. The module on evaluation returns to the second.

You can now compute mean squared and mean absolute error, explain why one prefers the average and the other the median, compute a log loss, and say why the trained loss and the judged measure can differ.

## Key ideas

- A loss function scores predictions against labels with one number, and training seeks the parameters with the lowest average loss.
- Squared error charges a miss of ten a hundred times as much as a miss of one, while absolute error charges it ten times as much.
- For repair times of two, three, three, four and thirteen hours, the best constant under squared error is the average, five, and under absolute error the median, three.
- Log loss charges the negative logarithm of the probability given to the correct category, so confident wrong answers cost without limit, and minimizing it is maximum likelihood.
- Models are trained on smooth losses but often judged by different measures chosen for their purpose.

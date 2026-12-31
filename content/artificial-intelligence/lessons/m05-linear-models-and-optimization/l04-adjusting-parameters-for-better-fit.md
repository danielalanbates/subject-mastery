# Adjusting Parameters for Better Fit

In 1998 Yann LeCun, Léon Bottou, Genevieve Orr and Klaus-Robert Müller published a practical guide to training networks called Efficient BackProp. Among its earliest pieces of advice, before anything about network design, was to shift every input so that its average over the training set is zero, and to rescale the inputs so that their spreads are similar. Why should the units in which data happen to be recorded affect how well gradient descent tunes a model's weights and bias?

The answer lies in what each parameter's update contains. Take a linear model with one input, so that the prediction is the weight times the input plus the bias, trained by gradient descent on mean squared error. Call the prediction minus the label the error for an example. Working out the rates of change gives two plain rules. The bias's rate of change is twice the average error. The weight's rate of change is twice the average of each error multiplied by its own input.

Read those rules as instructions. The bias moves according to whether the predictions run high or low overall, which is its job, since it shifts every prediction by the same amount. The weight moves according to errors scaled by inputs, so examples with large inputs push it hardest. That is sensible too, since the weight's effect grows with the input. The bias sets the height of the line; the weight sets its tilt.

Here is the worked case, a made-up print shop whose model predicts how many minutes a job takes from its number of pages. A one-page job took three minutes and a three-page job took seven, which a weight of two minutes per page and a bias of one minute of warm-up would fit exactly. The learning rate is five hundredths, and both parameters start at zero.

Step one: predict. With both parameters at zero, every prediction is zero, so the errors are minus three and minus seven, and the mean squared error is twenty-nine.

Step two: the bias's rate of change is twice the average error. The average error is minus five, so the rate is minus ten.

Step three: the weight's rate of change is twice the average of error times pages. Minus three times one is minus three, and minus seven times three is minus twenty-one. Those average minus twelve, so the rate is minus twenty-four.

Step four: update. The bias rises by five hundredths of ten, to one half. The weight rises by five hundredths of twenty-four, to one point two.

Step five: check. The new predictions are one point seven and four point one minutes, the errors shrink to minus one point three and minus two point nine, and the mean squared error falls from twenty-nine to just over five. Repeating the cycle brings the parameters to two and one.

The weight's rate was larger only because the inputs were bigger than one. That is where units enter.

Now a check. Suppose the shop measured job size in lines of text, about fifty lines per page, so that the inputs were fifty and one hundred fifty instead of one and three. Starting again from zero, what is the weight's first rate of change, and what happens with the same learning rate? Answer before going on.

The errors are unchanged, minus three and minus seven, but each is multiplied by an input fifty times larger, so the weight's rate is fifty times larger: minus one thousand two hundred. Five hundredths of that is sixty, so the weight leaps to sixty minutes per line, and the next predictions run to thousands of minutes. Training explodes. The bias's rate is still minus ten. No single learning rate suits both parameters: one small enough for the weight leaves the bias crawling.

This is the reason behind the 1998 advice. Rescaling each input to a similar spread puts all the rates of change on comparable scales, so one learning rate works for every parameter. Shifting each input to average zero does something subtler. In the print shop, subtract the average page count, two, so that the inputs become minus one and plus one. Now the weight's update depends only on whether the errors differ between small and large jobs, and the bias's only on whether they run high or low overall, so each can be corrected without disturbing the other. With centered inputs, the print-shop model trains at a learning rate of two tenths in about a dozen steps; with the raw inputs, that rate makes it diverge.

The usual mistake is to treat the bias as a minor afterthought that can be dropped. Without it, the prediction for an input of zero must be zero, so the line is forced through the origin. The print shop would have to pretend there is no warm-up, and the best line through the origin, two point four minutes per page, gets both jobs wrong. The bias costs one parameter and frees the height of the line from its tilt.

One more adjustment belongs here. A penalty on large weights, the regularization of the lesson on overfitting, appears in this machinery as an extra pull on each weight toward zero at every update, while the bias is usually left unpenalized.

You can now compute the updates for a weight and a bias by hand, explain why large inputs produce large weight updates, and say why rescaling and centering inputs let one learning rate train every parameter.

## Key ideas

- Under mean squared error, a bias's rate of change is twice the average error, and a weight's is twice the average of each error times its input.
- In the print-shop case, one step from zero with a learning rate of five hundredths raised the bias to one half and the weight to one point two, and cut the loss from twenty-nine to just over five.
- Inputs fifty times larger make the weight's rate of change fifty times larger, so a learning rate suited to the bias makes the weight explode.
- Rescaling inputs to similar spreads lets one learning rate serve all parameters, and centering inputs lets the weight and bias be corrected independently.
- The bias frees a line from passing through the origin, and a penalty on large weights acts as a pull toward zero at every update.

# The Mechanics of Gradient Descent

In 1847 the French mathematician Augustin-Louis Cauchy sent a short note to the Academy of Sciences in Paris describing a general way to solve systems of equations, of the kind that arise in the long calculations of astronomy. Instead of solving them directly, he proposed measuring how far a guess was from satisfying them, changing the guess in the direction that reduced that measure fastest, and repeating. The method, now called gradient descent, trains almost every model in modern artificial intelligence, including those with billions of parameters. How does it know which way to go, and how big a step should it take?

The previous lesson turned the question of how wrong a model is into a number, the loss, which depends on the parameters. Picture the loss as a height above every possible setting of the parameters; training wants the lowest point. With one or two parameters one could try every setting, but with millions that is hopeless, so the method uses local information only. At the current setting, which way is down, and how steeply?

That information is the derivative. For a single parameter, the derivative of the loss is its rate of change: if the derivative is twenty, raising the parameter by a tiny amount raises the loss by about twenty times that amount. With many parameters there is one such rate for each, and the list of them is the gradient. The gradient points in the direction in which the loss rises fastest, so gradient descent steps the opposite way. The update rule is the whole algorithm: subtract from each parameter its own rate of change multiplied by a small number called the learning rate. The learning rate is a hyperparameter, a setting chosen by people rather than learned from data.

The rule has its own brakes. Where the loss is steep, the derivatives are large and the steps are long. Near the bottom the slope flattens, the derivatives shrink, and the steps shorten without anyone intervening.

Here is the worked case, a made-up model that predicts the postage on a parcel from its weight, using a single parameter and no bias. One training parcel of one kilogram cost two dollars, and another of three kilograms cost six dollars, so the perfect parameter is two dollars per kilogram. The loss is the mean squared error, and for this data its derivative works out to ten times the gap between the parameter and two. The learning rate is five hundredths, and the parameter starts at zero.

Step one: at zero the loss is twenty, and the derivative is ten times minus two, which is minus twenty. Five hundredths of minus twenty is minus one, and subtracting it moves the parameter up to one.

Step two: at one the loss is five, and the derivative is minus ten. The step is half a unit, so the parameter moves to one and a half.

Step three: at one and a half the loss is one and a quarter, the derivative is minus five, and the parameter moves to one and three quarters.

Step four: the pattern is now clear. Each step halves the gap to two and cuts the loss to a quarter. After ten steps from the start, the gap is under two thousandths. Training stops when the loss stops improving by any amount that matters.

Why halving? Each step subtracts five hundredths times ten times the gap, which is half the gap. The learning rate multiplied by the steepness of the loss sets the fraction of the gap removed per step. That makes the next question easy to reason about.

Now a check. Run the same model from zero with a learning rate of two tenths instead of five hundredths. Where is the parameter after one step, and after two? Answer before going on.

After one step it is at four, since two tenths of twenty is four. Now the gap is plus two, the derivative is plus twenty, and the next step subtracts four, back to zero. The parameter bounces between zero and four forever, with the loss stuck at twenty. Each step removes two tenths times ten, which is twice the gap, overshooting by exactly as much as it corrects. With any larger learning rate the bounces grow and the loss explodes. With a rate between one tenth and two tenths, the parameter overshoots and then settles; below one tenth, it approaches from one side, as in the worked case.

The usual mistake is to think that a larger learning rate always means faster training. Up to a point it does; beyond it, the step that should speed progress overshoots the bottom and climbs the other side. The usable range depends on how sharply the loss curves, which is rarely known in advance, so in practice people try a few rates spaced by factors of ten and watch the loss.

For linear regression with squared error, the loss is shaped like a bowl with a single lowest point, and gradient descent with a small enough learning rate reaches it from any start. Neural networks have losses with many dips and flat stretches, where the method may settle somewhere short of the best; the module on neural networks takes that up.

You can now explain what the gradient measures, apply the update rule by hand, say why steps shrink near the bottom, and predict when a learning rate is too large.

## Key ideas

- Gradient descent repeatedly subtracts from each parameter its rate of change of loss multiplied by a learning rate.
- The gradient points toward the fastest increase in loss, so stepping against it lowers the loss, and steps shrink as the slope flattens near the bottom.
- In the postage case, with a learning rate of five hundredths, each step halved the gap between the parameter and its best value of two and cut the loss to a quarter.
- With a learning rate of two tenths the same model bounced between zero and four forever, and with larger rates it diverged.
- The learning rate is a hyperparameter whose usable range depends on how sharply the loss curves, and too large a rate is worse, not faster.

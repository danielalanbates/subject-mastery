# The Intuition of Backpropagation

A network with a million weights needs, at every training step, the rate of change of its loss with respect to each one. The obvious way to find a rate is to nudge one weight, run the network again and see how the loss moves. For a million weights, that means a million and one runs of the network per step. Backpropagation gets all million rates for a small multiple of the cost of one run, typically two or three, however many weights there are. How can one backward sweep give every weight its share of the blame?

The idea rests on the chain rule of calculus, which says that rates of change multiply along a chain of effects. If turning a dial by one unit moves a needle by three, and each unit of the needle moves a pointer by two, then the dial moves the pointer by six. In a network, a weight affects the loss only through a chain: it changes a unit's total, which changes that unit's output, which changes the next layer's totals, and so on to the prediction and the loss. Multiply the small local rates along that chain and you have the weight's rate of change.

The saving comes from the order of work. Run the network forward once and keep every unit's total and output. Then start at the loss and work backward, layer by layer, computing how much the loss changes per unit change in each unit's output. That quantity for one layer is built from the same quantity for the layer after it, which has just been computed, so nothing is computed twice. Once a unit's share is known, the rate for each weight feeding into it is that share times the input the weight carried.

Here is the worked case, the smallest network with a hidden layer: one input, one hidden rectifier unit, and one output unit with no activation, with no biases to keep the arithmetic short. The input is two, the first weight is one half, the second weight is three, the label is one, and the loss is the squared error.

Step one: forward. The hidden total is one half times two, which is one, and the rectifier passes it unchanged. The prediction is three times one, which is three. The error is two, and the loss is four.

Step two: start at the end. The loss's rate of change with respect to the prediction is twice the error, which is four.

Step three: the second weight multiplied a hidden output of one, so its rate is four times one, which is four.

Step four: pass the signal back through the second weight. The loss's rate with respect to the hidden output is four times the second weight, three, which is twelve. The rectifier's slope is one, because its total was positive, so the rate with respect to the hidden total is still twelve.

Step five: the first weight multiplied the input of two, so its rate is twelve times two, which is twenty-four.

Step six: check by nudging. Raise the first weight by one hundredth and run forward again. The prediction becomes three point oh six and the loss about four point two four, an increase of about twenty-four hundredths, which is twenty-four times the nudge, as backpropagation said.

Step seven: update by gradient descent with a learning rate of one hundredth. The first weight falls by twenty-four hundredths, to twenty-six hundredths, and the second by four hundredths, to two point nine six. Running forward again, the prediction drops to about one point five four, and the loss falls from four to about twenty-nine hundredths.

The first weight's rate was six times the second's, because its effect passed through the large second weight and was doubled by the input. Blame here means sensitivity, not fault.

When a unit feeds several units in the next layer, its output affects the loss along several paths, and the rule is to add the rates from each path. Multiplying along paths and adding across them is all of backpropagation. Software now applies it automatically to any computation built from differentiable pieces, a technique called reverse-mode automatic differentiation, described by Seppo Linnainmaa in 1970, years before its use for training networks became famous in 1986.

Now a check. Start again with the first weight at minus one half instead of one half. What is the prediction, and what are the two weights' rates of change? Answer before going on.

The hidden total is minus one, the rectifier outputs zero, and the prediction is zero, so the error is minus one and the loss is one. Yet both rates are zero. The second weight multiplied an output of zero, and the signal passed back meets the rectifier's slope of zero on its negative side and stops. The loss is not zero, but neither weight will move. This is the stalled unit of the previous lesson, seen in the arithmetic: blame travels only along paths whose slopes are not zero.

The usual mistake is to treat backpropagation as the learning algorithm. It computes rates of change and nothing more. The learning happens in the separate update, gradient descent or one of its variants, which decides how far to move on those rates. A network that learns badly may have correct gradients and a poor learning rate, or a sound update rule fed gradients that have shrunk to nothing.

You can now explain the chain rule's role, compute a backward pass by hand, verify a gradient by nudging, and separate computing gradients from using them.

## Key ideas

- Backpropagation computes every weight's rate of change of loss in one backward sweep, at a small multiple of the cost of one forward run.
- Rates of change multiply along each chain of effects from a weight to the loss, and add across separate paths.
- In the worked network, with input two, weights one half and three, and label one, the rates were twenty-four and four, and one update cut the loss from four to about twenty-nine hundredths.
- Nudging the first weight by one hundredth raised the loss by about twenty-four hundredths, confirming the backpropagated rate.
- Backpropagation only computes gradients, a separate rule such as gradient descent uses them, and a rectifier with a negative total passes no signal back.

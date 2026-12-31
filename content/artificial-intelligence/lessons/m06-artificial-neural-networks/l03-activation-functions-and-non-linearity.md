# Activation Functions and Non Linearity

The function inside most modern neural networks can be stated in one sentence: keep a number if it is positive, and replace it with zero if it is negative. It is called the rectified linear unit, or rectifier for short. It looks too crude to matter. Yet remove it, or something like it, from a network of a hundred layers, and the whole network can compute nothing that a single linear model could not. Why does a network need a bend, and what makes one bend better than another?

Start with the collapse. Suppose a first layer, with one input, one unit and no activation, multiplies by three and adds one, and a second layer multiplies the result by two and subtracts five. Feed in any number, and the output is six times the input minus three: one layer in disguise. The same algebra holds for any number of units and layers: a weighted sum of weighted sums is a weighted sum, so a stack of linear layers, however deep, is exactly equivalent to a single linear layer. Depth adds nothing unless the activation function, applied to each unit's total, is non-linear: its output must not be a fixed multiple of its input plus a constant.

Here is the worked case, a made-up network that measures how uncomfortable a room is: the distance of its temperature from twenty-one degrees Celsius, in either direction. No linear model can do this, since the output must fall as the temperature rises toward twenty-one and then rise again, and a straight line only goes one way.

Step one: the first hidden unit has a weight of one on temperature and a bias of minus twenty-one, followed by the rectifier. It reports how far the room is above twenty-one, or zero if it is not above.

Step two: the second hidden unit has a weight of minus one and a bias of twenty-one, followed by the rectifier. It reports how far the room is below twenty-one, or zero.

Step three: the output unit adds the two hidden outputs, with weights of one and one and no bias.

Step four: run it. At eighteen degrees the first unit's total is minus three, rectified to zero, and the second's is three, so the output is three. At twenty-one the output is zero. At twenty-five the first gives four and the second zero, so the output is four. The network computes a V shape with its point at twenty-one.

Step five: remove the rectifiers. The first unit now reports temperature minus twenty-one, the second twenty-one minus temperature, and their sum is zero at every temperature. Without the bends, the network collapses not merely to a line but to a flat line.

Now a check. Keep the rectifiers, but change the output unit so that it subtracts the second hidden output from the first instead of adding them. What does the network now compute? Answer before going on.

It computes temperature minus twenty-one, a straight line. At eighteen it gives zero minus three, which is minus three; at twenty-five, four minus zero, which is four. The two bends cancel exactly. So the presence of activations alone does not make a network non-linear; what matters is how the next layer combines them, and training chooses those combinations.

With many rectifier units, each bending at a different input value, a network's output becomes a chain of straight pieces joined at the bends, and enough pieces can follow any smooth curve closely. That is the mechanism behind the approximation results of the previous lesson.

Older networks used curved activations. The logistic sigmoid squashes any total smoothly into the range from zero to one, and the hyperbolic tangent squashes it into the range from minus one to one. Their weakness is saturation. The sigmoid's slope is one quarter at a total of zero but under seven thousandths at a total of five. For large totals, positive or negative, the output barely changes whatever the input does, and as the lesson on backpropagation shows, learning depends on those slopes. The rectifier's slope is exactly one for every positive total, so it never saturates on that side, and it is cheap to compute. Its drawback is the other side: a unit whose total stays negative outputs zero with a slope of zero, and can stop learning entirely. Variants such as the leaky rectifier give negative totals a small slope instead.

The output layer's activation suits the prediction instead: none for a quantity, the sigmoid for a yes-or-no probability, and a function called softmax, which turns a list of totals into probabilities that add to one, for several categories.

The usual mistake is to think that the rectifier, being made of two straight pieces, is linear and therefore no help. Linearity is a property of the whole function, and a corner breaks it. For any straight line, the value at zero lies exactly halfway between the values at minus one and one. For the rectifier those values are zero and one, but the value at zero is zero, not one half. A single corner per unit is all the non-linearity a network needs, because thousands of corners, placed and combined by training, can build almost any shape.

You can now show that stacked linear layers collapse into one, build a V shape from two rectifier units, explain saturation, and say why output layers use the activations they do.

## Key ideas

- Any stack of layers without non-linear activations equals a single linear layer, as tripling and adding one, then doubling and subtracting five, equals six times the input minus three.
- Two rectifier units reporting how far a temperature lies above and below twenty-one degrees, added together, compute the distance from twenty-one, which no linear model can.
- Without the rectifiers that network outputs zero at every temperature, and subtracting the two units instead of adding them cancels the bends into a straight line.
- The sigmoid's slope falls from one quarter at a total of zero to under seven thousandths at five, while the rectifier keeps a slope of one for every positive total.
- Output layers use no activation for quantities, a sigmoid for yes-or-no probabilities and softmax for several categories.

# Layers and Network Architecture

A circuit designer who needs a gate for "exactly one of two inputs" builds it from two simpler gates. One fires when at least one input is on, the other when both are on, and the final output says yes when the first fires and the second does not. The previous lesson proved that no single artificial unit can compute exactly one of two. Yet each simpler gate can be a single unit, and so can the final combination. Put three units in two stages and the impossible becomes easy. What does the middle stage do that makes the difference?

A network arranges units in layers. The input layer is not really units at all: it holds the input numbers and passes each of them to every unit of the next layer. Each later layer computes, unit by unit, a weighted sum of the previous layer's outputs plus a bias, followed by an activation. The last layer is the output layer, whose results are the network's predictions. The layers in between are hidden layers. They are hidden only in the sense that their outputs are neither supplied nor reported: no label says what they should be, so training must decide what they compute. When every unit in one layer feeds every unit in the next, and signals flow only forward from input to output, the network is called fully connected and feedforward.

Here is the worked case, the exclusive-or network, built from step units that output one when their total is above zero.

Step one: the hidden layer has two units. The first has weights of one and one and a bias of minus a half, so it fires when at least one input is on. The second has weights of one and one and a bias of minus one and a half, so it fires only when both are on.

Step two: the output unit takes the two hidden outputs. It gives the first a weight of one and the second a weight of minus one, and it has a bias of minus a half.

Step three: run all four inputs forward. Both off: neither hidden unit fires, the output total is minus a half, and the answer is no. First input only: the first hidden unit fires and the second does not, the output total is one half, yes. Second input only: the same, yes. Both on: both hidden units fire, and the output total is one, minus one, minus a half, which is minus a half, no. That is exclusive or.

Step four: see why it worked. Describe each input by the pair of hidden outputs it produces. Both off becomes zero and zero. Each single input becomes one and zero, the same point. Both on becomes one and one. The two yes cases, which sat at opposite corners, have been moved onto a single point, and now a straight line separates yes from no. The output unit is still a single perceptron drawing a straight boundary; the hidden layer changed the space it draws in.

That is what hidden layers are for. Each layer re-represents its input, so that a problem tangled for one layer becomes simpler for the next. In networks trained on photographs, early layers often come to respond to edges and patches of color and later layers to larger parts of objects, though nobody specifies this; it emerges because it lowers the loss. Here the hidden weights were set by hand; finding them from examples is the job of backpropagation, two lessons on.

How much can such networks express? Results from 1989 onward, by George Cybenko and by Kurt Hornik and colleagues, showed that one hidden layer of suitable non-linear units can approximate any continuous function on a bounded range of inputs as closely as desired. The catch is the number of units needed, which may be astronomical, and the results say nothing about how to find the weights. In practice, several narrower layers often do with far fewer units what one wide layer would need, because later layers reuse what earlier layers computed. Networks with many hidden layers are called deep, which is where deep learning gets its name.

The size of a network is counted in parameters. A fully connected layer has one weight for every pairing of a unit in the previous layer with a unit in this layer, plus one bias per unit. A network with ten inputs, two hidden layers of eight units each, and three outputs has eighty weights into the first hidden layer, sixty-four into the second and twenty-four into the output, plus nineteen biases, for one hundred eighty-seven parameters.

Now a check. How many parameters does a single fully connected layer have if it takes four inputs and has five units? Answer before going on.

Twenty-five: four times five gives twenty weights, plus five biases. Because the weight count multiplies the sizes of neighbouring layers, fully connected layers become very expensive for large inputs such as images, a problem the specialized architectures of the next module address.

The usual mistake is to think that a network's shape, its number of layers and units, determines what it does. The architecture fixes only the family of functions. The exclusive-or architecture above, with other weights, computes "at least one", or nothing useful. Everything particular to the task lives in the weights.

You can now describe input, hidden and output layers, run a small network forward by hand, explain how a hidden layer makes a problem separable, and count a network's parameters.

## Key ideas

- A feedforward network passes inputs through hidden layers to an output layer, each unit computing a weighted sum of the previous layer's outputs plus a bias, then an activation.
- Two hidden step units for "at least one" and "both", feeding an output unit that takes the first minus the second, compute exclusive or.
- The hidden layer moves both single-input cases onto one point, so the output unit's straight boundary can separate yes from no.
- A single hidden layer with enough units can approximate any continuous function on a bounded range, but deep networks often need far fewer units.
- A fully connected layer has one weight per pairing of input and unit plus one bias per unit, so ten inputs, two hidden layers of eight and three outputs make one hundred eighty-seven parameters.

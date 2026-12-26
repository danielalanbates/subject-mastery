# The Mathematical Model of Neurons

Around 1960 Frank Rosenblatt's group at the Cornell Aeronautical Laboratory completed a machine called the Mark One Perceptron. Its eye was a grid of four hundred light sensors, twenty by twenty. Its memory was a bank of potentiometers, knobs that each set the strength of one connection, and when the machine misclassified a pattern, electric motors turned the knobs. The lesson on connectionism in the first module told how that line of work was set back in 1969, and promised to show exactly why one layer fails on a task as simple as "exactly one of two inputs is on". What does a single artificial neuron compute, how does it learn, and where precisely does it break?

An artificial neuron, or unit, takes several numbers as inputs, multiplies each by its own weight, adds the products, and adds a bias. That much is the linear model of the previous module. Then it applies an activation function to the total. In Rosenblatt's perceptron the activation was a step: output one if the total is above zero, and zero otherwise. So a perceptron is a linear model followed by a yes-or-no decision. Geometrically, the inputs whose total is exactly zero form a straight line when there are two inputs, or a flat sheet in more dimensions, and the unit says yes on one side and no on the other. The weights set the direction of that boundary, and the bias slides it.

The perceptron learning rule is simple. Show an example. If the output is right, change nothing. If the unit said zero when the label was one, add each input to its weight and add one to the bias. If it said one when the label was zero, subtract instead. The reason is direct: adding the inputs to the weights raises this example's total by the sum of its squared inputs, plus one from the bias, so the unit moves toward the right answer on the example it just missed. In 1962 Albert Novikoff proved that if some straight boundary separates the yes examples from the no examples, the rule finds one after finitely many mistakes.

Here is the worked case: teaching a unit the rule "at least one of two inputs is on". Each input is zero or one, and the four examples are shown in the order both on, both off, second only, first only. The weights and the bias start at zero.

Step one: both inputs on. The total is zero, so the output is zero, but the label is one. Add the inputs: each weight becomes one, and the bias becomes one.

Step two: both off. The total is just the bias, one, so the output is one, but the label is zero. Subtract: the inputs are zero, so the weights stay at one, and the bias drops to zero.

Step three: second input only. The total is one and the output is one, correct. First input only: also correct.

Step four: a second pass. Both on gives a total of two, yes. Both off gives zero, no. Each single input gives one, yes. Every example is right, and learning stops with weights of one and one and a bias of zero, after just two mistakes.

Now the promised failure. The rule "exactly one of two inputs is on", called exclusive or, says yes for each single input and no for both off and for both on. Suppose some weights and bias computed it. Both off must give no, so the bias is zero or less. The first input alone must give yes, so the first weight plus the bias is above zero, and likewise for the second. Add those two facts: the two weights plus twice the bias is above zero. Take away one bias, which is zero or less, and what remains, the two weights plus one bias, is still above zero. But that is exactly the total for both on, which must give no. The four requirements contradict each other, so no such weights exist. In pictures, the yes cases sit at opposite corners of a square and the no cases at the other two corners, and no straight line puts opposite corners on the same side. Given exclusive or, the learning rule cycles forever.

Now a check. Give weights and a bias for a single unit that says yes only when both inputs are on. Answer before going on.

One choice is weights of one and one with a bias of minus one and a half. Both on totals one half, yes. A single input totals minus a half, no. Both off totals minus one and a half, no. Any line that cuts off the both-on corner alone will do, which is why "both" is learnable by one unit and "exactly one" is not.

The usual mistake is to take the 1969 result as a proof that neural networks cannot compute exclusive or. Marvin Minsky and Seymour Papert proved limits for a single layer of adjustable weights. A network with a middle layer computes exclusive or easily, as the next lesson shows; what was missing in 1969 was a good way to train such networks.

In a larger network, many units read the same inputs, and their single outputs become the inputs of the next units. Modern networks replace the step with other activations, for reasons later lessons explain, but the computation keeps its shape: weighted sum, bias, activation.

You can now compute a unit's output, apply the perceptron learning rule by hand, and prove that no single unit computes exclusive or.

## Key ideas

- An artificial neuron computes a weighted sum of its inputs plus a bias and passes the total through an activation function, which in the perceptron was a step to one or zero.
- A perceptron's yes and no regions are divided by a straight line, or a flat sheet in more dimensions, whose direction the weights set and whose position the bias sets.
- The perceptron rule adds a missed yes example's inputs to the weights and subtracts a missed no example's, and it learned "at least one input on" after two mistakes.
- No single unit computes exclusive or, because the requirements for the two single inputs together force a yes when both are on.
- Novikoff proved in 1962 that the rule finds a separating boundary whenever one exists.

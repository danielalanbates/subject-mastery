# Neural Networks and Deep Learning

In 2012 the yearly ImageNet challenge asked computer programs to sort photographs into a thousand categories after training on about a million and a quarter labeled images. A program's answer counted as wrong if the correct label was not among its top five guesses. That autumn a team from the University of Toronto, Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, entered a deep neural network trained on two graphics processing units. Its error rate was about fifteen percent. The next best entry's was about twenty-six. Within a few years most leading image recognizers were built the same way. What is a neural network, how does training make it better, and why did depth make such a difference?

Start with one artificial neuron. It receives several numbers as inputs. It multiplies each input by a weight, a connection strength, adds the results, and adds one more number called a bias. Then it passes the total through an activation function. A common choice is simple: if the total is negative, output zero; otherwise output the total unchanged. The bend matters. Without it, any stack of neurons would still compute only a weighted sum of the inputs, so extra layers would add nothing. With it, layers can build up shapes no single sum could.

A neural network arranges many such neurons in layers. An input layer receives the raw data, such as the brightness of each pixel. Hidden layers transform it. An output layer gives the answer, such as a score for each of the thousand categories. Every connection has its own weight, and the Toronto network had about sixty million of them. A network with many hidden layers is called deep, and training such networks is called deep learning. Like any machine-learning model, the network learns from labeled examples, and what it learns is its weights.

Here is the worked case: one training step for a single neuron, with made-up numbers. The neuron has two inputs, one and two, weights of one half and one quarter, and a bias of zero. The correct output for this example is two.

Step one: compute the output. One times one half is one half. Two times one quarter is one half. The total is one, which is positive, so the activation passes it unchanged. The output is one.

Step two: measure the error. The target is two and the output is one, so the error is plus one. The neuron's answer is too low.

Step three: adjust each weight. The rule is to add the learning rate, a small step size, here one tenth, times the error, times that weight's own input. The first weight grows by one tenth times one times one, to six tenths. The second grows by one tenth times one times two, to forty-five hundredths. The second weight moved twice as much because its input was twice as large, so it had more to do with the shortfall.

Step four: check. Now one times six tenths plus two times forty-five hundredths gives one and a half. The error has halved, from one to one half.

This rule is gradient descent in its simplest form: each step changes every weight in proportion to how much it affects the error, in the direction that reduces it. Real training repeats such steps millions of times over many examples.

Now a check. Apply the same rule once more, starting from weights of six tenths and forty-five hundredths, with the same inputs and target. What is the new output? Answer before going on.

The error is now one half. The first weight grows by one tenth times one half times one, to sixty-five hundredths. The second grows by one tenth times one half times two, to fifty-five hundredths. The output becomes sixty-five hundredths plus one hundred ten hundredths, which is one and three quarters. The error halves again, to one quarter.

For a neuron hidden deep inside a network there is no target of its own, so how does it learn? The method called backpropagation passes the output error backward, layer by layer, giving each hidden neuron a share of the blame according to the weights that connect it to the neurons it feeds. It was made widely known in 1986 by David Rumelhart, Geoffrey Hinton and Ronald Williams, though Seppo Linnainmaa and Paul Werbos had described its mathematics earlier.

Why did depth win in 2012 rather than in 1986? Three things came together. Large labeled collections such as ImageNet gave networks enough examples to learn sixty million weights without simply memorizing. Graphics processing units, built for video games, did the millions of multiplications in parallel. And many layers let networks build features step by step: early layers come to respond to edges, middle layers to textures and parts, and late layers to whole objects. Speech recognition followed the same path around the same years, as deep networks replaced older methods of matching sounds to words.

The usual mistake is to imagine that someone programmed those features, telling the network to look for whiskers or wheels. Nobody did. Researchers who probe trained networks find edge detectors and texture detectors that arose only because they reduced the error. The opposite mistake is to think artificial neurons are faithful copies of brain cells. They were loosely inspired by them, but each one is just a weighted sum followed by a bend.

You can now describe how a neuron computes, carry out a weight update by hand, explain backpropagation in words and say why depth transformed recognition.

## Key ideas

- An artificial neuron multiplies its inputs by weights, adds them and a bias, and passes the total through an activation function whose bend lets layers do more than one weighted sum.
- Training adjusts each weight by the learning rate times the error times that weight's input, a simple form of gradient descent.
- In the worked case one step raised the output from one to one and a half and a second step to one and three quarters, halving the error each time.
- Backpropagation, popularized in 1986, passes the error backward so that hidden neurons share the blame through their connection weights.
- Deep networks won the 2012 ImageNet challenge with about fifteen percent error against about twenty-six because large labeled data, graphics processors and many layers came together.

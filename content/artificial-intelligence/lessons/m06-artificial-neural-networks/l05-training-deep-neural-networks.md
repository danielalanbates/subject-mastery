# Training Deep Neural Networks

In 2015 Kaiming He and three colleagues at Microsoft Research reported a puzzling result. On a standard collection of small photographs, a plain network of fifty-six layers ended training with a higher error than a network of twenty layers, not only on test images but on the training images themselves. The deeper network could in principle have copied the shallower one, with its extra layers passing their inputs through unchanged, yet training never found that solution. Overfitting cannot explain a worse training score. What goes wrong as networks get deep, and how did the field learn to train networks with a hundred layers or more?

The trouble lies in the arithmetic of backpropagation. The signal sent back to an early layer is a product: at every layer it passes, it is multiplied by that layer's weights and by the slopes of its activations. A product of many numbers is fragile. If the typical factor is below one, the product shrinks toward zero exponentially with depth; if above one, it grows without limit. The first is the vanishing gradient problem, analysed by Sepp Hochreiter in his 1991 thesis in Munich, and the second the exploding gradient problem. Either way the early layers receive useless rates of change, too small to move them or so large that one update wrecks them.

Here is the worked case, a made-up chain of ten layers, one unit each, with sigmoid activations and every weight equal to one.

Step one: the sigmoid's slope is at most one quarter, reached when a unit's total is exactly zero. Suppose, generously, that every unit sits at that best point.

Step two: going back through one layer multiplies the signal by the weight, one, and the slope, one quarter.

Step three: going back through all ten layers multiplies it by one quarter ten times, which is about one millionth.

Step four: so the first layer's rate of change is about a millionth of the last layer's. A learning rate that moves the last layer sensibly leaves the first layer almost still, and that was the best case, since away from zero the sigmoid's slope is far smaller.

Step five: replace the sigmoids with rectifiers. For a unit whose total is positive the slope is one, so the factor per layer is just the weight, and with weights near one the signal reaches the first layer at full strength.

Four further techniques attack the product in different ways.

First, initialization. Before training, weights are set to random values, and their scale decides whether signals grow or shrink from the start. Xavier Glorot and Yoshua Bengio in 2010, and He and colleagues in 2015 for rectifier networks, gave rules that scale each layer's random weights to its number of inputs. Signals then keep roughly the same typical size from layer to layer. The values must also differ: units in a layer that start with identical weights receive identical updates and stay identical forever.

Second, normalization. Batch normalization, introduced by Sergey Ioffe and Christian Szegedy in 2015, rescales each unit's totals across a minibatch to a standard average and spread, keeping signals in the range where slopes are healthy even as earlier layers change. Related versions normalize across the units of a layer instead, which is common in language models.

Third, residual connections, the answer He's team gave to their own puzzle. Each block of layers computes a change to its input, and the block's output is the input plus that change. Passing the input through unchanged then requires only a change of zero, which is easy to learn. In backpropagation the addition gives every block a direct path back with a factor of exactly one, so the signal to early layers no longer hangs on a long product. With residual connections the team trained a network of one hundred fifty-two layers that won the 2015 ImageNet recognition contest.

Fourth, against explosions, gradient clipping scales the gradient down whenever its overall size exceeds a set limit.

Now a check. Suppose that in a chain of twenty rectifier layers every unit's total stays positive and every weight is one and a half. By roughly what factor is the signal multiplied on its way back to the first layer? Answer before going on.

About three thousand three hundred: one and a half multiplied by itself twenty times. The first layer would receive a rate thousands of times larger than the last, and a single update would throw it far from any sensible value. This is why initialization aims for factors near one. A little above or below, repeated many times, is a disaster either way.

Deep networks also have enormous capacity, so overfitting returns, and besides the earlier remedies they often use dropout, introduced by Geoffrey Hinton's group around 2012. During training each hidden unit is switched off at random, often with a probability of one half, so no unit can rely on a particular partner. At test time all units are used, with outputs scaled to match.

The usual mistake is to diagnose every failure of a deep network as overfitting. Overfitting shows as low training error with high validation error. The fifty-six-layer network had high training error, a failure of optimization: the method could not find good weights that existed. The remedies differ completely. Overfitting calls for more data or regularization; an optimization failure calls for better initialization, normalization, residual connections or another learning rate.

You can now explain why gradients vanish or explode with depth, compute the shrinkage through a chain of layers, name the techniques that keep signals healthy, and tell an optimization failure from overfitting.

## Key ideas

- Backpropagated signals are products of one factor per layer, so with depth they vanish when typical factors are below one and explode when above one.
- Through ten sigmoid layers at their steepest, with weights of one, the signal shrinks to about a millionth, while twenty rectifier layers with weights of one and a half multiply it by about three thousand three hundred.
- Rectifiers, initialization scaled to each layer's number of inputs, normalization and residual connections each keep the per-layer factor near one.
- Residual connections add each block's input to its output, giving the backward signal a direct path, and let He's team train a network of one hundred fifty-two layers in 2015.
- High training error in a deep network signals an optimization failure, not overfitting, and the two need different remedies.

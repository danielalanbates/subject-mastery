# Scaling Optimization for Complex Tasks

In 1951 the statisticians Herbert Robbins and Sutton Monro published a short paper called A Stochastic Approximation Method. It showed that a quantity can be steered to its target using measurements that are each noisy, provided the steps shrink at a suitable rate. They were not thinking about learning machines, yet their idea is what makes it possible to train a model on billions of examples. The gradient descent of the previous lessons computes the loss over every training example before taking a single step. What happens when one step would mean reading a billion examples?

The full gradient is an average: each training example contributes its own rate of change, and the gradient is the mean of those contributions. An average can be estimated from a sample. Stochastic gradient descent, stochastic meaning random, does exactly that. At each step it draws a small random batch of examples, called a minibatch, averages their contributions, and steps on that estimate. The estimate is noisy, but it is right on average, and it costs a tiny fraction as much.

Here is the worked case, a made-up model with a single weight and no bias, like the postage model, fitted by squared error to four training examples. Inputs of one, two, three and four have labels of three, three, seven and seven. The weight currently stands at one.

Step one: compute each example's contribution, twice the error times the input. The four contributions are minus four, minus four, minus twenty-four and minus twenty-four.

Step two: the full gradient is their average, minus fourteen.

Step three: now use minibatches of two. There are six possible pairs. The pair of the first two examples gives minus four, the pair of the last two gives minus twenty-four, and each of the four mixed pairs gives minus fourteen.

Step four: compare. Every minibatch estimate is negative, so every one says to raise the weight, which is correct. Their sizes range from four to twenty-four, but averaged over all six pairs they give exactly minus fourteen. The estimate is unbiased: it errs in both directions, and its errors cancel over many steps.

Step five: count the cost. For a training set of a billion examples, one full gradient reads all billion, while a minibatch of a thousand reads a millionth as much. In the time one exact step takes, stochastic descent takes a million noisy ones, each usually pointing roughly the right way.

Why is the noise tolerable? The error of an average shrinks only with the square root of the sample size, so quadrupling a minibatch halves its noise but quadruples its cost. Past a modest size, extra examples per step buy little. And the noise can even help. The losses of large models are full of flat stretches and saddle points, places where the surface rises in some directions and falls in others, and random jostling helps the search move off them. Some research also suggests that noisy training tends to end in broad, flat valleys that generalize better, though that explanation is still debated.

The second adaptation is momentum. Instead of stepping on the current gradient alone, the optimizer keeps a running velocity. Each step, it multiplies the old velocity by a number such as nine tenths and adds the new gradient. Noise that points one way and then the other largely cancels in the velocity, while a direction that is consistently downhill accumulates.

Now a check. Suppose the gradient were exactly the same at every step, and the momentum factor were nine tenths. After many steps, how many times larger is the velocity than a single gradient? Answer before going on.

Ten times. The velocity becomes one gradient, plus nine tenths of one, plus nine tenths of that, and so on, a sum that approaches one divided by one tenth. A factor of ninety-nine hundredths would give a hundred. Momentum lengthens the stride along a steady path by up to that multiple, while a gradient that keeps reversing builds up almost nothing.

The third adaptation is a separate learning rate for every parameter. Methods such as Adam, published by Diederik Kingma and Jimmy Ba in 2014, track how large each parameter's recent gradients have been and divide its step by that size. Parameters with consistently large gradients take careful steps, and those with small ones take bolder steps. This handles much of the scaling problem of the previous lesson automatically, though rescaling inputs still helps. Large training runs add a schedule on top: a short warm-up with a small learning rate, then a gradual decline. Because minibatch noise never vanishes, the steps must shrink for the weights to settle, which is the condition Robbins and Monro identified.

The usual mistake is to treat the minibatch gradient as an inferior approximation, to be replaced by bigger batches whenever the hardware allows. Bigger batches give smoother steps but fewer of them per pass through the data, and beyond a point they waste computation. Very large batches have also been found to need careful adjustment of the learning rate to train as well. Batch size is a tradeoff, chosen like the learning rate.

You can now explain why the minibatch gradient is unbiased, estimate the saving of stochastic descent, compute the build-up of momentum, and say what adaptive learning rates and schedules add.

## Key ideas

- Stochastic gradient descent steps on the average gradient of a small random minibatch, which is right on average and far cheaper than the full gradient.
- In the four-example case the six possible pairs gave estimates from minus four to minus twenty-four, all pointing the right way and averaging exactly the full gradient of minus fourteen.
- The noise of a minibatch shrinks only with the square root of its size, so modest batches buy most of the accuracy for little cost.
- Momentum with a factor of nine tenths can lengthen a steady step up to tenfold while largely cancelling noise that reverses direction.
- Adaptive methods such as Adam give each parameter its own step size, and learning-rate schedules shrink the steps so that noisy training can settle.

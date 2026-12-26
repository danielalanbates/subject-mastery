# The Problem of Overfitting

In 1953 the young physicist Freeman Dyson travelled to Chicago to show Enrico Fermi a theory whose calculations agreed well with Fermi's own measurements. Fermi was unimpressed. He asked how many adjustable numbers the calculation contained, and when Dyson said four, Fermi recalled a remark of John von Neumann's: with four parameters he could fit an elephant, and with five make it wiggle its trunk. Dyson's group soon gave up the approach, and he told the story in the journal Nature in 2004. Why does a close fit prove so little, and how can anyone tell whether a model has learned a pattern or only memorized its examples?

Every set of measurements mixes two things. The signal is the pattern that will hold for new cases. The noise is everything particular to these cases: measurement error, chance, influences nobody recorded. A model overfits when it fits the noise along with the signal. Its training loss looks wonderful, because the noise is part of the training data, but noise does not repeat, so the part of the model built on it is useless or worse on new data.

Whether a model can fit noise depends on its capacity, roughly how many different patterns its family can express, compared with how much data constrains it. Each example is a constraint; each adjustable parameter is a freedom. When freedoms approach constraints, the model can satisfy every example exactly, whatever the examples say.

Here is the worked case, a made-up class of ten students. In this made-up world, each student's exam score depends on hours of study, about four points per hour, plus noise worth a typical five points either way.

Step one: fit the honest model, a straight line from hours to score, with two parameters, a weight and a bias. Its training error is a typical miss of about four points, because no line can follow the noise.

Step two: add eight meaningless features, say eight digits of each student's phone number, each with its own weight. Now the model has ten parameters and there are ten students: ten equations in ten unknowns, with a solution that fits every training score exactly. Training error drops to zero.

Step three: test both on new students. In a computer simulation of this class, repeated thousands of times, the honest line typically missed new students by about five points. The ten-parameter model typically missed by about twenty, worse than ignoring every feature and guessing the class average, which missed by about twelve.

Step four: read the evidence. The phone digits did not improve the fit to the signal. They gave the model enough freedom to absorb the noise, so their weights encode accidents of these ten students. The sign of overfitting is the gap: training error far below the error on new data.

Now a check. Repeat the experiment with a thousand students instead of ten, keeping the same eight phone-digit features. What happens to the training error and the test error of the ten-parameter model? Answer before going on.

Both stay close to the honest line's, about five points. With a thousand constraints and ten freedoms, the model cannot bend to every student, so the junk weights settle near zero and do little harm. Overfitting is not a property of a model alone. It depends on capacity relative to data.

The opposite failure is underfitting: a family too limited to express the signal, such as a straight line for a pattern that curves. An underfit model misses on training and test data alike. The two failures are traditionally described as a tradeoff. Bias is error from a family that cannot express the truth. Variance is error from a fit that would change a lot if a different sample of examples had been drawn. Raising capacity lowers bias and raises variance, and the best capacity lies between.

There are four standard remedies for overfitting. Gather more data, which adds constraints. Use a smaller family, with fewer parameters. Add a penalty to the loss for large weights, called regularization, so that the model spends its freedom only where the data demand it. Or stop training early, when the error on the validation set of the previous lesson stops falling even though training error still declines. The validation set also guides the choice among these remedies.

One finding complicates the classical tradeoff. Since about 2018, researchers have documented that very large models, such as neural networks with far more parameters than training examples, can fit their training data exactly and still generalize well. A 2019 paper by Mikhail Belkin and colleagues named the pattern double descent: as capacity grows past the point of an exact fit, error on new data can fall again. Why it happens is still debated. The practical rule survives: judge a model by data it has not seen, not by counting its parameters.

The usual mistake is to read low training error as success. The model of step two had the lowest training error possible and was the worst of the three. Training error measures fit; only error on fresh data measures learning.

You can now explain overfitting as fitting noise, tell it from underfitting by comparing training and test error, say why it depends on capacity relative to data, and name the remedies.

## Key ideas

- A model overfits when it fits the noise particular to its training examples, so training error falls while error on new data rises.
- With ten students and ten parameters, a model fitted every training score exactly yet missed new students by about twenty points, against about five for a two-parameter line.
- Overfitting depends on capacity relative to data: with a thousand students the same ten-parameter model did about as well as the line.
- Underfitting comes from a family too limited to express the signal and shows as high error on training and test data alike.
- More data, smaller families, penalties on large weights and early stopping all reduce overfitting, and the validation set guides the choice.

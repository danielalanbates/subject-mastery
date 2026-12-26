# The Future of Higher Mathematics

Pour water on a hillside and it does not head for the lowest point of the valley. At every moment it runs the steepest way down from wherever it is. Which way is that, and how steep? The calculus of this course cannot even pose the question, because the height of a hillside depends on two numbers at once: how far east you stand and how far north. The courses that follow this one start from questions like that.

Multivariable calculus comes first. Its basic object is a function of several variables, such as height as a function of an east coordinate x and a north coordinate y. Its first new idea is the partial derivative: the rate of change when you move in one direction while holding the other coordinate fixed. To find the partial derivative with respect to x, differentiate as usual, treating y as a constant.

Here is the worked case, on a made-up hill. Its height in meters, at a point x kilometers east and y kilometers north of the summit, is nine hundred, minus ten x squared, minus twenty y squared. You stand three kilometers east and two kilometers north of the summit.

Step one: find your height. Ten times three squared is ninety, and twenty times two squared is eighty, so you stand at nine hundred minus one hundred seventy, which is seven hundred thirty meters.

Step two: find the east slope. The partial derivative with respect to x is negative twenty x, which is negative sixty at x equal to three. Walking east, the ground drops sixty meters per kilometer.

Step three: find the north slope. The partial derivative with respect to y is negative forty y, which is negative eighty at y equal to two. Walking north, the ground drops eighty meters per kilometer.

Step four: combine them. For a short walk, the change in height is about the east slope times the distance moved east, plus the north slope times the distance moved north. This is the linear approximation of the applications module, with a tilted plane in place of a tangent line. The climb is steepest when you walk in proportion to the slopes: three parts west for every four parts south. In that direction the slope is the square root of sixty squared plus eighty squared, which is one hundred meters per kilometer. The pair of partial derivatives, taken as an arrow, is called the gradient. It points the steepest way uphill, and its length is that steepest slope. Water runs the opposite way, three parts east to four parts north.

Step five: check. Walk one tenth of a kilometer in the steepest uphill direction, which is six hundredths west and eight hundredths south. The formula gives a new height of about seven hundred thirty-nine point eight meters, a climb of about nine point eight meters, close to the predicted ten.

Notice that the steepest way up does not point at the summit, which lies three parts west to two parts south. On an oval hill, the path of steepest climb curves.

The usual mistake is to add the two slopes and call the steepest slope one hundred forty. That would require walking a kilometer east and a kilometer north, a walk of about one point four one kilometers, not one. Slopes in perpendicular directions combine like the sides of a right triangle.

Your turn. Standing two kilometers due north of the summit, which way is steepest uphill, and how steep is it? Answer before going on.

There x is zero and y is two. The east slope is zero and the north slope is negative eighty. The steepest way up is due south, straight toward the summit, at eighty meters per kilometer.

From there, multivariable calculus goes on to double and triple integrals, which add up quantities over regions and solids. Nineteenth-century theorems associated with George Green, Carl Friedrich Gauss and George Stokes then extend the fundamental theorem of calculus to curves, surfaces and solids.

Linear algebra is the mathematics of step four. A linear rule takes several inputs, multiplies each by a fixed number and adds. With many variables, those numbers form a rectangular array called a matrix, and linear algebra studies what such arrays do: when systems of equations can be solved, and which directions a matrix only stretches. Much of large-scale computing in science and data analysis rests on it.

Differential equations grow in two directions. Systems of equations describe several quantities changing together, such as predators and prey, and linear algebra solves the simplest of them. Partial differential equations involve rates in space and time at once. In 1822 Joseph Fourier published The Analytical Theory of Heat, building solutions to the heat equation out of sines and cosines, much as a Taylor series builds a function out of powers.

Real analysis proves what this course took on trust, such as the completeness of the real numbers and the right to differentiate a power series term by term, and it shows where intuition about graphs fails. In 1872 Karl Weierstrass presented a function that is continuous everywhere yet has a tangent line nowhere.

You can now differentiate, integrate, sum series, model change and measure curves, and you can say what each next course adds.

## Key ideas

- A partial derivative is the rate of change in one direction while the other variables are held fixed.
- On the made-up hill of height nine hundred minus ten x squared minus twenty y squared, the slopes at three east and two north are negative sixty and negative eighty meters per kilometer, and the steepest slope is one hundred.
- The gradient points the steepest way uphill and its length is the steepest slope; perpendicular slopes combine by the Pythagorean theorem, not by adding.
- Linear algebra studies linear rules of many variables, written as matrices, and underlies multivariable calculus and differential equations.
- Partial differential equations such as Fourier's heat equation involve rates in space and time, and real analysis proves the results this course used on trust.

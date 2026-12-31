# Area Between Curves

In 1905 the American economist Max Lorenz proposed a way to draw inequality. Line up every household from poorest to richest. For each fraction of households, counted from the poorest end, mark the fraction of all income those households receive. If income were shared equally, the poorest tenth would get a tenth, the poorest half would get half, and the marks would lie on the straight line y equals x. Real curves sag below that line. The coefficient of inequality that the Italian statistician Corrado Gini introduced in 1912 measures the sag, and it turns out to be built from an area: the area between two curves. How do we compute such an area when neither boundary is the horizontal axis?

The answer reuses the thin strips of the Riemann sums from the last module. Suppose one function, call it the top function, lies above another, the bottom function, for every x from p to q. Cut the region into thin vertical strips. A strip standing at position x reaches from the bottom curve up to the top curve, so its height is the top function minus the bottom function, both evaluated at x. Its width is a small step, d x. The strip is nearly a rectangle, so its area is nearly that height times d x. Add the strips and let them thin, and the sum becomes an integral. The area between the curves is the integral from p to q of the top function minus the bottom function, d x.

Notice what the argument does not need. Neither curve has to lie above the axis. Lift both curves by ten units and every strip keeps the same height, because the ten cancels in the subtraction. Only the gap between the curves matters, never where the axis happens to be.

Here is the worked case: a made-up country whose Lorenz curve is y equals x squared. In that country the poorest half of households receive one half squared, which is one quarter, of all income.

Step one: find where the curves meet. Setting x equal to x squared gives x equal to zero or one.

Step two: decide which curve is on top. At x equal to one half, the line gives one half and the curve gives one quarter, so the line of equality is the top function throughout.

Step three: set up the integral. The area is the integral from zero to one of x minus x squared, d x.

Step four: integrate. An antiderivative is x squared over two, minus x cubed over three. At one that is one half minus one third, which is one sixth. At zero it is zero. The area between the curves is one sixth.

Step five: turn the area into Gini's number. Gini's coefficient divides the area between the curves by the whole area under the line of equality, a triangle of area one half. One sixth divided by one half is one third. As a check, the same area comes from two familiar ones: one half under the line, minus one third under the parabola, leaves one sixth. A coefficient of zero would mean perfect equality. A coefficient near one would mean one household takes almost everything.

The usual mistake comes when the curves cross inside the interval. Take the line y equals x and the curve y equals x cubed, from negative one to one. They meet at negative one, at zero and at one. Between zero and one the line is on top: at one half the line gives one half and the cubic only one eighth. Between negative one and zero the order flips: at negative one half the cubic gives negative one eighth, which sits above negative one half. Integrate x minus x cubed straight across from negative one to one and you get zero, because the right lobe counts as positive and the left lobe as negative, and they cancel. Each lobe in fact has area one quarter, so the true area is one half. The cure is to find every crossing first, split the interval at each one, and on each piece subtract the lower curve from the upper.

The same care handles regions bounded by three or more curves. If the top boundary changes from one curve to another partway across, split at the corner where they meet and add the pieces. Sometimes the left and right boundaries are the easier ones to name, as functions of y. Then slice horizontally: each strip has length right curve minus left curve, and you integrate with respect to y.

Your turn. Find the area between the line y equals four x and the curve y equals x cubed, from x equal to zero to x equal to two, where they meet. Then say what the straight integral of four x minus x cubed from negative two to two would give, and why. Answer before going on.

The line is on top, since at one it gives four and the cubic gives one. An antiderivative of four x minus x cubed is two x squared minus x to the fourth over four. At two that is eight minus four, which is four, so the area is four. From negative two to two the straight integral gives zero, because the left lobe, where the cubic is on top, cancels the right. The true area of both lobes together is eight.

You can now set up the area between any two curves, find where they cross, and keep crossing lobes from cancelling.

## Key ideas

- The area between two curves is the integral of the top function minus the bottom function, because each thin strip has that height and width d x.
- Only the gap between the curves matters, so the formula works wherever the curves sit relative to the axis.
- The limits of integration come from where the curves meet, found by setting the two functions equal.
- For the Lorenz curve y equals x squared, the area between it and the line y equals x is one sixth, and Gini's coefficient is one third.
- When curves cross inside the interval, split at every crossing, or the lobes cancel, as x minus x cubed from negative one to one gives zero instead of one half.

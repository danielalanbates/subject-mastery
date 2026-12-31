# Introduction to Differential Equations

In June 1696 Johann Bernoulli put a challenge to the mathematicians of Europe. A bead slides without friction along a wire from one point to a lower point off to the side. What shape of wire gets it there fastest? Newton and Leibniz were among those who sent solutions. The answer was not a number. It was a curve, the cycloid, the path traced by a point on the rim of a rolling wheel. Bernoulli found it by writing an equation that tied the slope of the curve at each point to the height of that point. What kind of equation has a whole curve as its answer, and how do you check that a proposed curve is the right one?

An equation that involves an unknown function together with one or more of its derivatives is called a differential equation. An algebra equation asks for numbers. A differential equation asks for a function, and a solution is a function that makes the equation true at every point of some interval. Finding an antiderivative of cosine t is the simplest case: it solves y prime equals cosine t. The new feature is that the unknown function may appear on the right side too, so the rate of change depends on the present state. The decay law, from the module on applications of integration, is one such equation.

The order of a differential equation is the order of the highest derivative it contains. The decay law is first order. Newton's second law, which says that force equals mass times acceleration, gives a second order equation whenever the force depends on position, because acceleration is the second derivative of position. Equations with one independent variable, such as time, are ordinary differential equations; those with several, such as time and position along a guitar string, are partial differential equations, for later courses.

Here is the worked case. A weight hangs on a spring. Pull it down and let go, and the spring pulls back with a force proportional to the weight's distance from rest. Call that displacement y, in centimeters, and the time t, in seconds. For a made-up spring and weight, Newton's law becomes this: the second derivative of y equals negative four times y. Does y equal three times cosine of two t solve it?

Step one: differentiate once. By the chain rule, the derivative of three cosine of two t is negative six times sine of two t.

Step two: differentiate again, giving negative twelve times cosine of two t. That is the left side.

Step three: compute the right side. Negative four times y is negative four times three cosine of two t, which is negative twelve cosine of two t.

Step four: compare. The two sides are the same expression, so they agree at every time t, not merely at one. The function is a solution. It describes a weight swinging three centimeters either side of rest, repeating every pi seconds, about three point one four.

Three was not special. Any constant times cosine of two t passes the same test, so does any constant times sine of two t, and so does any sum of the two. A differential equation usually has a whole family of solutions, called its general solution. For equations like this one the family has as many free constants as the order: two here, one for a first order equation.

To pick one member you need facts about the start. An initial value problem is a differential equation together with initial conditions: the value of the unknown function at one starting time, and for a second order equation the value of its derivative there too. Suppose the weight starts three centimeters from rest and is not moving at time zero. Three cosine of two t equals three at time zero, and its derivative, negative six sine of two t, is zero there. For equations as well behaved as these, a theorem guarantees exactly one solution, so passing both tests settles the matter.

The usual mistake is to check only the starting conditions, or the equation at a single moment. Take y equals three minus six t squared. At time zero it equals three, its derivative, negative twelve t, equals zero, and its second derivative is negative twelve, which is negative four times three. Every test passes at time zero. But the second derivative is negative twelve at every time, while negative four times y is negative twelve plus twenty-four t squared. At t equal to one half, the left side is negative twelve and the right side is negative six. This is no solution, only a good imitation near the start. A differential equation is a statement about every instant.

Your turn. Does y equal t squared solve the first order equation t times y prime equals two y? Does y equal t squared plus one? Answer before going on.

For t squared, the derivative is two t, so the left side is t times two t, which is two t squared, and the right side is two times t squared. They match for every t: a solution. For t squared plus one, the left side is still two t squared, but the right side is two t squared plus two, so it is not a solution. Multiplying by a constant does no harm, though: c times t squared works for every c.

You can now say what a differential equation and its order are, test a proposed solution at every instant, and use initial conditions to choose one solution from a family.

## Key ideas

- A differential equation relates an unknown function to its derivatives, and a solution is a function that makes the equation true at every point of an interval.
- The order of a differential equation is its highest derivative; the spring law, the second derivative of y equal to negative four y, is second order.
- Three cosine of two t solves the spring law, because its second derivative, negative twelve cosine of two t, equals negative four times the function at every time.
- A general solution is a family with as many free constants as the order here, and an initial value problem fixes them with conditions at one starting time.
- Passing the tests at one instant is not enough: three minus six t squared matches the spring law at time zero but fails it at t equal to one half.

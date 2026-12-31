# Related Rates and Linear Approximation

A made-up camera drone lifts straight off the ground at a steady six and a half meters per second. You stand fifty meters from the launch point and watch it rise. Is the drone moving away from you at six and a half meters per second? Not at first. As it leaves the ground it moves across your line of sight, and its distance from you hardly changes. High overhead, nearly all of its motion carries it away from you. The general question is this: when two quantities are tied together, how are their rates of change tied together?

Start by naming the quantities. Let h be the drone's height in meters, and let s be its distance from you, also in meters. You, the launch point and the drone form a right triangle with legs fifty and h and longest side s. The Pythagorean theorem ties them together: s squared equals fifty squared plus h squared. Both h and s change with time, t, in seconds, but the equation holds at every instant. A problem of this kind, where one known rate is used to find another through an equation linking the quantities, is called a related rates problem.

Now differentiate both sides with respect to time, as in the lesson on implicit differentiation. The derivative of s squared is two s times the rate of s, by the chain rule, because s depends on time. Fifty squared is a constant, so its derivative is zero. The derivative of h squared is two h times the rate of h. Divide both sides by two s. The result says that the rate of the distance equals h over s, times the rate of the height. In Leibniz's notation, d s over d t equals h over s, times d h over d t.

Here is the worked case, at the moment the drone is one hundred twenty meters up.

Step one: find the distance at that moment. Fifty squared is 2,500 and one hundred twenty squared is 14,400. Their sum is 16,900, whose square root is one hundred thirty. So s is one hundred thirty meters.

Step two: put this instant's values into the rate equation: height one hundred twenty, distance one hundred thirty, climb rate six and a half.

Step three: compute. One hundred twenty over one hundred thirty is twelve thirteenths, and twelve thirteenths of six and a half is six. The distance is growing at six meters per second.

Step four: check with the triangle itself. One second later the drone is one hundred twenty-six and a half meters up, and the Pythagorean theorem puts it about one hundred thirty-six point zero two meters away. It gained just over six meters in one second, as predicted.

The factor h over s explains the opening. At launch, h is zero, so the distance is not growing at all. As the drone climbs, h over s creeps toward one, and the distance grows almost as fast as the drone rises. Every related rates problem runs in this order: name the changing quantities, write an equation that holds at every instant, differentiate it with respect to time, and only then put in the numbers for the moment you care about.

That last order is where the usual mistake lives. A student who writes one hundred twenty in place of h before differentiating has turned the height into a constant. Its derivative is then zero, and the equation claims the distance is not changing, which is false. Values for a single instant go in after the derivative is taken, never before.

Step four held a second idea. A rate tells you roughly how much a quantity will change over a short time: six meters per second, for one second, predicts six more meters. This is linear approximation. Near any point, a smooth curve stays close to its tangent line, so the line can stand in for the curve over a short stretch. If y is f of x, a small change in x, called d x, produces a change in y of about f prime of x times d x. Leibniz called these small changes differentials, and the rule that d y equals f prime of x times d x is the tangent line written as a statement about changes.

The approximation is not exact. The true distance after one second was about one hundred thirty-six point zero two, not one hundred thirty-six. The gap comes from the curve bending away from its tangent line, and it shrinks much faster than the step does.

Your turn. Use the same rate to predict the distance two seconds after the one hundred twenty meter moment, when the drone is one hundred thirty-three meters up. Then say roughly how the error compares with the error for one second. Answer before going on.

The prediction is one hundred thirty, plus six times two, or one hundred forty-two meters. The Pythagorean theorem gives about one hundred forty-two point zero nine. The error is about nine hundredths of a meter, close to four times the error for one second, which was about two hundredths. Doubling the step roughly quadrupled the error, the mark of an error that grows like the square of the step. Halving a step makes a linear estimate about four times better.

You can now turn an equation linking two quantities into an equation linking their rates, and use a derivative to estimate a nearby value while knowing how its error behaves.

## Key ideas

- In a related rates problem, an equation linking the quantities is differentiated with respect to time, giving an equation linking their rates.
- For a drone climbing at six and a half meters per second, seen from fifty meters away, the distance grows at h over s times the climb rate, which is six meters per second at a height of one hundred twenty meters.
- Values for a single instant are substituted only after differentiating, because substituting first turns a changing quantity into a constant with derivative zero.
- Linear approximation replaces a curve by its tangent line near a point, so a small change d x produces a change in y of about f prime of x times d x.
- The error of a linear approximation grows roughly like the square of the step, so doubling the step roughly quadruples the error.

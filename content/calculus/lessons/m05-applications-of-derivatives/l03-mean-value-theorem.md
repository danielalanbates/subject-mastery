# The Mean Value Theorem

On some roads in Britain and elsewhere, average speed cameras photograph each car at two points a known distance apart and divide that distance by the time between the photographs. Take made-up numbers: the cameras stand eight kilometers apart on a road limited to eighty kilometers per hour, and a car takes five minutes between them. Eight kilometers in one twelfth of an hour is ninety-six kilometers per hour. Yet the ticket is fair, because at some instant the car must have been doing exactly ninety-six. The mean value theorem guarantees it, by linking an average rate over an interval to the derivative at a single point.

Here is the theorem in words. Let f be continuous on the closed interval from p to q, and let it have a derivative at every point strictly between them. Then there is at least one point c strictly between p and q where f prime of c equals the average rate of change, which is f of q minus f of p, all over q minus p. As a graph: draw the secant line joining the two ends of the curve. Somewhere in between, the tangent line runs exactly parallel to it.

Why must such a point exist? Start with the special case where the function has the same value at both ends. The extreme value theorem from the last lesson gives the function an absolute maximum and an absolute minimum on the closed interval. If both occur at the endpoints, then the largest and smallest values are equal, so the function is constant and its derivative is zero everywhere. Otherwise at least one extreme lies strictly inside, and Fermat's theorem says the derivative is zero there. Either way, some point has a level tangent. This special case is Rolle's theorem, after Michel Rolle, who published a version for polynomials in 1691.

The general case follows by tilting. Subtract the secant line from the function. The difference is zero at both ends, so Rolle's theorem gives a point where its derivative is zero. At that point the slope of the function equals the slope of the secant line. Tilting the picture until the secant line is level turns the general theorem into Rolle's.

The car meets the conditions: its position changes continuously, and it has a velocity at every instant.

Here is the worked case: the square root of x on the interval from zero to four.

Step one: check the conditions. The square root is continuous from zero to four. Its derivative, one over two times the square root of x, exists at every point strictly between. At zero the graph has a vertical tangent and no derivative, but the theorem asks nothing at the endpoints.

Step two: find the average rate. The function rises from zero to two while x runs from zero to four, so the average rate is two over four, which is one half.

Step three: set the derivative equal to that average. One over two times the square root of c equals one half, so the square root of c is one, and c is one.

Step four: check. One lies between zero and four. The tangent line at the point one comma one has slope one half, the same as the secant line from the origin to the point four comma two. The tangent runs parallel to the secant, half a unit above it.

The theorem's real power lies in two consequences that sound obvious but need it. First, if a function's derivative is zero at every point of an interval, the function is constant there. Pick any two inputs. The theorem gives a point between them where the average rate equals the derivative, which is zero, so the two values are equal. It follows that two functions with the same derivative differ only by a constant, which is why every antiderivative in the next module carries a plus c. Second, if the derivative is positive throughout an interval, the function is increasing there, since every average rate equals some derivative value and so is positive. The next lesson reads graph shape from exactly this fact.

The usual mistake is to apply the theorem where its conditions fail. The absolute value of x has the value one at both negative one and one, yet its derivative is never zero: it is negative one on the left, one on the right, and missing at the corner. The theorem says nothing there, because a derivative is missing at zero. A second slip is to expect it to say where the point is, or that there is only one. Over one full cycle of the sine curve, from zero to two pi, the average rate is zero, and the tangent is level at two points, pi over two and three pi over two.

Your turn. For x cubed on the interval from zero to three, find the point the theorem promises. Answer before going on.

The function rises from zero to twenty-seven over an interval of length three, so the average rate is nine. The derivative is three x squared. Setting three c squared equal to nine gives c squared equal to three, so c is the square root of three, about one point seven three. The negative square root lies outside the interval and is discarded.

You can now state the mean value theorem, explain why it holds, and use it to show that a zero derivative means a constant function.

## Key ideas

- If f is continuous on the closed interval from p to q and differentiable between, some point c strictly between has f prime of c equal to f of q minus f of p, over q minus p.
- Rolle's theorem, the case of equal end values, follows from the extreme value theorem and Fermat's theorem, and tilting by the secant line gives the general case.
- For the square root of x from zero to four, the average rate is one half and the promised point is c equal to one.
- A function whose derivative is zero throughout an interval is constant there, so two functions with the same derivative differ by a constant.
- The theorem fails without its conditions: the absolute value of x has equal values at negative one and one but no level tangent.

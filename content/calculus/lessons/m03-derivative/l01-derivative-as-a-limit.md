# The Derivative as a Limit

On 16 August 2009 in Berlin, Usain Bolt ran one hundred meters in nine point five eight seconds, an average of about ten point four meters per second. Timing of each ten-meter stretch showed that for part of the race he was moving at more than twelve meters per second. Neither figure is his speed at one instant. Each is a distance divided by a time, over some stretch of track. This lesson turns that kind of average into an exact rate at a single instant, and gives the result its name: the derivative.

Start with any function f and a point c. The average rate of change of f from c to a second input, a distance h away, is the change in output divided by the change in input. The change in input is h. The change in output is f of the quantity c plus h, minus f of c. Their ratio is called the difference quotient. On a graph it is the slope of the secant line through the two points. In the sprint it is the average speed over one stretch.

Shrinking the stretch is the natural next move. The derivative of f at c is the limit, as h approaches zero, of the difference quotient. Put plainly, it is the number that the average rates of change approach as the interval closes up onto the single point c. It is written f prime of c. When the limit exists, f is called differentiable at c, and the derivative is the slope of the tangent line there, the line the secants settle onto.

Why a limit, and not simply h equal to zero? Because at h equal to zero the difference quotient is zero over zero, which says nothing. A limit asks what the quotients approach while h stays nonzero, which is exactly what the earlier lessons on limits built. The first module found a tangent slope by tabulating secants. The definition makes that method official, and algebra lets us finish it exactly.

Here is the worked case. Let f of x be one over x, the reciprocal, and find its derivative at x equal to two.

Step one: write the two outputs. At two the output is one half. At two plus h it is one over the quantity two plus h.

Step two: subtract. Over the common denominator two times the quantity two plus h, the top becomes two, minus the quantity two plus h, which is negative h. So the change in output is negative h, over two times the quantity two plus h.

Step three: divide by h. Because h is not zero, it cancels, and the difference quotient becomes negative one, over the quantity four plus two h.

Step four: take the limit. As h approaches zero, four plus two h approaches four, so the quotient approaches negative one quarter. The derivative of one over x at two is negative one quarter.

Step five: check with numbers. With h equal to one tenth, the difference quotient is about negative zero point two three eight. With h equal to negative one tenth, it is about negative zero point two six three. Secants from the right and from the left close in on negative zero point two five from both sides, as the algebra predicts.

What does negative one quarter mean? Near x equal to two, the reciprocal is falling, at a rate of a quarter of a unit of output per unit of input. The graph there descends gently, along a tangent line of slope negative one quarter.

The notation has two parents. Isaac Newton worked out his method of fluxions in the mid 1660s, marking a rate of change with a dot over the letter, but he published it only decades later. Gottfried Wilhelm Leibniz published first, in a short paper of 1684 called Nova Methodus, the new method, and wrote the derivative of y with respect to x as d y over d x, a ratio of tiny differences. Their dispute over priority was bitter. Historians credit both as independent inventors. Leibniz's notation keeps the definition in view: a change in y over a change in x, in the limit.

The usual mistake is to treat the derivative as the difference quotient with a very small h. A small h gives an approximation, like the stretch averages in Bolt's race. The derivative is the limit, an exact number, and the algebra above found it without ever choosing a size for h. A related mistake is to put h equal to zero before simplifying, get zero over zero, and conclude that there is no derivative. Zero over zero is a signal to simplify, as in the lesson on limit laws, not an answer.

Your turn. Using the same steps, find the derivative of one over x at x equal to one. Answer before going on.

The outputs are one, and one over the quantity one plus h. Their difference is negative h, over the quantity one plus h. Dividing by h leaves negative one, over the quantity one plus h, which approaches negative one. So the slope at one is negative one, four times as steep as at two. The reciprocal curve flattens as x grows, and the derivative says by exactly how much.

You can now define the derivative at a point as the limit of average rates of change, compute it from the definition for a simple function, and say what the number means as a slope and as a rate.

## Key ideas

- The average rate of change of f from c to c plus h is the difference quotient, f of the quantity c plus h, minus f of c, all over h, which is the slope of a secant line.
- The derivative f prime of c is the limit of that difference quotient as h approaches zero, and it is the slope of the tangent line at c.
- For one over x at two, the difference quotient simplifies to negative one over the quantity four plus two h, so the derivative there is negative one quarter.
- A small h only approximates the derivative; the derivative is the exact limit, and zero over zero at h equal to zero is a signal to simplify.
- Newton wrote rates with a dot in his method of fluxions, Leibniz published d y over d x in 1684, and both are credited as independent inventors.

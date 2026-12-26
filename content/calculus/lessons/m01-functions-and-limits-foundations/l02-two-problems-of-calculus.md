# The Two Problems of Calculus

In the third century BC, Archimedes found the exact area of a region with a curved edge. Cut a parabola with a straight line, and the piece between the line and the curve has exactly four thirds the area of a certain triangle drawn inside it. He filled the region with smaller and smaller triangles and showed that their total closed in on that value. That idea of closing in became the engine of calculus, which grew from two problems. This lesson sets out both, and the single idea that solves them.

The first is the tangent problem: how steep is a curve at one point? For a straight line, steepness is the slope, the change in height divided by the change in horizontal position, and it is the same everywhere. A curve's steepness changes from place to place. The tangent line at a point is the straight line that runs in the curve's direction there, and its slope is the curve's slope at that point. The difficulty is that a slope needs two points, and the tangent is pinned down by one.

The way around it is to use two points anyway and bring them together. A secant line is a straight line through two points of a curve. Take the curve y equals x squared, at the point where x is three and the height is nine. Here is the worked case.

Step one: choose a second point, at x equals four, height sixteen. The secant's slope is the change in height, seven, over the change in horizontal position, one. That is seven.

Step two: move the second point to x equals three point one. Its height is nine point six one. The change in height is zero point six one, the change in position is zero point one, and the slope is six point one.

Step three: move to x equals three point zero one. The height is nine point zero six zero one, and the slope is six point zero one.

Step four: read the pattern. The slopes are seven, six point one and six point zero one. Each is more than six by exactly the gap between the two points. As that gap shrinks toward zero, the secant slopes close in on six. So the tangent slope at x equals three is six. Algebra confirms it: for a gap of any size h, the secant slope works out to six plus h.

The second is the area problem: how much area lies under a curve? Under a curve the height keeps changing, so width times height will not do. Take the region under y equals x squared from x equals zero to x equals two. Cut it into strips and cover each one with a rectangle as tall as the curve at the strip's right edge. With two strips of width one, the heights are one and four, so the rectangles total five. That overestimates, since each rectangle pokes above the curve. Using left edges instead gives heights zero and one, a total of one, an underestimate. With four strips of width one half, the two totals become three and three quarters, and one and three quarters. With one hundred strips they are about two point seven one and two point six three. The over and under estimates close in on one number, eight thirds, about two point six seven.

Look at what the two solutions share. A slope from a single point is zero over zero, and an area made of strips of zero width is an endless sum of zeros. So both are solved by a sequence of honest approximations, asking what number the approximations approach. That number is called a limit, and making the idea precise is the business of the next several lessons. The tangent problem leads to the derivative, and the area problem leads to the integral.

The usual mistake is to think a tangent line touches a curve at only one point and never crosses it. That is true for circles, but not in general. The tangent to y equals x cubed at the origin is the horizontal axis, and the curve passes straight through it, from below to above. What makes a line tangent is that it is the limit of secants, not how many times it meets the curve.

Your turn. The secant from x equals three to x equals four had slope seven. What is the slope of the secant from three to three and a half? Answer before going on.

At three and a half the height is twelve point two five. The change in height is three point two five and the change in position is one half, so the slope is six point five. It lies between seven and six, as six plus h predicts for a gap of one half.

The two problems, one about steepness and one about accumulation, long looked unrelated. In the 1660s and 1670s, Isaac Newton in England and the German Gottfried Wilhelm Leibniz independently found that they are inverse to each other, a result now called the fundamental theorem of calculus. Newton wrote rates of change with a dot over the letter. Leibniz introduced d y over d x for the derivative and an elongated letter s, for sum, as the integral sign, and his notation is the one most used today. Their priority dispute was bitter, and a Royal Society report of 1712, largely drafted by Newton himself, found in his favor. Historians credit both. You can now state both problems and estimate a slope or an area by closing in on it.

## Key ideas

- The tangent problem asks for the slope of a curve at one point, and secant lines through a second point that slides toward the first close in on it.
- For y equals x squared at x equals three, the secant to a point a gap h away has slope six plus h, so the tangent slope is six.
- The area problem asks for the area under a curve, and rectangle sums that overestimate and underestimate it close in on the true value, eight thirds under y equals x squared from zero to two.
- A tangent line can cross its curve, as the horizontal axis crosses y equals x cubed at the origin, because a tangent is defined as a limit of secants.
- Newton and Leibniz independently showed the two problems are inverse to each other; Newton wrote rates with dots, and Leibniz introduced d y over d x and the integral sign.

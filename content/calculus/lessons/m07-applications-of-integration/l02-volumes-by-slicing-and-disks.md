# Volumes by Slicing and Disks

In 1613, the year of his second marriage, Johannes Kepler bought wine and watched the merchant gauge each barrel by pushing one rod diagonally through the filling hole to the far edge of the bottom, then reading the volume off the rod. Kepler doubted that one length could measure barrels of every shape, and the doubt became a book of 1615 on the volumes of wine barrels. In it he treated solids as made of countless thin pieces. How do we find the volume of a solid whose cross sections keep changing?

The answer is to slice. Lay the solid along an axis and cut it straight across at every position x, from p to q. Give the area of the cut face at position x the name S of x. A slice of small thickness d x is nearly a flat slab, so its volume is nearly S of x times d x, area times thickness. Add the slabs and let them thin, and the volume becomes the integral from p to q of S of x, d x.

The formula also explains the principle Bonaventura Cavalieri stated in 1635: solids whose slices have equal areas at every height have equal volumes, because equal integrands give equal integrals.

Solids of revolution make S of x easy to name. Take a region under a curve y equals f of x and spin it a full turn around the horizontal axis. Every straight cut across the solid is a flat circular disk, and its radius is the height of the curve, f of x. The area of the disk is pi times the radius squared. So the volume is the integral from p to q of pi times the square of f of x, d x. This is the disk method.

Here is the worked case: the volume of a ball of radius three.

Step one: describe the solid as a spin. The top half of the circle of radius three centered at the origin is the curve y equals the square root of the quantity nine minus x squared. Spinning that half disk around the horizontal axis sweeps out the whole ball.

Step two: name the radius of each slice. At position x the disk has radius equal to the height of the semicircle, the square root of the quantity nine minus x squared.

Step three: square it. The area of the slice is pi times the quantity nine minus x squared. The square root disappears, which is why the disk method is kind to circles.

Step four: integrate from negative three to three. An antiderivative of nine minus x squared is nine x minus x cubed over three. At three that is twenty-seven minus nine, which is eighteen. At negative three it is negative eighteen. The difference is thirty-six, so the volume is thirty-six pi.

Step five: check. The familiar formula, four thirds pi times the radius cubed, gives four thirds of twenty-seven, which is thirty-six, times pi. Archimedes found a sharper fact. A cylinder just enclosing this ball has radius three and height six, so volume pi times nine times six, which is fifty-four pi. Thirty-six over fifty-four is two thirds. Archimedes proved this ratio by geometry alone.

Now spin a region that does not touch the axis. Take the region between the line y equals two x and the curve y equals x squared, from zero to two, where they meet. Spun around the horizontal axis, it gives a solid with a hollow core, and each cut is a washer, a disk with a round hole. The outer radius is two x, from the line, and the inner radius is x squared, from the curve. A washer is a big disk minus a small one, so its area is pi times the quantity outer radius squared minus inner radius squared. Here that is pi times the quantity four x squared minus x to the fourth. Its antiderivative is four x cubed over three, minus x to the fifth over five. At two that is thirty-two thirds minus thirty-two fifths, which is sixty-four fifteenths. The volume is sixty-four fifteenths of pi, about thirteen point four.

The usual mistake is to subtract the radii before squaring, using pi times the square of the quantity outer minus inner. Test it at x equal to one, where the outer radius is two and the inner is one. The true washer has area pi times four minus one, which is three pi. The wrong formula gives pi times one squared, just pi. Over the whole solid the wrong formula gives sixteen fifteenths of pi, a quarter of the true volume. Areas subtract; radii do not.

Your turn. Spin the region under the line y equals x, from zero to three, around the horizontal axis. What solid is it, and what is its volume by disks? Answer before going on.

It is a cone with its point at the origin, radius three and height three. Each disk has radius x and area pi x squared. An antiderivative of x squared is x cubed over three, which at three is nine, so the volume is nine pi. The cone formula, one third pi times radius squared times height, gives one third of pi times nine times three, also nine pi. So the one third in the cone formula is the one third in the antiderivative of x squared.

You can now find a volume by slicing, use disks for a solid of revolution, and use washers when the solid is hollow.

## Key ideas

- The volume of a solid is the integral of its cross-sectional area, since each thin slice is nearly face area times thickness.
- Spinning the region under y equals f of x around the horizontal axis gives disks of radius f of x, so the volume is the integral of pi times the square of f of x.
- Disks of area pi times the quantity nine minus x squared, from negative three to three, give a ball of volume thirty-six pi, two thirds of its enclosing cylinder.
- A washer has area pi times the quantity outer radius squared minus inner radius squared, never pi times the square of the difference.
- The disk method explains the one third in the volume of a cone, since the antiderivative of x squared is x cubed over three.

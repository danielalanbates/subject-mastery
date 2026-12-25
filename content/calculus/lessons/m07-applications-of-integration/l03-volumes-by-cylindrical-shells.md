# Volumes by Cylindrical Shells

Drill a straight hole through the center of a ball, wide enough that the ring left behind stands six centimeters tall. On a grapefruit the ring is chunky. On a ball the size of the Earth the hole must be so wide that the ring is a thin band, like a wedding ring. Which ring holds more material? Neither. Every such ring has the same volume, thirty-six pi cubic centimeters, about one hundred thirteen. The tool that solves this napkin ring puzzle, and explains why the ball's size drops out, is the shell method.

The ring is a solid of revolution about the drill's axis, which we take to be vertical. Washers would cut straight across that axis, so every radius must be written in terms of height. For a region given as y in terms of x, that means solving for x, which is often hard. Shells slice the other way, parallel to the axis, and keep x.

Take a thin vertical strip of the region, standing at distance x from the axis, with height h of x and width d x. Spin the strip around the axis. It sweeps out a thin-walled tube, a cylindrical shell, like a cardboard tube with both ends open. Cut the tube down one side and unroll it into a thin slab. The slab's length is the distance around the tube, two pi x. Its height is h of x and its thickness is d x. So the shell's volume is nearly two pi times x times h of x times d x: two pi, times radius, times height, times thickness. Add the shells from the inner edge p to the outer edge q, and the volume is the integral from p to q of two pi x times h of x, d x.

Here is the worked case: a ball of radius five with a hole of radius four.

Step one: describe the cross section. Slice the ball vertically through the drill's axis. The outline is a circle of radius five. A point at distance x from the axis has the ball's surface at a height of the square root of the quantity twenty-five minus x squared above the center, and the same distance below.

Step two: check the height of the ring. At the wall of the hole, where x is four, that height is the square root of twenty-five minus sixteen, which is three. Three above and three below make six.

Step three: set up the shells. The material lies between x equal to four, the hole's wall, and x equal to five, the ball's surface. A shell at distance x has height twice the square root of the quantity twenty-five minus x squared. Its volume is two pi x times that height, times d x. So the volume of the ring is the integral from four to five of four pi x times the square root of the quantity twenty-five minus x squared, d x.

Step four: substitute. Let u be twenty-five minus x squared. Then d u is negative two x, d x, so x times d x is negative one half of d u. When x is four, u is nine. When x is five, u is zero. The minus sign flips the limits, and the integral becomes two pi times the integral from zero to nine of the square root of u, d u.

Step five: integrate. An antiderivative of the square root of u is two thirds of u to the three halves. Nine to the three halves is twenty-seven, so two thirds of it is eighteen. Two pi times eighteen is thirty-six pi.

Now see why the size drops out. Whatever the ball, the ring is six tall, so at the hole's wall the height above center is three. By Pythagoras, the ball's radius squared minus the hole's radius squared is always three squared, nine. So u always runs from zero to nine, and the integral is always thirty-six pi. A hole of zero width leaves a whole ball of radius three, and the last lesson found that ball's volume by disks: thirty-six pi.

The usual mistake is to take x as the radius out of habit. The radius of a shell is the distance from the strip to the axis of spin. If the axis is the vertical line x equals three, a strip at x equal to one sweeps a shell of radius two, not one. A second slip is to count only the half of the strip above the center.

Your turn. Spin the region under the line y equals x, from zero to two, around the vertical axis. Find its volume by shells, then check it with the formulas for a cylinder and a cone. Answer before going on.

A strip at distance x has height x, so each shell contributes two pi x times x, d x. An antiderivative of two pi x squared is two pi x cubed over three, which at two is sixteen pi over three. For the check, notice the solid is a cylinder of radius two and height two, volume eight pi, with a cone scooped out of its top, point down at the center, of the same radius and height. The cone's volume is one third of eight pi. Eight pi minus eight thirds of pi is sixteen thirds of pi, in agreement.

You can now set up a shell integral, choose its radius and height correctly, and pick shells when washers would force you to solve for x.

## Key ideas

- A thin strip at distance x from the axis sweeps a cylindrical shell whose volume is nearly two pi times radius times height times thickness.
- The shell method gives volume as the integral of two pi x times h of x, d x, slicing parallel to the axis of spin.
- A ball of radius five with a hole of radius four leaves a ring six tall, of volume thirty-six pi.
- Any ring six tall has volume thirty-six pi, because the ball's radius squared minus the hole's radius squared is always nine.
- The radius of a shell is the distance to the axis of spin, which equals x only when that axis is the line x equals zero.

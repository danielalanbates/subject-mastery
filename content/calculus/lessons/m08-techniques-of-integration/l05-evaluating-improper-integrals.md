# Evaluating Improper Integrals

In the 1640s Evangelista Torricelli, Galileo's assistant in his last months, described a solid that troubled the mathematicians of his day. Take the curve y equals one over x, from x equal to one outward without end, and spin it around the horizontal axis. The result looks like a trumpet: a mouth of radius one, narrowing forever and never closing. It is infinitely long, yet Torricelli showed that its volume is finite. The solid is now called Torricelli's trumpet, or Gabriel's horn. How can a region that never ends hold a finite amount, and how can we tell when it does?

An integral over an interval that never ends is called improper. The ordinary definition fails, because infinity is not a number to put into an antiderivative. The fix is a limit. Integrate up to a finite cutoff, call it b, where the ordinary rules work. Then ask what happens as b grows without bound. If the values settle on a finite number, the improper integral converges to that number. If they grow without bound, or never settle, it diverges.

Here is the worked case: the volume of Torricelli's trumpet.

Step one: cut it off. Take the part of the trumpet from x equal to one to x equal to b.

Step two: slice it into disks, as in the last module. At position x the radius is one over x, so the disk's area is pi times one over x squared.

Step three: integrate to the cutoff. An antiderivative of one over x squared is negative one over x. From one to b that gives negative one over b, minus negative one, which is one minus one over b. So the volume up to b is pi times the quantity one minus one over b.

Step four: let b grow. One over b shrinks to zero, so the volume approaches pi. With b at one thousand, the volume is already within about three thousandths of pi.

Step five: check another way. The stretch from one to two contributes pi times one half. The stretch from two to four contributes pi times one quarter, the stretch from four to eight one eighth, each doubling adding half as much as the last. Those halves add up to one, so the total is pi.

Now the surface. A thin band of the trumpet's surface, between x and x plus d x, has area at least its circumference times its width: two pi times one over x, times d x. So the surface area is at least two pi times the integral from one to b of one over x, d x, which is two pi times the natural logarithm of b. The logarithm grows without bound. At b equal to one thousand that lower bound is already about forty-three, and it never stops climbing. The doubling check shows why: for one over x, each doubling stretch adds the same amount, the natural logarithm of two, forever. So the trumpet has finite volume and infinite surface. It could hold pi cubic units of paint, yet coating its outside with paint of any fixed thickness would take an endless supply.

The two integrands show the general rule. The integral from one to infinity of one over x to the power p converges when p is greater than one and diverges when p is one or less. A curve must fall off faster than one over x for the area under it to stay finite.

The second kind of improper integral has a finite interval but an integrand that blows up. Take the integral from zero to eight of one over the cube root of x. It shoots to infinity at zero. Cut off at a small positive number s, integrate from s to eight, and let s shrink to zero. An antiderivative of x to the negative one third is three halves times x to the two thirds. At eight, x to the two thirds is four, giving six. At s the value shrinks to zero. So the integral converges to six. Near zero the rule flips: one over x to the power p, from zero to one, converges when p is less than one.

The usual mistake is to integrate straight across a blow-up in the middle of the interval. Take the integral from negative one to one of one over x squared. The antiderivative negative one over x gives negative one at one, minus positive one at negative one, which is negative two. A positive function cannot enclose a negative area, so something is wrong. The fundamental theorem needs the integrand to be continuous on the whole interval, and one over x squared blows up at zero. Split at zero. The piece from s to one is one over s, minus one, which grows without bound as s shrinks toward zero. The integral diverges.

Your turn. Does the integral from one to infinity of one over the square root of x converge? Answer before going on.

It diverges. An antiderivative is two times the square root of x, so the integral up to b is two times the square root of b, minus two. At b equal to ten thousand that is already one hundred ninety-eight. The power is one half, which is not greater than one. Yet the same function from zero to one converges, to two, because near zero a power less than one is exactly what is needed.

You can now evaluate an improper integral as a limit, decide whether it converges, and spot a hidden blow-up inside an interval.

## Key ideas

- An improper integral is defined as a limit of ordinary integrals, with a cutoff that moves out to infinity or in toward a blow-up.
- The integral from one to infinity of one over x to the power p converges when p is greater than one and diverges otherwise.
- Torricelli's trumpet, made by spinning y equals one over x from one outward, has volume exactly pi but infinite surface area.
- The integral from zero to eight of one over the cube root of x converges to six, though the integrand blows up at zero.
- Integrating one over x squared straight across zero gives the impossible value negative two; the integral must be split, and it diverges.

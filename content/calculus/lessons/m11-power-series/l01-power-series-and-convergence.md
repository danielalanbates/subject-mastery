# Power Series and Convergence

The function one over the quantity four plus x squared has no trouble anywhere on the number line. Its denominator is never zero. Yet the endless sum that represents it, one quarter, minus x squared over sixteen, plus x to the fourth over sixty-four, and so on, matches it only while x stays between negative two and two. At x equal to three the terms grow without bound, though the function's value there is just one thirteenth. Why should a sum of powers give up where the function itself is perfectly calm?

First, the object. A power series is an endless sum of constants times powers of the quantity x minus c, where c is a fixed number called the center. The sum above has center zero. It is a geometric series, with first term one quarter and ratio negative x squared over four. For each x you choose, a power series becomes an ordinary series of numbers, which converges or diverges. The question is: for which x does it converge?

At the center the answer is always yes, because every term after the first is zero. Away from the center, here is the key fact, with its reason. Suppose the series converges at some point at distance d from the center. Its terms there shrink to zero, so they all stay below some fixed size. Now take any x closer to the center. Each term at x equals the matching term at the far point times the ratio of the two distances, raised to the power n, and that ratio is less than one. So the terms at x are smaller than those of a convergent geometric series, and the series converges there absolutely. Convergence at one distance forces convergence at every smaller distance. Turned around, divergence at one distance forces divergence at every larger distance.

So the points of convergence form an interval centered at c. Its half-width is called the radius of convergence: inside it the series converges absolutely, outside it diverges. The radius can be zero, a positive number, or infinite. The set of all x where the series converges, with whichever endpoints belong, is called the interval of convergence.

Here is the worked case: the series whose n-th term is the quantity x minus two, to the power n, divided by n times three to the n, with n starting at one.

Step one: name the center. The powers are of x minus two, so the center is two.

Step two: apply the ratio test. Divide the next term by the current one and take the absolute value. The powers of x minus two leave one factor of x minus two. The powers of three leave one third. The factors n and n plus one leave n over n plus one.

Step three: take the limit. As n grows, n over n plus one approaches one, so the ratio approaches the absolute value of x minus two, divided by three. That is less than one when x lies within three of the center. The radius of convergence is three, and the series surely converges between negative one and five.

Step four: test the right endpoint, five. There x minus two is three, the powers of three cancel, and the series becomes one over n, the harmonic series, which diverges.

Step five: test the left endpoint, negative one. There x minus two is negative three, so the series becomes negative one to the n, over n. Its terms alternate in sign and shrink to zero, so it converges by the alternating series test.

Step six: state the result. The interval of convergence runs from negative one to five, including negative one and excluding five. As a check, at x equal to two and a half the terms are one over n times six to the n, smaller than a geometric series with ratio one sixth.

The usual mistake is to stop after step three and report the open interval. The reason the endpoints need more work is the ratio test's blind spot: at an endpoint the limit of the ratio is exactly one, the case in which the test says nothing. Each endpoint needs its own test, and as here, the two can come out differently.

Your turn. What is the radius of convergence of the series whose n-th term is n factorial times x to the n? Answer before going on.

The ratio of neighbors is n plus one, times the absolute value of x. For any x other than zero that grows without bound, so the radius is zero. The opposite extreme is x to the n over n factorial. Its ratio is the absolute value of x over n plus one, which approaches zero for every x, just as ten over n plus one did in the lesson on the ratio test. Its radius is infinite.

Now the opening puzzle. The series for one over the quantity four plus x squared has radius two, and nothing on the real line explains it. The explanation lies off the line. Among the complex numbers, four plus x squared is zero when x is two times the imaginary number i, the square root of negative one, and that point is exactly two from the center. A theorem of complex analysis says that the radius of a function's power series reaches exactly to the nearest point, real or complex, where the function breaks down.

You can now find the center, radius and interval of convergence of a power series, and explain why convergence always fills an interval around the center.

## Key ideas

- A power series is an endless sum of constants times powers of the quantity x minus c, and its center c is always a point of convergence.
- If a power series converges at some distance from its center, it converges absolutely at every smaller distance, so its points of convergence form an interval centered at c.
- The ratio test gives the radius of convergence, which can be zero, a positive number or infinite.
- Each endpoint must be tested separately because the ratio test's limit there is exactly one; for x minus two, to the n, over n times three to the n, the interval runs from negative one, included, to five, excluded.
- The series for one over the quantity four plus x squared has radius two because the function breaks down at the complex number two i, which lies two from the center.

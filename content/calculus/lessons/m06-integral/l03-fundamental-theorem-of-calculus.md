# The Fundamental Theorem of Calculus

What is the area under one arch of the sine curve, from zero to pi? Rectangles can only creep toward it. Four rectangles with midpoint heights give about two point zero five, and more rectangles give numbers ever closer to two. The exact answer is two, and it takes one line to prove. The reason is the fundamental theorem of calculus, which says that the area problem and the tangent problem from the start of this course are one problem, run in opposite directions. The theorem has two parts, one for each direction.

Part one is about accumulating area. Fix a lower limit p, and let the upper limit be a moving number x. Define the area function as the integral from p to x of f of t, d t. It is the signed area collected so far, from p up to x. The variable inside is renamed t so that x can stand for the moving edge. How fast does this area grow as x moves right? Push x forward by a small amount h. The extra area is a thin sliver, nearly a rectangle with height f of x and width h. So the change in area, divided by h, is close to f of x, and for a continuous function it becomes exactly f of x in the limit. The derivative of the area function is f itself. The rate at which area piles up equals the height of the curve at the moving edge.

That has a striking consequence: every continuous function has an antiderivative, namely its own area function, even when no formula for it can be written down.

Part two turns this into a way to compute. If F is any antiderivative of f on the interval from p to q, then the integral from p to q of f of x, d x, equals F of q minus F of p. Here is why. By part one, the area function is an antiderivative of f. By the mean value theorem, any two antiderivatives differ by a constant, so F equals the area function plus some constant c. The area function is zero at p, where no width has been covered. So F of q minus F of p is the area up to q, plus c, minus c. The constant cancels, and what is left is the integral. The car of the last lesson, whose braking distance came out as a change of position, was this theorem at work.

Here is the worked case: the integral from zero to pi of the sine of x, d x.

Step one: find an antiderivative. The derivative of the cosine is the negative of the sine, so the derivative of the negative cosine is the sine. Take F of x to be the negative cosine of x.

Step two: evaluate at the upper limit. The cosine of pi is negative one, so F of pi is positive one.

Step three: evaluate at the lower limit. The cosine of zero is one, so F of zero is negative one.

Step four: subtract. One minus negative one is two. The area under one arch of the sine curve is exactly two.

Step five: check against the rectangles. The midpoint estimate of about two point zero five is within a few hundredths, and it shrinks toward two as the rectangles thin.

The theorem has a history as tangled as any in mathematics. Isaac Barrow, who held a Cambridge professorship before Newton, published a geometric version in 1670, and James Gregory found one too. But Isaac Newton, working on his method of fluxions around 1665 and 1666, and Gottfried Wilhelm Leibniz, working in Paris around 1675, each saw the inverse relationship as the key to a general method of calculation. Newton wrote rates with dots over letters. Leibniz introduced d y over d x and the integral sign, notation so well suited to calculating that it is still used today. Leibniz published first, in 1684 and 1686, while Newton held back his methods. The priority dispute that followed was bitter. Newton's supporters accused Leibniz of borrowing, and a Royal Society report of 1712, written by Newton himself though issued in the society's name, found for Newton. Historians now agree that the two discovered the calculus independently.

The usual mistake is to put the limits into the function instead of the antiderivative. For the sine arch that gives the sine of pi minus the sine of zero, which is zero, a clearly wrong area. The second slip is subtracting in the wrong order, F of p minus F of q, which flips the sign. Upper limit first, always, and into the antiderivative.

Your turn. What is the derivative, with respect to x, of the integral from zero to x of the cosine of t squared, d t? No formula for an antiderivative of the cosine of t squared exists in familiar functions. Answer before going on.

By part one, the derivative of an area function is the integrand at the moving edge, so the answer is the cosine of x squared. No antiderivative was needed. At x equal to one, the area is growing at the cosine of one, about zero point five four.

You can now state both parts of the fundamental theorem, explain why each holds, evaluate a definite integral with an antiderivative, and give Newton and Leibniz their due.

## Key ideas

- Part one: the derivative of the integral from p to x of f of t, d t, is f of x, because the added sliver is nearly a rectangle of height f of x.
- Part two: the integral from p to q of f of x, d x, equals F of q minus F of p for any antiderivative F, and the constant cancels.
- The area under one arch of the sine curve, from zero to pi, is exactly two, found with the antiderivative negative cosine.
- The limits go into the antiderivative, upper minus lower, never into the integrand itself.
- Newton and Leibniz discovered the theorem's power independently, Newton with fluxions and dots, Leibniz with d y over d x and the integral sign, and their priority dispute was bitter.

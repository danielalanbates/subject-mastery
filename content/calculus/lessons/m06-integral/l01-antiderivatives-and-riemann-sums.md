# Antiderivatives and Riemann Sums

Before satellite navigation, a ship's navigator tracked position by dead reckoning: from the ship's speed, its heading and the time elapsed, work out how far it had gone. At a steady speed that is one multiplication. But a ship slowing into harbor, or a car braking at a light, does not hold a steady speed. Given a record of speed, how far did it travel? Calculus gives two answers, and they agree. One runs differentiation backward. The other adds up many small pieces. This lesson builds both.

Start with running backward. A function F is an antiderivative of f on an interval if F prime equals f there. Position is an antiderivative of velocity, since velocity is the derivative of position. To find an antiderivative, read the derivative rules in reverse. The derivative of x to the power n plus one is n plus one times x to the n. So an antiderivative of x to the n is x to the power n plus one, divided by n plus one. Raise the power by one and divide by the new power. This works for every power except negative one, where it would divide by zero, and that gap is filled later in this module. Constant multiples and sums carry over.

An antiderivative is never unique. Adding a constant changes nothing in the derivative, and the mean value theorem showed that two functions with the same derivative differ only by a constant. So once one antiderivative F is found, every antiderivative is F of x plus c, for some constant c. This family is written as the indefinite integral of f of x, d x. For motion, the constant is the starting position, which a record of speed alone can never reveal.

Here is the worked case, a made-up car braking to a stop. Its speed t seconds after the brakes go on is nine minus t squared meters per second, so it starts at nine meters per second and stops at three seconds. How far does it travel?

Step one: find an antiderivative. An antiderivative of nine is nine t. An antiderivative of t squared is t cubed over three. So the position is nine t, minus t cubed over three, plus c.

Step two: check by differentiating. The derivative of nine t is nine, and the derivative of t cubed over three is t squared. The result is nine minus t squared, the speed.

Step three: find the distance as the change in position. At three seconds the position is twenty-seven, minus nine, plus c, which is eighteen plus c. At zero it is c. The difference is eighteen meters, and the unknown c has cancelled.

Now the second method. Over a short time the speed barely changes, so distance is about speed times time, which is the area of a thin rectangle on the graph of speed. The lesson on the two problems of calculus estimated an area this way. Here, cut the three seconds into three pieces of one second each.

Step four: use the speed at the start of each second. Those speeds are nine, eight and five, so the estimate is twenty-two meters. Since the car is slowing, the starting speed is the fastest in each second, and twenty-two is too much.

Step five: use the speed at the end of each second. Those are eight, five and zero, giving thirteen meters, which is too little.

Step six: use the speed at the middle of each second, at one half, one and a half and two and a half seconds. Those speeds are eight point seven five, six point seven five and two point seven five, which add to eighteen point two five meters. That is within a quarter of a meter of the exact answer.

Any such estimate is called a Riemann sum, after Bernhard Riemann: split the interval into pieces, choose a sample point in each, multiply the function's value there by the piece's width, and add. Thinner pieces do better. With six half-second pieces, starting speeds give about twenty point one and ending speeds about fifteen point six, closing in on eighteen from both sides. The next lesson takes the limit of these sums.

Eighteen meters is the area under the speed graph, and it is also the change in an antiderivative. Two very different calculations gave the same number. That is no accident, and the fundamental theorem of calculus, two lessons on, explains why.

The usual mistake is to reverse the power rule halfway, dividing by the old power instead of the new one. That would make t cubed over two an antiderivative of t squared. Its derivative is three halves t squared, not t squared, and the distance would come out wrong. The cure is the habit of step two: differentiate every antiderivative to check it. The other slip is dropping the plus c, which matters whenever the position itself is wanted.

Your turn. Find every antiderivative of six x squared minus two x. Answer before going on.

Raise each power by one and divide by the new power. Six x squared becomes six x cubed over three, which is two x cubed. Two x becomes two x squared over two, which is x squared. So every antiderivative is two x cubed, minus x squared, plus c. Differentiating gives six x squared minus two x, which checks.

You can now find antiderivatives of polynomials, explain the plus c, and estimate a total from a rate with rectangles.

## Key ideas

- An antiderivative of f is a function whose derivative is f, and all antiderivatives of f differ by constants, so they are written F of x plus c.
- An antiderivative of x to the n is x to the power n plus one, over n plus one, for every n except negative one.
- A Riemann sum estimates an area, or a total from a rate, by adding function values times the widths of thin pieces.
- For the made-up car with speed nine minus t squared, rectangles of one second give twenty-two, thirteen and eighteen point two five meters, and the antiderivative gives exactly eighteen.
- Every antiderivative should be checked by differentiating it.

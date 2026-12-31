# Infinite Series and Geometric Series

In 1703 the Italian monk and mathematician Guido Grandi wrote about the endless sum one minus one plus one minus one, and so on. Group it in pairs, one minus one, plus one minus one, and it looks like zero. Keep the first one apart and pair the rest, and it looks like one. Grandi argued that the true value is one half, and mathematicians disputed sums like this for more than a century. What does it mean to add infinitely many numbers, and when does the answer exist?

An infinite series is the sum of the terms of a sequence. We cannot add infinitely many numbers one after another, so we add a finite number and watch. The n-th partial sum is the total of the first n terms. The partial sums form a new sequence, and the series converges to a number S when that sequence of partial sums converges to S, in the sense of the last lesson. S is then called the sum of the series. If the partial sums have no limit, the series diverges and has no sum.

That definition settles Grandi's series. Its partial sums are one, zero, one, zero, and so on forever. They never settle, so the series diverges. The groupings did not reveal two values; they quietly changed the problem.

The most important series with a sum is the geometric series. It starts with a first term, call it b, and each later term is the previous one times a fixed ratio r: b, plus b r, plus b r squared, and so on. From the algebra of finite geometric sums, the n-th partial sum is b times the quantity one minus r to the n, all over one minus r, for any r other than one. Now take the limit. When r lies strictly between negative one and one, r to the n shrinks to zero as n grows, as the last lesson's tools show. The partial sums then approach b over the quantity one minus r. That is the sum.

When r is one or more, or negative one or less, the terms do not shrink toward zero, and the series diverges. With r equal to one or more, the partial sums grow without bound. With r equal to negative one, they flip back and forth, which is Grandi's case: first term one, ratio negative one.

Here is the worked case, the snowflake curve that Helge von Koch described in 1904. Start with an equilateral triangle. On the middle third of each side, build a smaller equilateral triangle pointing outward, with that middle third as its base, and then erase the base. The triangle becomes a six-pointed star with twelve sides. Repeat on every side, again and again, forever. What area does the final snowflake enclose?

Step one: let the original triangle have area one.

Step two: the first stage. Three new triangles appear, one on each side. Each has sides one third as long as the original, so its area is one ninth. Together they add three ninths, which is one third.

Step three: find the pattern. At each stage every side becomes four sides, so there are four times as many places to build. Each new triangle has sides one third as long as the last stage's, so one ninth the area. The added area is therefore four ninths of the previous stage's addition: one third, then four twenty-sevenths, and so on.

Step four: sum the additions. They form a geometric series with first term one third and ratio four ninths. Its sum is one third divided by the quantity one minus four ninths, which is one third divided by five ninths, which is three fifths.

Step five: total and check. The snowflake's area is one plus three fifths, eight fifths of the original triangle. The partial sums agree: one point three three after one stage, about one point four eight after two, one point five five after three, one point five eight after four, creeping toward one point six.

Now the boundary. Each stage replaces every side by four sides each one third as long, so the perimeter is multiplied by four thirds. That is a geometric sequence with ratio bigger than one, so the perimeter grows without bound: after eight stages it is already about ten times the original. The snowflake encloses a finite area inside an infinitely long boundary, a cousin of Torricelli's trumpet from the module on techniques of integration.

The usual mistake is to use the formula b over the quantity one minus r without checking the ratio. Put in Grandi's series, with b equal to one and r equal to negative one, and the formula returns one over two: exactly Grandi's one half. The formula was derived from r to the n shrinking to zero, which fails here, so its output means nothing.

Your turn. What is the sum of eight minus four plus two minus one, and so on, each term negative one half times the last? Answer before going on.

The first term is eight and the ratio is negative one half, which lies between negative one and one. The sum is eight divided by the quantity one plus one half, which is eight divided by three halves, sixteen thirds, about five point three three. The partial sums, eight, four, six, five, five and a half, close in on it from alternate sides.

You can now define the sum of a series through its partial sums, decide when a geometric series converges, and find its sum.

## Key ideas

- A series converges to S when its sequence of partial sums converges to S; Grandi's series, with partial sums one, zero, one, zero, diverges.
- A geometric series with first term b and ratio r converges exactly when r lies strictly between negative one and one, and its sum is then b over the quantity one minus r.
- The sum formula comes from the partial sum formula, because r to the n shrinks to zero only when r lies strictly between negative one and one.
- The added areas of the Koch snowflake form a geometric series with first term one third and ratio four ninths, so the snowflake has eight fifths the area of its starting triangle.
- The Koch snowflake's perimeter is multiplied by four thirds at each stage, so it encloses a finite area with an infinitely long boundary.

# Equations of Constant Acceleration

The Highway Code for drivers in Great Britain prints a table of typical stopping distances for a car. At thirty miles per hour it gives nine meters of thinking distance, covered before the brakes go on, and fourteen meters of braking distance. At sixty miles per hour the thinking distance doubles to eighteen meters, but the braking distance jumps to fifty-five meters, about four times as far. Why does doubling the speed double one distance and roughly quadruple the other?

The thinking distance is the easy half. During a driver's reaction time, about two thirds of a second judging by the table, the car keeps its speed, so the distance is simply speed times time. Double the speed and you double the distance. Braking is different, because the velocity is changing. To handle that, physics uses a small set of relations that hold whenever the acceleration is constant.

Constant-acceleration motion involves five quantities: the displacement, the initial velocity, the final velocity, the acceleration, and the elapsed time. Four relations connect them, and each leaves out one of the five, so you choose the one that omits the quantity you neither know nor need.

The first relation leaves out displacement. The final velocity equals the initial velocity plus the acceleration times the time. This is the definition of acceleration, rearranged: velocity added per second, times the number of seconds.

The second leaves out acceleration. The displacement equals the average of the initial and final velocities, times the time. Why is the average simply the midpoint? Because with constant acceleration the velocity changes by equal amounts in equal times. For every moment in the first half when the velocity is above the midpoint by some amount, a matching moment in the second half has it below by the same amount, or the other way round. The two balance.

The third leaves out the final velocity. The displacement equals the initial velocity times the time, plus one half of the acceleration times the time squared. It comes from putting the first relation into the second.

The fourth leaves out time. The square of the final velocity equals the square of the initial velocity plus two times the acceleration times the displacement. To get it, use the first relation to write the time as the change in velocity divided by the acceleration, then put that time into the second relation.

Here is the worked case. A car moving at twenty meters per second, about seventy-two kilometers per hour, brakes with a steady deceleration of five meters per second squared. Take the direction of travel as positive, so the acceleration is negative five.

Step one: the time to stop. By the first relation, zero equals twenty plus negative five times the time, so the time is four seconds.

Step two: the braking distance by the second relation. The average velocity is midway between twenty and zero, which is ten meters per second, and ten meters per second for four seconds is forty meters.

Step three: check with the third relation. Twenty times four is eighty, and one half of negative five times four squared is negative forty. Eighty minus forty is forty meters. The two relations agree.

Step four: check with the fourth relation, which needs no time at all. Zero equals twenty squared, four hundred, plus two times negative five times the distance. So ten times the distance is four hundred, and the distance is again forty meters.

Step five: double the speed. Starting at forty meters per second with the same braking, the fourth relation gives zero equals sixteen hundred minus ten times the distance, so the distance is one hundred sixty meters, four times as far.

The fourth relation explains why. With the final velocity zero, the braking distance equals the initial velocity squared divided by twice the deceleration. Distance grows with the square of the speed. The Highway Code's figures fit this pattern: both the thirty and the sixty mile per hour rows imply a deceleration of about six and a half meters per second squared. Doubling your speed doubles the time spent braking and doubles the average speed during it, and those two doublings multiply.

Here is the usual mistake: losing the sign of the acceleration. If you put positive five into step four, you get zero equals four hundred plus ten times the distance, and the distance comes out as negative forty meters. A negative stopping distance cannot be right, and it is a signal to check the signs. The other mistake is using these relations when the acceleration is not constant, as when a driver brakes gently and then hard.

Now a check. An airliner starts from rest and accelerates along the runway at a steady two meters per second squared. How fast is it moving after one thousand six hundred meters? Which relation do you choose? Answer before going on.

You know the initial velocity, the acceleration and the displacement, and you neither know nor need the time, so use the fourth relation. The final velocity squared is zero plus two times two times one thousand six hundred, which is six thousand four hundred, and its square root is eighty meters per second, about two hundred ninety kilometers per hour. That is close to the speed at which large jets lift off.

You can now pick the right constant-acceleration relation by asking which quantity you can leave out, solve for the unknown, check it with a second relation, and explain why braking distance grows with the square of speed.

## Key ideas

- With constant acceleration, five quantities are linked by four relations, and each relation leaves out one of displacement, initial velocity, final velocity, acceleration and time.
- The final velocity equals the initial velocity plus the acceleration times the time, and the displacement equals the average of the initial and final velocities times the time.
- The displacement also equals the initial velocity times the time plus half the acceleration times the time squared, and the final velocity squared equals the initial velocity squared plus twice the acceleration times the displacement.
- A car at twenty meters per second braking at five meters per second squared stops in four seconds and forty meters, and at twice the speed it needs four times the distance.
- A negative stopping distance signals a lost sign, and the relations fail when the acceleration is not constant.

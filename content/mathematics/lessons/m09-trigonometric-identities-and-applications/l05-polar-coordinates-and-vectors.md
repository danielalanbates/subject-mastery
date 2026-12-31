# Polar Coordinates and Vectors

A ship's radar does not report another vessel as so many miles east and so many miles north. Its rotating beam finds the vessel at a range, which is a distance, and a bearing, which is a direction. Both descriptions name the same place, and trigonometry translates between them. The same translation handles any quantity with a size and a direction, such as a velocity or a force.

In polar coordinates a point is given by a distance r from the origin and an angle theta, measured counterclockwise from the positive horizontal axis, as on the unit circle. The pair is written r comma theta, distance first. The ordinary coordinates x comma y are called rectangular coordinates, to tell them apart.

From polar to rectangular is one step. The lesson on the unit circle put the point at angle theta, one unit out, at cosine theta comma sine theta. A point r units out in the same direction is that point stretched r times, so x is r cosine theta and y is r sine theta. Take the polar point six comma one hundred fifty degrees. The cosine of one hundred fifty degrees is negative root three over two, so x is six times that, negative three root three, about negative five point two. The sine is one half, so y is three. The point lies about five point two units left of the origin and three units up, in the second quadrant, as an angle of one hundred fifty degrees should.

Going back takes more care. The distance r is the square root of x squared plus y squared, from the distance formula. The angle has tangent y over x, but the inverse tangent alone is not enough. Here is the worked case: convert the rectangular point negative two comma two. Step one: the distance is the square root of four plus four, which is root eight, or two root two, about two point eight three. Step two: the tangent of the angle is two over negative two, which is negative one. Step three: the inverse tangent of negative one is negative forty-five degrees. Step four: compare with the point. It is left of the vertical axis and above the horizontal one, in the second quadrant, while negative forty-five degrees points into the fourth. The correct angle is the one in the second quadrant with the same tangent, one hundred eighty degrees more, which is one hundred thirty-five degrees. Step five: check. Two root two times the cosine of one hundred thirty-five degrees is two root two times negative root two over two, which is negative two, and the sine gives positive two.

That is the usual mistake: taking the inverse tangent's answer as the angle. The lesson on inverse trigonometric functions showed that its outputs lie strictly between negative ninety and ninety degrees, so it never points left. For any point left of the vertical axis, add one hundred eighty degrees. A second trap comes from navigation itself. Bearings at sea and in the air are measured clockwise from north, while the mathematics measures counterclockwise from east, so a bearing must be converted before the formulas apply.

Polar coordinates are not unique. Adding three hundred sixty degrees to the angle reaches the same point, so six comma one hundred fifty degrees is also six comma five hundred ten degrees.

A vector is a quantity with a size, called its magnitude, and a direction, such as a velocity of fifteen meters per second due north. Its components are how far it reaches along each axis, found exactly like rectangular coordinates. The horizontal component is the magnitude times the cosine of the direction angle, and the vertical component is the magnitude times the sine. The magnitude, given the components, is the square root of the sum of their squares.

Vectors add by placing them tip to tail, and in components that means adding the horizontal parts and adding the vertical parts. The reason is that east moves and north moves do not interfere: two steps east and then three more east make five east, whatever happens northward. Here is a made-up case. A drone points due north and flies at fifteen meters per second through the air, while a wind carries the air east at eight meters per second. Its velocity over the ground has components eight east and fifteen north. The magnitude is the square root of sixty-four plus two hundred twenty-five, which is the square root of two hundred eighty-nine, or seventeen meters per second. The direction has tangent fifteen over eight, about sixty-two degrees counterclockwise from east, which a navigator would call a bearing of about twenty-eight degrees. Adding the speeds would give twenty-three, which is wrong, because the two velocities point in different directions.

Your turn. What are the rectangular coordinates of the polar point two comma two pi over three? Answer before going on.

The cosine of two pi over three is negative one half, so x is two times negative one half, which is negative one. The sine is root three over two, so y is root three, about one point seven three. The point is negative one comma root three, in the second quadrant, where an angle of one hundred twenty degrees belongs.

You can now move between polar and rectangular coordinates with the quadrant in mind, and break vectors into components and add them.

## Key ideas

- A polar point r comma theta has rectangular coordinates x equals r cosine theta and y equals r sine theta, the unit circle point stretched r times.
- Converting back, r is the square root of x squared plus y squared, and the tangent of the angle is y over x.
- The inverse tangent never points left of the vertical axis, so the point negative two comma two has angle one hundred thirty-five degrees, not negative forty-five.
- A vector has a magnitude and a direction, and its components are the magnitude times the cosine and the sine of the direction angle.
- Vectors add component by component, so eight east plus fifteen north has magnitude seventeen, not twenty-three.

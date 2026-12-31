# Vector Addition and Components

In 1586 the Flemish engineer Simon Stevin published a book on statics with a strange picture on its title page. It shows a closed loop of beads draped over a triangular block, one face long and gently sloped, the other short and steep. Stevin argued that the loop could not start sliding round by itself, or it would slide forever, which is absurd. So the few beads on the steep face must exactly balance the many beads on the gentle face. From this he drew a precise law: the pull of gravity along a slope is the weight times the slope's height divided by its length. He had found one part of a force in a chosen direction. How is that done for any vector, and why does it help?

The idea is to replace one vector by two perpendicular vectors that together have the same effect. These are the vector's components, usually along a horizontal axis, called x, and a vertical axis, called y, or on a map along east and north. Components are useful because perpendicular directions do not interfere. A push to the east changes nothing about motion to the north. So a problem in two dimensions splits into two problems in one dimension, each handled with the signs you already know.

Picture a vector as an arrow. With the sun directly overhead, the arrow casts a shadow on the ground, and that shadow is the horizontal component. With a lamp shining level from the side, its shadow on a wall is the vertical component. A steep arrow casts a short ground shadow and a tall wall shadow.

Trigonometry measures those shadows. The arrow, its horizontal component, and its vertical component form a right triangle with the arrow as the longest side. For the angle between the arrow and the horizontal, the cosine is defined as the adjacent side, the one beside the angle, divided by the longest side. The sine is the opposite side divided by the longest side. So the component beside the angle equals the magnitude times the cosine, and the component across from the angle equals the magnitude times the sine. Two values are worth knowing: the cosine of sixty degrees is one half, and the sine of thirty degrees is one half. Stevin's law is the same rule: the pull along a slope is the weight times the sine of the slope's angle.

To add vectors, add components. Split each vector into its x and y parts, with signs. Add all the x parts to get the x component of the result, and all the y parts to get its y component. Then rebuild the result. Its magnitude comes from the Pythagorean theorem: square both components, add, and take the square root. Its direction comes from the tangent of the angle, which is the opposite side over the adjacent side, here the y component over the x component.

Here is a worked case, made up for clarity. An orienteer runs four hundred meters in a direction thirty degrees north of east, then two hundred fifty meters due west. Where does the orienteer end up? Take east and north as positive.

Step one: split the first leg. The angle is measured from east, so the east part is four hundred times the cosine of thirty degrees, about three hundred forty-six meters. The north part is four hundred times the sine of thirty degrees, two hundred meters.

Step two: split the second leg. Due west is entirely along the east-west line, so its east part is negative two hundred fifty meters and its north part is zero.

Step three: add. The east parts give three hundred forty-six minus two hundred fifty, about ninety-six meters. The north parts give two hundred meters.

Step four: find the magnitude. Ninety-six squared plus two hundred squared is about forty-nine thousand three hundred, and its square root is about two hundred twenty-two meters.

Step five: find the direction. The tangent of the angle from east is two hundred over ninety-six, about two point zero seven, so the angle is about sixty-four degrees north of east.

Step six: check. Two hundred twenty-two meters lies between the difference of the two legs, one hundred fifty, and their sum, six hundred fifty, as the lesson on scalars and vectors said it must.

Here is the usual mistake: assuming the horizontal part always uses the cosine. The cosine goes with whichever side lies beside the angle. If a direction is given as thirty degrees east of north, the angle is measured from north, so the north part uses the cosine and the east part uses the sine. A second trap: a calculator's inverse tangent cannot tell north-east from south-west, so always check the signs of both components.

Now a check. A rope pulls a sled with a force of fifty newtons, angled sixty degrees above the horizontal. What are the horizontal and vertical parts of the pull? Answer before going on.

The angle is measured from the horizontal, so the horizontal part is fifty times the cosine of sixty degrees, fifty times one half, twenty-five newtons. The vertical part is fifty times the sine of sixty degrees, about zero point eight six six, which is about forty-three newtons.

You can now split any vector into perpendicular components with sine and cosine, add vectors by adding their components, and rebuild the result's magnitude and direction.

## Key ideas

- Any vector can be replaced by two perpendicular components, and because perpendicular directions do not interfere, a two-dimensional problem becomes two one-dimensional ones.
- The component beside a given angle is the magnitude times the cosine of that angle, and the component across from it is the magnitude times the sine.
- To add vectors, add all the x components and all the y components separately, then find the magnitude by the Pythagorean theorem and the direction from the tangent.
- Four hundred meters at thirty degrees north of east followed by two hundred fifty meters west gives about two hundred twenty-two meters at about sixty-four degrees north of east.
- The cosine goes with the side that touches the angle, not automatically with the horizontal, and an inverse tangent must be checked against the signs of the components.

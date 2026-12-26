# The Pigeonhole Principle

An address in version four of the internet protocol is a string of thirty-two bits. That allows two to the thirty-second, or 4,294,967,296, addresses. There are more than eight billion people on Earth, and many of them own several connected devices. So without looking at a single network, you can be certain that devices cannot all have their own public address. Some must share. In practice many devices sit behind one router and share its public address, and the newer version six of the protocol uses addresses of one hundred twenty-eight bits. The certainty came from a principle so simple it sounds like common sense, and this lesson shows how much it can prove.

The pigeonhole principle says: if more than n objects are placed into n boxes, some box holds at least two objects. The proof is one line. If every box held at most one object, there would be at most n objects, and there are more. Mathematicians often call the objects pigeons and the boxes pigeonholes. In German it is the drawer principle, associated with Peter Gustav Lejeune Dirichlet, who used it in number theory in the nineteenth century.

The principle is an existence proof. It guarantees that some box holds two objects without saying which box, or which two. Everything earlier in this module produced exact counts. This tool produces certainty from a mismatch of sizes, and its skill lies in choosing the boxes.

The plainest case is birthdays. A year has at most three hundred sixty-six dates, counting the twenty-ninth of February. So among three hundred sixty-seven people, two must share a birthday. Three hundred sixty-six people are not enough for certainty, because in principle each could have a different date.

Here is a worked case where choosing the boxes is the whole idea. Five points are placed anywhere inside a square whose sides are two units long, edges included. Show that some two of the points are no more than the square root of two apart. Step one: choose the boxes. Draw one line across the middle of the square from left to right and one from top to bottom, cutting it into four small squares, each one unit on a side. Step two: count. There are five points and four small squares, so by the pigeonhole principle some small square holds at least two points. A point on a dividing line can be assigned to either neighboring square. Step three: measure the box. The farthest apart two points in a unit square can be is opposite corners, the length of the diagonal. By the Pythagorean theorem that is the square root of one squared plus one squared, which is the square root of two. Step four: conclude. The two points sharing a small square are at most the square root of two apart, about one point four one units. Step five: check that four points would not be enough. Put one point at each corner of the big square. Every two of them are at least two units apart, so the claim really needs five points.

Now a stronger version. The generalized pigeonhole principle says: if N objects go into k boxes, some box holds at least N over k objects, rounded up to a whole number. The proof is the same idea. If every box held fewer than that, each would hold at most the rounded-up value minus one, and the total would fall short of N.

An old puzzle shows the power of the general form. Nobody has anywhere near a million hairs on their head; a typical head has on the order of a hundred thousand. So every person's hair count is one of the one million whole numbers from zero to 999,999. Greater London has more than eight million residents. Take the boxes to be hair counts. More than eight million people into one million boxes means some box holds more than eight people, which is at least nine. So at least nine Londoners have exactly the same number of hairs, and nobody has to count a single head.

The usual mistake is the off-by-one. Three hundred sixty-six people into three hundred sixty-six dates do not force a match. You need one more object than boxes, and in the general form you must round up, not down. A second confusion is with the famous birthday problem, which says that twenty-three people have a better than even chance of a shared birthday. That is a statement of probability. The pigeonhole principle gives certainty, and certainty takes three hundred sixty-seven.

Your turn. What is the smallest number of people that guarantees three of them were born on the same day of the week? Answer before going on.

There are seven boxes, the days of the week. Fourteen people could split two to each day with no three alike, so fourteen is not enough. With fifteen, fifteen over seven is two and one seventh, which rounds up to three. Fifteen people guarantee three born on the same weekday.

You can now prove that a collision must exist by finding more objects than boxes, choose the boxes cleverly, and use the rounded-up form to guarantee more than two in a box.

## Key ideas

- If more than n objects go into n boxes, some box holds at least two, because n boxes with at most one each hold at most n objects.
- The principle proves that a collision exists without identifying it, which is why version four internet addresses, about four point three billion of them, must be shared.
- Cutting a square of side two into four unit squares shows that among five points inside it, two are at most the square root of two apart.
- If N objects go into k boxes, some box holds at least N over k, rounded up, so fifteen people guarantee three born on the same weekday.
- Certainty of a shared birthday takes three hundred sixty-seven people, while twenty-three only make a shared birthday more likely than not.

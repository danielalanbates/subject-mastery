# Universal Quantifiers

Mars does not go around the Sun on a circle. It moves on an ellipse, with the Sun at one focus, as Johannes Kepler announced in 1609. Kepler went on to assert the same of every planet. That later claim is not about Mars, or about any planet in particular. It names no individual at all. Yet it is a perfectly definite statement, and a single planet on a circle would have made it false. The previous lesson could only say things about named objects. How does logic state a claim about every object without listing them?

The tool is the universal quantifier, read aloud as "for every x." The x is a variable: a placeholder, like a pronoun, that stands for no particular object but ranges over the whole domain. "For every x, x is a mammal" says that whatever object of the domain you pick, that object is a mammal. The universal statement is true when the formula after the quantifier comes out true for each object in the domain, and false when it fails for even one. Gottlob Frege introduced the quantifier in his Begriffsschrift of 1879, and in the 1880s Charles Sanders Peirce and his student Oscar Mitchell developed their own version. Their notations differ, but the idea is the same.

A domain can be narrow enough that a bare quantifier does the job. If the domain is only the planets, "every planet moves on an ellipse" is simply "for every x, x moves on an ellipse." But domains are usually wider, and then "every planet" must be expressed with a predicate. The standard form is a conditional inside the quantifier: for every x, if x is a planet, then x moves on an ellipse. Why a conditional? Because Kepler's claim says nothing about objects that are not planets. A conditional with a false antecedent is true, so every non-planet passes automatically, and only planets are tested.

Here is the translation worked in steps. Let the domain be the bodies that orbit something in the solar system. Let P stand for "is a planet" and E for "moves on an ellipse with the Sun at one focus."

Step one: rewrite the English as a pattern. "Every planet moves on an ellipse" becomes this: for every x, if x is a planet, then x moves on an ellipse with the Sun at one focus. In the notation, read aloud: for every x, if P of x, then E of x.

Step two: test the translation on Mars. Mars is a planet, and its orbit is such an ellipse. The antecedent is true and the consequent is true, so the conditional is true for Mars.

Step three: test it on the Moon. The Moon is not a planet, so the antecedent is false, and the conditional is true for the Moon, whatever its orbit. The Moon circles the Earth, not the Sun, so E of the Moon is false, yet that does not count against Kepler. That is exactly right, because Kepler said nothing about moons.

Step four: say what would make it false. The universal statement fails only if some object makes the conditional false: a planet that does not move on such an ellipse. One planet would be enough. Every other object of the domain, planet or not, can only confirm it.

The usual mistake is to use "and" where the conditional belongs. "For every x, x is a planet and x moves on an ellipse" claims that every object in the domain is a planet. The Moon alone makes that false, and so do Halley's comet and every asteroid. The "and" version claims something far larger than Kepler did. A rule of thumb follows: a universal quantifier over a wide domain almost always carries a conditional, with the category in the antecedent and the claim in the consequent. A second slip is to let the quantifier govern only the antecedent. The part of a sentence a quantifier governs is called its scope, and here the scope must cover the whole conditional, so that the x in the consequent is the same x tested in the antecedent.

The conditional form also explains a curious fact. If a category has no members, every universal claim about it comes out true, since no object can make the conditional false. "Every planet made of solid gold orbits the Sun backward" is true in our solar system, because there are no gold planets. The lesson on categorical claims returns to this.

Your turn. Let the domain be the chemical elements. Translate "every noble gas is a gas at room temperature," naming your predicates. Then say whether iron, which is not a noble gas, could make your translation false. Answer before going on.

Let N stand for "is a noble gas" and G for "is a gas at room temperature." The translation is: for every x, if N of x, then G of x. Iron cannot make it false. Iron is not a noble gas, so for iron the antecedent is false and the conditional is true. Only a noble gas that is not a gas at room temperature could refute the claim, and helium, neon, argon, krypton, xenon and radon all pass that test. Oganesson, a short-lived element made in the laboratory, sits in the same column and is predicted to be a solid, so whether the claim holds depends on whether chemists count it as a noble gas.

You can now read and write a universal statement, with a variable standing in for every object in the domain. You can put a category into the antecedent of a conditional, and say exactly which kind of object would make a universal claim false.

## Key ideas
- The universal quantifier, read for every x, makes a claim about every object in the domain, using a variable that ranges over all of them.
- A universal statement is true when the formula after the quantifier holds for every object in the domain and false when it fails for even one.
- Every planet moves on an ellipse with the Sun at one focus is translated as for every x, if x is a planet, then x moves on such an ellipse.
- Writing and instead of if, then claims that every object in the domain belongs to the category, which the Moon alone would make false.
- Under the conditional translation, only an object in the category that lacks the property can refute a universal claim, and objects outside the category confirm it automatically.

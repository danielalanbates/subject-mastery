# Domain Restrictions and Categorical Claims

By the thirteenth century, students of logic in Europe memorized a Latin verse that began Barbara, Celarent, Darii, Ferio. Each word named a pattern of syllogism that the tradition counted as valid, and its vowels coded the kinds of sentence in that pattern. Barbara, with three A's, is the pattern: all M are P, all S are M, so all S are P. Behind the verse stood Aristotle's four basic forms of claim relating two categories. How does the predicate logic of this module express them, and does it agree with Aristotle about what follows from what?

The four categorical forms are named by vowels traditionally taken from the Latin words affirmo, I affirm, and nego, I deny. The A form is all S are P. The E form is no S are P. The I form is some S are P. The O form is some S are not P. Here S and P stand for categories, such as moons or metals.

Each form has a standard translation, using the patterns of the last three lessons. A: for every x, if x is S, then x is P. E: for every x, if x is S, then x is not P. I: there is some x such that x is S and x is P. O: there is some x such that x is S and x is not P. The universal forms take a conditional and the particular forms a conjunction, as the earlier lessons explained.

There is a second way to handle the category S: restrict the domain to it. If the domain is only moons, "all moons are cold" becomes simply "for every x, x is cold," with no conditional. Restriction trades a predicate for a choice of domain. It is convenient, but it hides an assumption: standard predicate logic requires every domain to contain at least one object.

Here is the square of opposition, the traditional scheme of how the four forms relate, tested on real objects. Let the domain be the bodies that orbit something in the solar system. Let M stand for is a moon, and T for has a thick atmosphere.

Step one: the A form, "all moons have a thick atmosphere." Our own Moon is a moon without one, so for that object the conditional is false, and the A statement is false.

Step two: the O form, "some moons do not have a thick atmosphere." Our Moon is a witness: a moon, and without a thick atmosphere. The O statement is true. Notice that the object that refuted A is exactly the object that proved O.

Step three: the E form, "no moons have a thick atmosphere." Saturn's moon Titan has an atmosphere thicker than Earth's, so for Titan the conditional is false, and the E statement is false.

Step four: the I form, "some moons have a thick atmosphere." Titan is a witness, so the I statement is true, and again the refuting object of one form is the witness of the other.

Step five: read the pattern. A and O are contradictories: in every situation exactly one is true, because O asserts precisely the kind of object whose existence falsifies A. E and I are contradictories for the same reason. Aristotle's square and modern logic agree on these pairs.

They disagree elsewhere. The traditional square says that A implies I: if all S are P, then some S are P. Take a category with no members. As of 2026, nobody has walked on Mars. With the domain of people, under the modern translation, "every person who has walked on Mars is an astronaut" is true, because no object makes its conditional false. But "some person who has walked on Mars is an astronaut" is false, because there is no witness. So the inference from A to I fails when the category is empty. The traditional reading assumed that every category in a syllogism has members. In the nineteenth century, George Boole, and after him John Venn in his diagrams of 1880, treated universal claims as making no such assumption, and modern logic follows them. Under the modern reading, A yields I only with an extra premise that S has a member.

The usual mistake is to assume that a universal claim guarantees members. A sign saying all trespassers will be prosecuted can be true on a day with no trespassers. Domain restriction is the quiet version of the same mistake. Restricting the domain to people who have walked on Mars would assume there is at least one, because a domain cannot be empty. When a category might be empty, keep it as a predicate in the antecedent, where emptiness is harmless.

Your turn. Translate the O statement "some metals are not attracted to a magnet," naming your predicates. Then name its contradictory, translate that too, and say which is true. Answer before going on.

Let M stand for "is a metal" and A for "is attracted to a magnet." The O statement is: there is some x such that M of x and not A of x. Its contradictory is the A form, "all metals are attracted to a magnet": for every x, if M of x, then A of x. Copper, which a fridge magnet does not pick up, is a witness, so the O statement is true and its contradictory is false.

You can now translate the four categorical forms, restrict a domain and say what that assumes, and show that A and O, and E and I, are contradictories. You can also explain why, on the modern reading, all does not imply some.

## Key ideas
- The four categorical forms translate as A: for every x, if S then P; E: for every x, if S then not P; I: there is some x with S and P; O: there is some x with S and not P.
- A and O are contradictories, as are E and I, because each particular form asserts exactly the kind of object that falsifies the opposite universal form.
- Our Moon refutes the A form all moons have a thick atmosphere and proves the O form, while Titan refutes the E form and proves the I form.
- Because nobody has walked on Mars, every person who has walked on Mars is an astronaut is true on the modern reading while the matching I statement is false, so A does not imply I for an empty category.
- Restricting the domain to a category assumes the category has members, because standard predicate logic requires a domain with at least one object.

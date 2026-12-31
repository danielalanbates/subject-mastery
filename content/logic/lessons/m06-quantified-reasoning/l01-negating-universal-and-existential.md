# Negating Universal and Existential Quantifiers

In 1769 Leonhard Euler conjectured that it takes at least four fourth powers to add up to a fourth power, at least five fifth powers to add up to a fifth power, and so on. In 1966 Leon Lander and Thomas Parkin, searching with a computer, published a paper of a few lines. Take twenty-seven, eighty-four, one hundred ten and one hundred thirty-three. Their fifth powers add up to exactly the fifth power of one hundred forty-four. Four fifth powers made a fifth power, and the conjecture was dead. Why was one example enough, and what exactly did it establish?

Euler's claim, for fifth powers, says: for every choice of four positive whole numbers, the sum of their fifth powers is not a fifth power. Denying a claim means asserting that it is false. Lander and Parkin established the denial: there is some choice of four positive whole numbers whose fifth powers do add up to a fifth power. The denial of a universal claim is an existential claim, and an existential claim needs only one witness.

That pattern is general, and it has a reason. Take a domain with just three objects, called b, c and d. Then the universal statement, for every x, F of x, says the same as this conjunction: F of b, and F of c, and F of d. To deny a conjunction is to say that at least one part fails, as module two showed with not both. So the denial says: not F of b, or not F of c, or not F of d. That is the existential statement, there is some x such that not F of x. In the same way, there is some x such that F of x, says: F of b, or F of c, or F of d. To deny a disjunction is to say that every part fails, the neither of module two. So the denial is: for every x, not F of x. The same reasoning holds for any number of objects.

Together these equivalences are called quantifier negation. First: not for every x, F of x, is equivalent to there is some x such that not F of x. Second: not there is some x such that F of x, is equivalent to for every x, not F of x. Moving a not across a quantifier flips it.

Here is the rule worked through in steps, in a made-up county with three bridges: Elm, Fir and Oak. Let the domain be the county's structures. Let B stand for is a bridge, P for passed its last inspection, and C for is closed.

Step one: deny a universal over a category. Every bridge passed is translated: for every x, if B of x, then P of x. Its denial is: there is some x such that not, if B of x then P of x. Now recall that a conditional is false in exactly one case, a true antecedent with a false consequent. So the denied conditional means B of x and not P of x. The denial becomes: there is some x such that B of x and not P of x. Some bridge failed its inspection. The conditional has turned into a conjunction, which is just what an existential over a category needs.

Step two: deny an existential over a category. Some bridge is closed is translated: there is some x such that B of x and C of x. Its denial is: for every x, not both B of x and C of x. An object for which not both holds is either not a bridge or not closed, so this says: for every x, if B of x, then not C of x. No bridge is closed. The conjunction has turned back into a conditional.

Step three: compare the categorical forms. Step one took the A form to the O form, and step two took the I form to the E form, the contradictory pairs of the previous lesson. Quantifier negation explains why they are contradictories.

The usual mistake is to deny "every bridge passed" with "every bridge failed." That claim is far stronger than the denial. If Elm failed and Fir and Oak passed, "every bridge passed" is false, so its denial must be true, yet "every bridge failed" is false too. The denial of "every" asks for only one exception. In the same way, the denial of "some bridge is closed" is not "some bridge is open," which could be true alongside the original. It is "no bridge is closed."

Your turn. In a made-up trial, a reporter writes, "Some juror knew the defendant." Write the denial in plain English and in quantified form, letting J stand for "is a juror" and K for "knew the defendant." Answer before going on.

The original is: there is some x such that J of x and K of x. By quantifier negation its denial is: for every x, not both J of x and K of x. That becomes: for every x, if J of x, then not K of x. In plain English, no juror knew the defendant. It is not "some juror did not know the defendant," which could be true alongside the original.

You can now deny any universal or existential statement by flipping the quantifier and moving the "not" inside, turn a denied conditional into a conjunction and back, and test a proposed denial in a small world with a single exception.

## Key ideas
- Quantifier negation: not for every x, F of x, is equivalent to there is some x such that not F of x, and not there is some x such that F of x, is equivalent to for every x, not F of x.
- The rule holds because a universal claim works like a conjunction over the domain and an existential claim like a disjunction.
- The denial of every bridge passed is some bridge did not pass, which in quantified form is there is some x such that x is a bridge and x did not pass.
- Euler's 1769 conjecture fell in 1966 to a single witness, four fifth powers adding up to the fifth power of one hundred forty-four.
- Every bridge failed is not the denial of every bridge passed, because both can be false when only one bridge failed.

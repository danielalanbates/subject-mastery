# The Method of Conditional Proof

In 1976 the computer scientist Gary Miller published a fast method for testing whether a large number is prime, and proved that it always gives the right answer, on one condition. The condition was the generalized Riemann hypothesis, a famous conjecture about prime numbers that nobody has proved or refuted, then or since. So what exactly did Miller prove? Not that his test works, and not that the hypothesis is true. He proved a conditional: if the hypothesis is true, then the test works. Mathematicians accept that kind of result as a real theorem. The question for this lesson is how anyone can establish "if P then Q" while knowing nothing about whether P is true.

The previous module gave the answer in its simplest form. Conditional proof says: assume the antecedent as a temporary assumption, derive the consequent inside the subproof, then close the subproof and write the conditional. The assumption is discharged, so the conditional rests on the premises alone. Nothing in this asserts P. The subproof only explores what would follow if P held, and the conditional reports exactly that. A conditional is false in just one case, a true antecedent with a false consequent, and the subproof shows that whenever the premises are true, that case cannot arise.

This lesson turns that single move into a method for harder goals. The method has three habits. First, let the goal choose the assumption. If the goal's main connective is "if, then," assume its antecedent, exactly as written, and make its consequent the new target. Second, if the new target is itself a conditional, repeat: open a second subproof inside the first, assuming the inner antecedent. Subproofs may be nested as deeply as the goal requires. Third, close them in reverse order. The last subproof opened is the first one closed.

Here is a goal that needs two subproofs, set in a made-up river valley. Let S stand for "the dam's spillway opens," F for "the river is above flood stage," and L for "the lower road closes." The single premise is a rule from the valley's emergency plan: if S and F, then L. The goal is "if S, then, if F, then L." It says the same thing in a different shape: once the spillway opens, high water alone is enough to close the road.

Line one, a premise: if S and F, then L.

Line two: S, a temporary assumption. The goal is a conditional with antecedent S, so S is what we assume. The new target is the consequent, "if F then L," which is itself a conditional.

Line three: F, a second temporary assumption, opening a subproof inside the first. The target is now L.

Line four: S and F. This follows by conjunction from lines two and three. Both assumptions are still open, so both may be used.

Line five: L. This follows by modus ponens from lines one and four.

Line six: if F then L. This follows by conditional proof from lines three to five. The inner subproof closes, and the assumption F is discharged. Line six still depends on S, because the outer subproof is open.

Line seven: if S, then, if F, then L. This follows by conditional proof from lines two to six. The outer subproof closes, and line seven rests on the premise alone.

Every assumption was read straight off the goal, and every target was the next consequent in. Nested conditional proof is less a new rule than a way of peeling a goal one conditional at a time.

A conditional proved this way is an ordinary line. Later steps may use it with modus ponens, modus tollens or hypothetical syllogism like any premise. Many longer proofs establish a conditional in a subproof, close it, then fire it with a fact the premises supply.

The usual mistake is to assume the wrong thing. Students facing "if S, then, if F, then L" sometimes assume L, the statement they want. Assuming what you want proves nothing, because a subproof can only discharge into "if the assumption, then what you reached." Assume L and reach L, and the proof delivers "if L then L," which is true and useless. The rule is fixed: assume the antecedent of the conditional you are trying to prove, never its consequent. The second mistake is to close subproofs out of order, discharging S while F is still open. Then line seven would quietly depend on F, an assumption nobody granted. Closing the innermost subproof first keeps every line honest about what it rests on.

Your turn. From the single premise "if P then Q," prove "if not Q, then not P." Decide what to assume, which rule gives the next line, and what closes the subproof. Answer before going on.

Line two: not Q, a temporary assumption, because "not Q" is the antecedent of the goal. Line three: not P, by modus tollens from lines one and two. Line four: if not Q, then not P, by conditional proof from lines two to three. The goal's antecedent chose the assumption, and the goal's consequent was the target. The result is called the contrapositive of the premise. A truth table would show the two are equivalent, and now a proof shows that one follows from the other.

You can now prove a conditional by assuming its antecedent, nest subproofs for conditionals inside conditionals, close them innermost first, and use a proved conditional as an ordinary line. Miller's theorem has exactly this shape, and it remains true whatever becomes of the hypothesis.

## Key ideas
- Conditional proof establishes if P then Q by assuming P in a subproof, deriving Q, and discharging the assumption, without ever asserting P.
- When the consequent of the goal is itself a conditional, a second subproof is opened inside the first, assuming the inner antecedent.
- Nested subproofs are closed in reverse order, so the last assumption made is the first discharged.
- From if S and F then L, the conditional if S, then if F then L follows in seven lines using two nested conditional proofs.
- Assuming the consequent of the goal instead of its antecedent only yields a conditional of the form if L then L, which proves nothing.

# Subproofs and Temporary Assumptions

In 1926, at a seminar in Warsaw, the logician Jan Łukasiewicz pointed out a gap between logic and mathematics. Mathematicians prove theorems by saying “suppose,” following the supposition, and drawing a conclusion. The formal systems of the day, descended from Gottlob Frege's Begriffsschrift of 1879, did not work that way. They started from fixed axioms and had no means of supposing anything. His student Stanisław Jaśkowski took up the problem and in 1934 published rules for reasoning from suppositions. In Germany the same year, Gerhard Gentzen, working independently, published a system with the same aim and gave it the name natural deduction. How can a proof safely use a claim it has not established?

The answer is a temporary assumption. At any point in a proof you may assume any statement you like, so long as you mark it as an assumption. Doing so opens a subproof, a section of the proof in which every line depends on that assumption. Inside the subproof you may use the assumption, the premises, and any earlier line of the main proof that is still available, along with all the rules from the previous lessons. What you may not do is leave the subproof carrying its lines with you, because each of them may hold only because of the assumption.

So how does anything useful come out? The simplest way to close a subproof is the rule of conditional proof. If you assume P and, inside the subproof, reach Q, you may close the subproof and write “if P then Q” in the main proof. The assumption is then said to be discharged: the new conditional no longer depends on it, only on the premises.

Why is conditional proof valid? Take any situation in which the premises are true. In that situation, P is either false or true. If P is false, the conditional “if P then Q” is true automatically, because its antecedent is false. If P is true, then the subproof shows that Q follows from the premises together with P, so Q is true, and the conditional is true again. Either way, the conditional is true whenever the premises are. That is exactly what a valid step requires.

Here is a proof that needs a subproof, set in a made-up city debating a congestion charge. Let P stand for “the city adopts the charge,” Q for “downtown traffic falls,” and R for “transit revenue rises.” The goal is “if P, then Q and R.”

Line one, a premise: if P then Q.

Line two, a premise: if P then R.

Line three: P, a temporary assumption. This opens a subproof. Everything from here until it closes depends on supposing that the city adopts the charge.

Line four: Q. This follows by modus ponens from lines one and three.

Line five: R. This follows by modus ponens from lines two and three.

Line six: Q and R. This follows by conjunction from lines four and five. The subproof has reached its target.

Line seven: if P, then Q and R. This follows by conditional proof from lines three to six. The subproof is closed, the assumption is discharged, and line seven rests on the two premises alone.

None of the earlier rules could reach line seven directly. Modus ponens needs P as a line, and the premises never say that the city adopts the charge. The assumption supplies P for exactly as long as it is needed, and the conditional records honestly that the result holds only on that condition.

The usual mistake is to reach back into a closed subproof. After line seven, it is tempting to write “line eight: Q, from line four.” That would assert that downtown traffic falls, which the premises never claimed; line four held only under the supposition that the charge was adopted. Once a subproof closes, its lines are no longer available, and only the discharged conditional survives. A related slip is to end a proof with a subproof still open. A conclusion reached inside an open subproof depends on an assumption nobody granted, so the proof is not finished until every assumption has been discharged.

Conditional proof is one way to close a subproof. A second way, assuming the opposite of what you want and deriving a contradiction, is called indirect proof. Module four develops both into methods for harder goals.

Your turn. With no premises at all, prove “if the treaty is signed, then the treaty is signed or the talks continue.” What do you assume, which rule gives the next line, and what closes the subproof? Answer before going on.

Line one: the treaty is signed, a temporary assumption. Line two: the treaty is signed or the talks continue, by addition from line one. Line three: if the treaty is signed, then the treaty is signed or the talks continue, by conditional proof from lines one to two. Notice that the proof used no premises. A statement proved from no premises depends on nothing, so it must be true in every situation. It is a tautology, as a truth table of the previous module would confirm.

You can now open a subproof with a temporary assumption, work inside it, close it by conditional proof, and explain why the discharged conditional may be used while the lines inside may not.

## Key ideas
- A temporary assumption may be made at any point, and it opens a subproof whose lines all depend on that assumption.
- Conditional proof: if assuming P leads within a subproof to Q, the subproof may be closed and if P then Q written in the main proof.
- Conditional proof is valid because the conditional is true whenever P is false, and the subproof shows it is true whenever P is true.
- Lines inside a closed subproof may not be cited afterwards, and a proof is unfinished while any assumption remains undischarged.
- A statement proved from no premises, such as if P then P or Q, is a tautology.

# Constructing Invalidity Counterexamples

In the late eleventh century, Anselm of Canterbury argued that God must exist, because a being than which nothing greater can be conceived could not exist only in the mind. A monk named Gaunilo of Marmoutiers raised several objections, and the most famous attacks no premise directly. He ran an argument of the same pattern about an island more excellent than all other lands, which would prove, absurdly, that such an island exists. If the pattern proves the island, the pattern is broken. Anselm replied that his argument fit God alone, and philosophers still dispute whether the two arguments really share a form. That dispute points to the question of this lesson: how do you show that an argument is invalid, and what makes the showing succeed?

Validity, from module one, means that no possible situation makes every premise true and the conclusion false. So one such situation is enough to prove invalidity. That situation is called a counterexample. A truth table finds counterexamples by brute force, listing every row. This lesson builds one directly, and then turns it into a story a listener can picture.

The method has four steps. First, write the argument's form with sentence letters. Second, make the conclusion false, because a counterexample must have a false conclusion. Third, work backward, choosing truth values that make each premise true, starting with the premise that leaves you the least choice. Fourth, translate the values into a scenario and check every premise and the conclusion against it.

Here is the method on a made-up dispute about a harbor. A commentator argues: either the port authority raises its fees or the state cuts the port's grant. If the port authority raises its fees, shipping firms move to a rival port. So shipping firms move to a rival port. Is that valid?

Step one: name the parts. Let F stand for "the port authority raises its fees," G for "the state cuts the grant," and M for "shipping firms move to a rival port." The form is: F or G; if F then M; therefore M.

Step two: make the conclusion false. Set M to false.

Step three: work backward through the premises. The conditional "if F then M" leaves the least choice, since M is already false. A conditional with a false consequent is true only if its antecedent is false, so F must be false. Now the disjunction "F or G" has a false first part, so G must be true to keep it true.

Step four: check and tell the story. With F false, G true and M false, the disjunction is true because G is true. The conditional is true because its antecedent is false. The conclusion is false. That is a counterexample, so the form is invalid. As a story: the authority holds its fees steady, the state cuts the grant, and the shipping firms stay put. The full table for three letters has eight rows; the backward search went straight to the one row that matters.

A second technique uses the same idea without letters. To refute an argument, give another argument of exactly the same form whose premises are plainly true and whose conclusion is plainly false. Logicians call this refutation by logical analogy, and it is what Gaunilo attempted. For the harbor argument, take the number seven. Either seven is even or seven is odd. If seven is even, seven is divisible by two. So seven is divisible by two. Both premises are true, the conclusion is false, and the form is the same. Its weakness is the one Anselm pressed: it works only if the form really matches. If the parody quietly changes a premise's shape, it refutes nothing.

The usual mistake is a scenario that breaks a premise. Asked to refute the harbor argument, people often say: suppose the authority raises its fees and the firms stay anyway. In that story the second premise is false, so it proves nothing about the form. Every premise must hold in the counterexample, and only the conclusion may fail. A second mistake is to treat a failed search as a proof of validity. Not finding a counterexample may only mean you did not look hard enough. A finished truth table or a proof settles validity; a fruitless hunt does not. Finally, a counterexample need not be likely, only possible. A strange scenario refutes a form as well as an ordinary one.

Your turn. Someone argues: if the city hosts the summit, the downtown streets close. If the city hosts the summit, the schools close. So if the downtown streets close, the schools close. Build a counterexample, and describe it as a scenario. Answer before going on.

Write S for the city hosts the summit, D for the downtown streets close, and C for the schools close. The conclusion, if D then C, is false only when D is true and C is false, so set those. Now "if S then C" has a false consequent, so S must be false. Then "if S then D" has a false antecedent and is true. Both premises hold, the conclusion fails, and the form is invalid. The scenario: there is no summit, the downtown streets close for a marathon, and the schools stay open. The premises tie both closures to the summit. They say nothing about closures with other causes.

You can now show an argument invalid by making its conclusion false and choosing values that keep every premise true, turn those values into a concrete scenario, and refute an argument by a parallel argument, while checking that the form really matches.

## Key ideas
- A counterexample is a possible situation in which every premise is true and the conclusion is false, and one is enough to prove an argument invalid.
- To build one, make the conclusion false, then work backward to truth values that keep each premise true, starting with the premise that allows the least choice.
- The harbor argument, F or G; if F then M; therefore M, is refuted by F false, G true and M false.
- Refutation by logical analogy gives an argument of the same form with plainly true premises and a plainly false conclusion, and it fails if the form does not really match.
- A scenario in which some premise is false refutes nothing, and failing to find a counterexample does not prove an argument valid.

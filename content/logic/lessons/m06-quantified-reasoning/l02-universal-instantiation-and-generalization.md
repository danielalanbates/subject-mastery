# Universal Instantiation and Generalization

Proposition thirty-two of the first book of Euclid's Elements, written around 300 BCE, proves that the three angles of any triangle add up to two right angles. Yet the proof never mentions any triangle but one. It begins by setting out a single triangle, named by its corners, draws a line through one corner parallel to the opposite side, and reasons about that triangle alone. How can a proof about one triangle establish a claim about every triangle? The answer is that the triangle was arbitrary. Nothing was assumed about it except that it was a triangle. This lesson turns that idea into two exact rules of proof, one for using a universal claim and one for reaching one.

The first rule is universal instantiation. From a line "for every x, F of x," you may write F of c, for any name c. To instantiate is to replace the variable by a name, everywhere it occurs within the quantifier's scope. The rule is valid for an obvious reason: if F is true of every object in the domain, it is true of the object c names. Any name will do, a name already in the proof or a new one. Instantiation never goes wrong.

The second rule is universal generalization. From a line F of c, you may write "for every x, F of x," replacing every occurrence of c by x, but only if c is arbitrary. In this lesson, arbitrary means two things. First, c appears in no premise. Second, c appears in no assumption that is still open. The next lesson adds a third condition, for names introduced from existential claims.

Why does the restriction make the rule valid? If no premise and no open assumption says anything about c, then the steps that reached F of c used nothing special about c. Every step would go through, word for word, with any other name in its place. So F holds of whatever object you choose, which is what "for every x, F of x" says. That is Euclid's triangle exactly. The name stands for an object about which nothing is known except what the general premises give.

Here is a proof that uses both rules. Let the domain be animals. Let W stand for "is a whale," M for "is a mammal," and B for "breathes air." Let c be a new name, about which the premises say nothing.

Line one, a premise: for every x, if W of x, then M of x.

Line two, a premise: for every x, if M of x, then B of x.

Line three: if W of c, then M of c. This follows by universal instantiation from line one.

Line four: if M of c, then B of c. This follows by universal instantiation from line two, using the same name.

Line five: if W of c, then B of c. This follows by hypothetical syllogism from lines three and four.

Line six: for every x, if W of x, then B of x. This follows by universal generalization from line five. The name c is arbitrary: it appears in neither premise, and the proof has no open assumptions. So every whale breathes air.

The pattern is the standard shape of quantified proof. Strip the quantifiers with instantiation, reason with the rules of module three, then restore the quantifier with generalization. Lines three to five are pure propositional reasoning, and the quantifier rules simply carry the result in and out. Notice that lines three and four used the same name. That is what let the middle link, M of c, meet in hypothetical syllogism. Instantiating the two premises to different names would have left nothing to chain.

The usual mistake is to generalize from a name that is not arbitrary. Suppose a proof has the premise "Mercury has no moon" and writes "every planet has no moon," or "everything has no moon." The name Mercury appears in a premise, so the generalization is forbidden, and rightly: Earth has a moon. A proof about a particular, named object establishes a fact about that object only. Euclid's proof would fail the same way if it had used some special feature of the drawn triangle, such as a right angle. Then it would prove the result only for right triangles. The second slip is to generalize inside a subproof on a name that appears in the open assumption. If you assume W of c, then c is not arbitrary until that assumption is discharged.

Your turn. From the premises "for every x, if x is a metal, then x conducts electricity" and "copper is a metal," derive "copper conducts electricity," naming the rule for each line. Then say whether you may go on to write "for every x, x conducts electricity." Answer before going on.

Line three: if copper is a metal, then copper conducts electricity, by universal instantiation from line one, using the name copper. Line four: copper conducts electricity, by modus ponens from lines two and three. You may not go on to generalize. The name copper appears in the second premise, which says something special about copper, that it is a metal. Generalizing would claim that everything conducts electricity, rubber and glass included.

You can now instantiate a universal claim to any name, generalize from a name that appears in no premise and no open assumption, explain why that restriction makes the rule valid, and run the standard pattern of stripping and restoring quantifiers.

## Key ideas
- Universal instantiation: from for every x, F of x, write F of c for any name c, because what holds of every object holds of the one c names.
- Universal generalization: from F of c, write for every x, F of x, but only if c appears in no premise and in no assumption still open.
- The restriction works because a proof that assumed nothing special about c would go through for every object, as Euclid's proof about one arbitrary triangle does.
- From every whale is a mammal and every mammal breathes air, every whale breathes air follows in six lines: instantiate both premises to one arbitrary name, chain them by hypothetical syllogism, and generalize.
- Generalizing from a named object in a premise, such as from Mercury has no moon to every planet has no moon, is forbidden and invalid.

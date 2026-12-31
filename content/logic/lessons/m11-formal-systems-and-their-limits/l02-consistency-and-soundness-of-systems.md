# Consistency and Soundness of Systems

In 1900 David Hilbert addressed the International Congress of Mathematicians in Paris, and in the written version of his talk he listed twenty-three problems for the new century. The second asked for a proof that the axioms of arithmetic are consistent: that no finite number of logical steps starting from them could ever lead to contradictory results. Arithmetic had been used for thousands of years without trouble. Why would a mathematician demand a proof that it could never contradict itself, and what would be lost if it could?

A formal system is consistent when there is no sentence such that both it and its negation are theorems. A set of premises is consistent, relative to a system, when the system cannot derive both a sentence and its negation from them. Consistency is a syntactic property, defined by what can be derived, though it has a semantic partner that appears below.

Here is what an inconsistency costs. Suppose a system can derive some sentence S and also "not S." Take any sentence Z at all. From S, the rule of addition from module three gives "S or Z." From "S or Z" and "not S," disjunctive syllogism gives Z. So every sentence of the language becomes derivable. This collapse is called explosion. An inconsistent system does not merely contain one bad theorem. It proves everything, and a system that proves everything can no longer tell any claim from its denial. That is why Hilbert cared. If arithmetic were inconsistent, every theorem of arithmetic would be worthless, because its denial would be a theorem too.

The second property is soundness. A system is sound when everything its rules can derive from premises is entailed by those premises: true in every interpretation that makes the premises true. Soundness is checked rule by rule. Each rule's form is tested with a truth table, as in module two, to confirm that no row makes its inputs true and its output false. If every rule preserves truth, then a derivation of any length preserves truth, because it is built one rule at a time.

The two properties are linked. No interpretation makes a sentence and its negation both true. So a sound system can never derive a contradiction from premises that have a model, and in particular it can never prove a contradiction from no premises at all. Soundness gives consistency. This also offers a way to show that a set of axioms is consistent: exhibit a model, an interpretation that makes them all true. Hilbert did this for his geometry by interpreting points and lines as pairs and equations of numbers, so his geometry was consistent if the arithmetic of numbers was. That pushed the question back onto arithmetic, which is where his second problem began.

Here is a case, worked in steps, of what one bad rule does.

Step one: propose a rule. From "if P then Q" and Q, infer P.

Step two: test it. In the row where P is false and Q is true, both inputs are true and the output is false. The rule does not preserve truth, so a system containing it is unsound. Module four called this argument form affirming the consequent.

Step three: take premises that have a model. First, if the parcel was mailed on Monday, it arrived on Wednesday. Second, it arrived on Wednesday. Third, it was not mailed on Monday. All three are true together in a made-up situation where the parcel was mailed by express on Tuesday and arrived on Wednesday. So these premises are consistent in the semantic sense.

Step four: apply the bad rule. From the first and second premises, it infers that the parcel was mailed on Monday. The third premise says it was not. The system has now derived a sentence and its negation from consistent premises.

Step five: watch it explode. Addition gives "the parcel was mailed on Monday, or Z," for any sentence Z, and disjunctive syllogism with the third premise gives Z. The premises now prove that the moon is made of glass. The same trick, run on theorems instead of premises, derives a contradiction with no premises at all, so the system itself becomes inconsistent.

The usual mistake is to confuse a sound system with a sound argument. Module one called an argument sound when it is valid and its premises are true. A sound system makes a weaker promise: its derivations preserve truth. Give it false premises and it will derive false conclusions, correctly. A related mistake is to think that consistent means true. "Every planet has rings" and "Mars is a planet" are consistent, since they have a model, yet the first is false.

Your turn. Someone proposes a rule: from "P or Q," infer P. Is a system with this rule sound? Name the row that decides it. Answer before going on.

It is not sound. In the row where P is false and Q is true, "P or Q" is true and P is false, so the rule can lead from truth to falsehood. Module three warned against simplifying a disjunction; this is why.

You can now define consistency for a system and for premises, show how one contradiction yields every sentence, check a rule for soundness with a truth table, and explain why a sound system is consistent.

## Key ideas
- A system is consistent when no sentence and its negation are both theorems, and a set of premises is consistent when the system cannot derive both from them.
- By explosion, a single derivable contradiction makes every sentence derivable, through addition followed by disjunctive syllogism.
- A system is sound when everything it derives from premises is true in every interpretation that makes the premises true, which holds when each rule preserves truth.
- A sound system is consistent, and a set of axioms can be shown consistent by exhibiting a model of it.
- A sound system differs from a sound argument, because it promises only that derivations preserve truth, not that premises are true.

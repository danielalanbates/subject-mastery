# Completeness of Logical Systems

Module two judged arguments with truth tables, and module three proved them with rules such as modus ponens and disjunctive syllogism. Suppose a truth table shows that an argument is valid. Must there be a proof of it using only those rules? Nothing so far guarantees it. The rules were chosen because each one preserves truth, which makes the system sound. But a sound system could still be too weak, missing some valid arguments that no sequence of its rules can reach. Whether a system can reach every valid argument is the question of completeness.

A system is complete when every conclusion entailed by a set of premises can also be derived from them. Soundness says that whatever the system proves is valid. Completeness says the reverse: whatever is valid, the system proves. In the terms of the first lesson of this module, a system that is both sound and complete makes proving and entailing coincide. Syntax then captures exactly what semantics requires, no more and no less.

For propositional logic, the American logician Emil Post proved in 1921 that a standard set of axioms and rules is complete. For first-order logic, the logic of "for every" and "there is some" from modules five and six, the question was posed as open in a 1928 textbook by Hilbert and Wilhelm Ackermann. The next year a twenty-three-year-old student in Vienna, Kurt Gödel, answered it in his doctoral dissertation: the standard rules of first-order logic are complete. Every first-order argument that is valid, true in every interpretation where its premises are true, has a proof.

Why should such a thing be true? The refutation trees of module four show the idea in miniature. A tree searches for a situation in which the premises are true and the conclusion false. Every branch that closes rules out one way of building such a situation. If every branch closes, the closed tree can be turned, step by step, into a proof. If some branch stays open, it hands you a counterexample. The search always ends one way or the other, so there is no third outcome, an argument that is valid yet unprovable. Here is a case, worked in steps.

Step one: the argument. If the river floods, then the road closes or the bridge closes. The road does not close. Therefore, if the river floods, the bridge closes. Write F, R and B. The trunk of the tree is "if F then R or B," then "not R," then the denial of the conclusion, "not, if F then B."

Step two: use the rule that does not split. The denial of a conditional gives its antecedent and the denial of its consequent, so write F and "not B."

Step three: break the first line. It splits into "not F" and "R or B." The "not F" branch closes against F.

Step four: break "R or B." It splits into R and B. The R branch closes against "not R," and the B branch closes against "not B." Every branch has closed, so the argument is valid.

Step five: read the proof off the tree. The tree assumed F, so open a conditional proof by assuming F. The first premise and F give "R or B" by modus ponens. "R or B" and "not R" give B by disjunctive syllogism. Close the subproof: if F then B. Each closure in the tree became a step in the proof.

Step six: see the other outcome. Drop the premise "not R" and run the tree again. The branch with R no longer closes. It describes a counterexample: the river floods, the road closes, and the bridge stays open. The premise is true, the conclusion is false, and no proof exists, as soundness requires.

For propositional logic, this search always finishes, so it decides validity mechanically. For first-order logic, completeness still guarantees that every valid argument has a proof, and a patient search will find it. But for some invalid arguments the search never ends, and in 1936 Alonzo Church and Alan Turing showed that no mechanical method can decide validity in every first-order case.

The usual mistake is to confuse two meanings of complete. A complete logic proves every valid sentence, every sentence true in all interpretations. A complete theory is a set of axioms about some subject that settles every sentence of its language, proving either the sentence or its negation. These are different properties. First-order logic is complete in the first sense. Whether a particular theory, such as arithmetic, is complete in the second sense is a separate question, and the next lesson answers it. Gödel's completeness theorem and his later incompleteness theorems do not contradict each other. They answer different questions.

Your turn. A system for propositional logic is sound and complete. A certain sentence has no proof in it. What can you conclude about that sentence's truth table, and which property did you use? Answer before going on.

By completeness, every tautology has a proof. This sentence has none, so it is not a tautology: at least one row of its truth table makes it false. The step used completeness. Soundness gives the reverse, that a sentence with a false row can have no proof.

You can now define completeness, explain how a closed refutation tree becomes a proof and an open one becomes a counterexample, and keep a complete logic apart from a complete theory.

## Key ideas
- A system is complete when every conclusion entailed by premises can be derived from them, the converse of soundness.
- A sound and complete system makes proving and entailing coincide, so syntax captures exactly what semantics requires.
- Post proved completeness for propositional logic in 1921, and Gödel proved it for first-order logic in his 1929 dissertation.
- A refutation tree shows the idea: every closed tree yields a proof and every finished open branch yields a counterexample, so no valid argument is left unprovable.
- A complete logic proves every valid sentence, while a complete theory proves either each sentence of its language or its negation, and the two are different properties.

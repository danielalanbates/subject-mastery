# Deriving Complex Proofs

In 1910, Alfred North Whitehead and Bertrand Russell published the first volume of Principia Mathematica, an attempt to derive mathematics from logic by explicit rules. Several hundred pages in, beside a proposition numbered fifty-four point four three, they remarked, in paraphrase, that once addition had been defined, it would follow that one plus one is two. The full derivation was completed only in the second volume, in 1912. The remark is often quoted as a joke about the book's length, but it carries a real lesson. Every one of those steps was small and checkable. The hard part of a long proof is not any single step; it is knowing which step to take. How do you find a path from premises to a conclusion when many rules apply at every line?

The answer is to work from both ends. Working forward means asking what the premises readily give: a conjunction can be simplified, a conditional whose antecedent you have can be fired by modus ponens. Working backward means starting from the goal and asking what rule could produce it, and what that rule would need. The needs become smaller goals, and you repeat the question until the backward chain meets the forward one. The main connective of the goal tells you where to begin. A goal joined by “and” comes from conjunction, so you need each part separately. A goal of the form “if, then” usually comes from conditional proof, so you assume its antecedent. A goal that appears inside a premise must be freed from that premise by the rule that matches the premise's main connective.

Here is a proof planned that way, with a made-up shipment. Let P stand for “the shipment left on Monday,” Q for “the shipment was held at customs,” and R for “the shipment arrives by Friday.”

Line one, a premise: P or Q.

Line two, a premise: not Q.

Line three, a premise: if P, then Q or R. The main connective is the conditional; “Q or R” is its consequent, taken whole.

The goal is “P and R.”

Step one: read the goal. Its main connective is “and,” so the last line will come by conjunction, and we need P and R each on a line of its own. Two smaller goals.

Step two: find P. P appears in line one as one option of a disjunction, and line two denies the other option. So line four is P, by disjunctive syllogism from lines one and two.

Step three: find R. R appears only inside line three, as part of the consequent. To free a consequent, we need modus ponens, which needs the antecedent, P, and we have it now. So line five is “Q or R,” by modus ponens from lines three and four. That is a disjunction with Q denied by line two, so line six is R, by disjunctive syllogism from lines five and two.

Step four: assemble. Line seven is “P and R,” by conjunction from lines four and six. In words: the shipment left on Monday and arrives by Friday.

Step five: look back at the plan. Line two was used twice, which is allowed; a line may be cited as often as it helps. Line four did double work, giving one half of the goal and letting modus ponens use line three. Finding a line that serves two purposes is often the key to a proof.

The usual mistake is to misread what a premise says, especially its main connective. A student who sees “not Q” on line two and Q inside line three may try modus tollens and write “not P.” That is invalid. Modus tollens needs the denial of the whole consequent, and the consequent of line three is “Q or R,” not Q. Denying Q does not deny “Q or R.” In fact the proof showed that P is true. Before applying any rule, say the premise aloud with its grouping: “if P, then Q or R” is a conditional whose consequent is a disjunction. Rules act on whole lines and whole parts, never on fragments.

There is rarely only one correct proof. Someone else might reach the same goal by a different order of steps. What matters is that each line cites a rule and earlier lines, and that every assumption is discharged by the end. A good proof is one a reader can check line by line without having to trust the writer.

Your turn. From a single premise, “if the bill passes, then taxes rise and services expand,” prove “if the bill passes, then services expand.” Use the backward question: the goal is a conditional, so what should you assume? Answer before going on.

Line one is the premise. Line two: the bill passes, a temporary assumption. Line three: taxes rise and services expand, by modus ponens from lines one and two. Line four: services expand, by simplification from line three. Line five: if the bill passes, then services expand, by conditional proof from lines two to four. The goal's main connective chose the method, the method chose the assumption, and each later line followed from what the line before it needed.

You can now plan a multi-step proof by working backward from the goal's main connective and forward from the premises, assemble it with every rule from this module, and catch a rule applied to a fragment of a line. Module four extends the same planning to conditional and indirect proof for harder goals.

## Key ideas
- A long proof is planned by working backward from the goal, asking which rule could produce it and what that rule needs, and forward from what the premises readily give.
- The main connective of the goal suggests the last step: conjunction for an and statement, conditional proof for an if then statement.
- To free a statement buried in a premise, use the rule that matches that premise's main connective, such as modus ponens for a conditional.
- From P or Q, not Q, and if P then Q or R, the line P and R follows in seven lines using disjunctive syllogism twice, modus ponens and conjunction.
- Modus tollens requires the denial of the whole consequent, so not Q does not license not P from if P then Q or R.

# Modus Ponens and Modus Tollens

In 1895 the journal Mind published a short dialogue by Lewis Carroll called “What the Tortoise Said to Achilles,” about a stubborn reasoner. The Tortoise accepts two premises from geometry, and accepts that if they are true the conclusion must be true, yet still declines to accept the conclusion. Achilles writes the conditional down as a further premise. The Tortoise accepts that too, and demands one more conditional saying that if all of those are true, the conclusion follows. The list of premises grows without end, and the conclusion never arrives. Carroll's puzzle has a precise answer, and it is the starting point of this module: a rule of inference is not another premise.

A premise is a claim put forward as true. A rule of inference is a license to write down a new line once certain lines are already written. The Tortoise kept turning the license into a claim, and a claim, however many times it is added, never moves anything. At some point a reasoner must simply apply the rule. This module builds proofs from such rules. A proof, also called a derivation, is a numbered sequence of lines. Each line is either a premise or follows from earlier lines by a rule, and beside each line we say which rule and which earlier lines it uses. The style of proof is called natural deduction, because its rules mirror ordinary careful reasoning.

The first two rules govern the conditional. Recall the names of its parts: the antecedent follows “if,” the consequent follows “then.”

Modus ponens, Latin for the mode that affirms: from “if P then Q” and P, write Q. Having the conditional and its antecedent, you may write its consequent.

Modus tollens, Latin for the mode that denies: from “if P then Q” and “not Q,” write “not P.” Having the conditional and the denial of its consequent, you may write the denial of its antecedent.

Why may we trust them? Because each is a valid form, as the truth tables of module two can show. For modus ponens, the only row where both “if P then Q” and P are true is the row where P and Q are both true, and there Q is true. For modus tollens, the only row where both “if P then Q” and “not Q” are true is the row where P and Q are both false, and there “not P” is true. A rule earns its place in a proof by being valid, so that true lines can only ever lead to true lines.

Here is a proof using both, built on a real case. In 1868 the House of Representatives impeached President Andrew Johnson, and the Senate held a trial. Let C stand for “Johnson was convicted by the Senate,” R for “Johnson was removed from office,” and S for “Johnson served out the full term.”

Line one, a premise: if C then R. The Constitution provides that a president convicted on impeachment shall be removed from office.

Line two, a premise: if S then not R. Anyone who served out the full term was not removed from office.

Line three, a premise: S. Johnson remained president until the term ended in March 1869.

Line four: not R. This follows by modus ponens from lines two and three, because line three is the antecedent of line two.

Line five: not C. This follows by modus tollens from lines one and four, because line four denies the consequent of line one.

The conclusion matches the record. In May 1868 the votes to convict fell one short of the two-thirds majority the Constitution requires. The proof did not need that fact; it reached the result from the three premises alone, and every line can be checked against its rule.

The usual mistake is to run either rule backward. From “if C then R” and R, it does not follow that C. From “if C then R” and “not C,” it does not follow that “not R.” Both moves are tempting, and both are invalid, because a conditional is false only when its antecedent is true and its consequent false. Knowing that the consequent is true, or that the antecedent is false, leaves the other part open. A milder case makes it plain. If a senator is expelled, the senator leaves the Senate. A senator left the Senate. Was the senator expelled? Not necessarily; senators also resign, retire and lose elections. Module four names these two errors and studies them. For now, remember the direction: modus ponens affirms the antecedent, modus tollens denies the consequent.

Your turn. From these premises, derive the conclusion that the year 2026 is not divisible by four hundred. Line one: if 2026 is divisible by four hundred, then it is divisible by one hundred. Line two: if 2026 is divisible by one hundred, then it is divisible by four. Line three: 2026 is not divisible by four. Which rule gives each new line? Answer before going on.

Line four: 2026 is not divisible by one hundred, by modus tollens from lines two and three. Line five: 2026 is not divisible by four hundred, by modus tollens from lines one and four. The second step works only because line four, which was a conclusion a moment ago, now serves as an earlier line. That chaining is how all longer proofs grow.

You can now state modus ponens and modus tollens, justify each by its truth table, write a numbered proof that cites a rule and lines for every step, and refuse the two backward moves that look like them.

## Key ideas
- A rule of inference licenses writing a new line from earlier lines, and Carroll's tortoise shows that turning the rule into one more premise never produces the conclusion.
- A proof is a numbered sequence of lines, each a premise or a line that follows from earlier lines by a named rule.
- Modus ponens: from if P then Q, and P, write Q.
- Modus tollens: from if P then Q, and not Q, write not P.
- Inferring the antecedent from the consequent, or the denial of the consequent from the denial of the antecedent, is invalid.

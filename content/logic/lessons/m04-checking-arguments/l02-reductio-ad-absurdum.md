# Reductio ad Absurdum

Does a heavy stone fall faster than a light one? Aristotle said yes. In Two New Sciences, published in 1638, Galileo's spokesman Salviati answers without appealing to any experiment. In paraphrase, he reasons like this. Suppose a heavy stone falls faster than a light one. Tie the two together. The light stone, falling more slowly, should hold the heavy one back, so the pair falls slower than the heavy stone alone. But the pair is heavier than the heavy stone, so it should fall faster. The supposition yields both results at once. Why does that settle anything about falling bodies?

The answer is a method of proof with a Latin name, reductio ad absurdum, reduction to absurdity. In formal logic it is called indirect proof. Module two called a statement a contradiction when it is false in every row of its truth table, so that no possible situation makes it true. The simplest kind, and the kind proofs aim for, is a statement joined to its own denial, such as Q and not Q. So if an assumption, together with premises we accept, leads by valid steps to a contradiction, then the assumption cannot be true along with those premises. It has to go.

Indirect proof is the second way to close a subproof, promised in module three. It comes in two forms. To prove "not P," assume P, derive a contradiction inside the subproof, then close the subproof and write "not P." To prove P, assume "not P," derive a contradiction, then close and write P. The second form works because "not P" and P are the only two options: if denying P is impossible, P is true.

Why is the rule valid? Take any situation in which the premises are true. If the assumption were also true there, every line of the subproof would be true too, since each follows by a valid rule. That includes the contradiction, which can never be true. So in that situation the assumption is false, and the conclusion of the indirect proof, its denial, is true. That is exactly what a valid step requires.

The method earns its keep on goals that the direct rules struggle to reach. Here is one, set in a made-up city. Let I stand for "the incumbent wins the mayoral race," C for "the challenger wins," and B for "the transit budget passes." Both candidates have pledged to pass it.

Line one, a premise: I or C.

Line two, a premise: if I then B.

Line three, a premise: if C then B.

The goal is B. No single rule gets there. Modus ponens needs I or C on a line of its own, and the premises never say which candidate wins. So assume the opposite of the goal.

Line four: not B, a temporary assumption for indirect proof.

Line five: not I. This follows by modus tollens from lines two and four.

Line six: not C. This follows by modus tollens from lines three and four.

Line seven: C. This follows by disjunctive syllogism from lines one and five.

Line eight: C and not C. This follows by conjunction from lines six and seven. The subproof has reached a contradiction.

Line nine: B. This follows by indirect proof from lines four to eight. The assumption is discharged, and line nine rests on the three premises alone.

Notice how the assumption helped. "Not B" was something to work with. It let modus tollens run on both conditionals, and from there the earlier rules did the rest. Whenever a goal seems unreachable, assuming its denial gives you one more line to use, and often that is the line you were missing.

The usual mistake is to blame the wrong claim. A contradiction shows only that the premises and the assumption cannot all be true together. Indirect proof rejects the assumption because the premises are accepted. If a premise is doubtful, the contradiction may count against it instead. Galileo's argument shows this. It rests on an unstated premise, that a slower body tied to a faster one slows it down, and a defender of Aristotle could try to deny that premise rather than give up the original view. A reductio is only as strong as the premises it holds fixed. The second mistake is to call an unwelcome result a contradiction. Showing that a view leads somewhere strange or unpopular is pressure, not proof. Indirect proof needs a statement and its denial, both derived inside the subproof.

Your turn. Module two found that the form "if P then Q; if P then not Q; therefore not P" is valid by truth table. Prove it instead by indirect proof, naming the rule for each line. Answer before going on.

Lines one and two are the premises. Line three: P, a temporary assumption for indirect proof, since the goal is "not P." Line four: Q, by modus ponens from lines one and three. Line five: not Q, by modus ponens from lines two and three. Line six: Q and not Q, by conjunction from lines four and five. Line seven: not P, by indirect proof from lines three to six. That is the truth-table result of module two, now reached by rules, and it is the skeleton of every reductio: a supposition that leads both to something and to its denial must be false.

You can now prove a claim by assuming its denial, derive a contradiction by the rules already known, discharge the assumption, and judge whether a reductio counts against the assumption or against a shaky premise.

## Key ideas
- A contradiction is false in every possible situation, and the kind a proof aims for is a statement joined to its own denial, such as Q and not Q.
- Indirect proof, also called reductio ad absurdum, proves not P by assuming P and deriving a contradiction, and proves P by assuming not P and deriving a contradiction.
- Indirect proof is valid because, where the premises are true, a true assumption would make the contradiction true, which is impossible.
- From I or C, if I then B, and if C then B, the line B follows in nine lines by assuming not B, using modus tollens twice, disjunctive syllogism and conjunction.
- A contradiction counts against the assumption only if the premises are accepted, which is why a reductio is only as strong as the premises it holds fixed.

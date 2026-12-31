# Valid Argument Forms

Every prime number greater than two is odd. Nine is odd. Therefore nine is a prime greater than two. Both premises are true and the conclusion is false, since nine is three times three. The fault lies in the shape of the argument, and that shape can be tested without knowing anything about primes.

An argument is a list of premises followed by a conclusion. It is valid when the premises cannot all be true while the conclusion is false. Validity depends on form alone: replace each simple statement by a letter and the verdict must not change. A valid argument with a false premise can still reach a false conclusion, and an argument that is valid with true premises is called sound. The test for validity is a truth table: keep only the rows where every premise is true, and check the conclusion there. A single row with true premises and a false conclusion makes the form invalid, and that row is a recipe for a counterexample.

Here is the worked case. Let P stand for "the number is a prime greater than two" and Q for "the number is odd". The opening argument has the premises "if P then Q" and "Q", and the conclusion "P". Step one: list the four rows, both true, P true and Q false, P false and Q true, and both false. Step two: keep the rows where both premises are true. The second premise needs Q true, which leaves rows one and three, and the conditional is true in both. Step three: read the conclusion. In row one, P is true. In row three, P is false. So row three has true premises and a false conclusion, and the form is invalid. It is called affirming the consequent. Step four: turn the bad row into a counterexample. It describes an odd number that is not a prime greater than two, and nine is exactly that. Step five: run the same test with the premises "if P then Q" and "not Q", and the conclusion "not P". The second premise needs Q false, which leaves rows two and four. Row two makes the conditional false, so it drops out. Row four has P and Q both false, and there the conclusion, not P, is true. No bad row survives, so this form is valid.

That valid form is modus tollens, a medieval Latin name meaning roughly the method of denying. If a number is a prime greater than two, it is odd. Twelve is not odd. So twelve is not a prime greater than two. Modus tollens is the contrapositive from the proof module put to work. Its partner is modus ponens, the method of affirming: if P then Q, and P, therefore Q.

Two more forms complete the standard list. Hypothetical syllogism chains conditionals: if P then Q, and if Q then R, therefore if P then R. The reason needs no table. In any row where P is true, the first premise forces Q to be true, and then the second forces R to be true, so "if P then R" never fails. If a number is divisible by twelve, it is divisible by six. If it is divisible by six, it is divisible by three. So if it is divisible by twelve, it is divisible by three. Disjunctive syllogism eliminates an option: P or Q, and not P, therefore Q. Every whole number is even or odd. Seventy-seven is not even. So seventy-seven is odd. In the third century BCE the Stoic logician Chrysippus already listed modus ponens, modus tollens and disjunctive syllogism among the basic forms he held needed no proof.

Each valid form has a look-alike fallacy, an invalid form that sounds similar. Affirming the consequent, from the opening, runs from "if P then Q" and "Q" to "P". It hides in everyday reasoning: if the new treatment works, the patient improves; the patient improved; so the treatment works. The patient may simply have recovered. Denying the antecedent runs from "if P then Q" and "not P" to "not Q". Its bad row has P false and Q true. Affirming a disjunct runs from "P or Q" and "P" to "not Q", forgetting that "or" is inclusive. A number is even or a multiple of three; it is even; so it is not a multiple of three. Six refutes it.

The usual mistake is to judge an argument by whether its conclusion is believable. If a number ends in zero, it is even. Thirty is even. So thirty ends in zero. The conclusion is true, and the argument still fails, because it is affirming the consequent. Put forty-four in place of thirty and the same form, with true premises, gives a false conclusion. One substitution with true premises and a false conclusion condemns it for good.

Your turn. If a number is divisible by six, then it is divisible by three. Nine is not divisible by six. So nine is not divisible by three. Which form is this, and is it valid? Answer before going on.

It is denying the antecedent, and it is invalid. Its bad row is the one where the hypothesis is false and the conclusion of the conditional is true, and nine fits it exactly: nine is not divisible by six, yet it is divisible by three.

You can now test any argument form with a truth table, name the four standard valid forms, and spot the three fallacies that imitate them. Every step of a written proof is meant to be one of these valid moves.

## Key ideas

- An argument is valid when no row of its truth table makes every premise true and the conclusion false, whatever the premises are about.
- Modus ponens goes from "if P then Q" and "P" to "Q", and modus tollens goes from "if P then Q" and "not Q" to "not P".
- Hypothetical syllogism chains "if P then Q" and "if Q then R" into "if P then R", and disjunctive syllogism goes from "P or Q" and "not P" to "Q".
- Affirming the consequent and denying the antecedent are invalid, because the row with P false and Q true defeats them.
- A true conclusion does not make an argument valid, and a valid argument with a false premise can reach a false conclusion.

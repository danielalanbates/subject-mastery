# Tautologies Contradictions and Contingencies

In Book Four of the Metaphysics, Aristotle called one principle the firmest of all: the same thing cannot both belong and not belong to the same subject at the same time and in the same respect. In the language of this module, the principle says that no statement is both true and false, and a truth table can show exactly what kind of statement that is. Some statements are true no matter what the world is like, some are false no matter what, and most depend on the facts. How do you tell which is which?

The answer comes from reading a finished truth table as a whole, rather than one row at a time. A tautology is a statement that comes out true in every row of its truth table. A contradiction comes out false in every row. A contingency, or contingent statement, is true in at least one row and false in at least one row. Since each row is a possible situation, a tautology is true in every possible situation, and its truth comes from its form alone. A contradiction can never be true, whatever happens. A contingent statement is true or false depending on which situation is the actual one.

Take Aristotle's principle. Let P stand for any statement, such as “the bridge is open.” The statement “P and not P” has two rows. When P is true, “not P” is false, so the conjunction is false. When P is false, the first part is false, so the conjunction is false again. False in both rows: a contradiction. Its denial, “not both P and not P,” flips each value and is true in both rows: a tautology. That is the principle of non-contradiction, written as a statement and confirmed by a table.

Tautologies have a curious feature. Because they are true in every situation, they rule out no situation, and so they tell you nothing about which situation you are in. Wittgenstein made the point with the weather: knowing that it is either raining or not raining tells you nothing about the weather. That is why a tautology can sound like a claim while saying nothing at all.

Here is a sentence that sounds informative and is not. “Either the senator voted for the bill, or, if the senator voted for it, the bill passed.”

Step one: name the parts. Let P stand for “the senator voted for the bill” and Q for “the bill passed.” The sentence is “P, or if P then Q.” The main connective is the “or”; the conditional is its second part. Two letters, so four rows.

Step two: compute the inner conditional, “if P then Q.” First row, P and Q both true: true. Second row, P true and Q false: this is the one case where a conditional is false. Third row, P false and Q true: true, because the antecedent is false. Fourth row, both false: true, for the same reason.

Step three: compute the main connective, “P, or if P then Q.” First row: P is true, so the disjunction is true. Second row: P is true, so the disjunction is true, even though the conditional failed. Third row: the conditional is true, so the disjunction is true. Fourth row: the conditional is true, so again the disjunction is true.

Step four: read the column. True in all four rows, so the sentence is a tautology.

Step five: see why. If the senator voted for the bill, the first part is true. If the senator did not, the conditional has a false antecedent and is true. Either way, the sentence holds. It sounds like a report about a vote, yet it would be true whatever the senator did and whatever the bill's fate.

The usual mistake is to confuse a statement that is true, or even certainly true, with a tautology. “Paris is the capital of France” is true, but it is contingent: there is a possible situation, a row, in which it is false, and history could have produced it. Whether a statement is a tautology is a question about its form, settled by the table, not about how sure we are of it.

There is a link here to the rest of the module. An argument is valid exactly when one particular conditional is a tautology: the conditional whose antecedent joins all the premises with “and” and whose consequent is the conclusion. A row that makes that conditional false is a row where every premise is true and the conclusion false, which is just what validity forbids. Lesson five uses that idea directly.

Your turn. Classify this statement: “if P then Q, and P, and not Q.” Is it a tautology, a contradiction or a contingency? Answer before going on.

It is a contradiction. First row: Q is true, so “not Q” is false, and the whole conjunction is false. Second row: P is true and Q false, so “if P then Q” is false, and the conjunction is false. Third and fourth rows: P is false, so the conjunction is false. False in every row. Notice what the statement describes: the conditional true, its antecedent true, and its consequent false. Because that combination is impossible, the pattern “if P then Q; P; therefore Q” can never lead from true premises to a false conclusion.

You can now classify any statement as a tautology, a contradiction or a contingency by reading its whole column, and explain why a tautology tells you nothing about the world.

## Key ideas
- A tautology is true in every row of its truth table, a contradiction is false in every row, and a contingency is true in some rows and false in others.
- The principle of non-contradiction appears in propositional logic as the tautology that not both P and not P, while P and not P is a contradiction.
- The sentence that the senator voted for the bill, or if the senator voted for it the bill passed, is a tautology, because it is true in all four rows.
- A true or well-known statement such as Paris is the capital of France is still contingent, because whether a statement is a tautology depends only on its form.
- An argument is valid exactly when the conditional from all its premises, joined by and, to its conclusion is a tautology.

# Determining Logical Equivalence

In January 2009, Hillary Clinton resigned from the United States Senate to become Secretary of State. The move was required. Article One, Section Six of the Constitution says that “no Person holding any Office under the United States, shall be a Member of either House during his Continuance in Office.” Commentators restate that rule in several ways. You cannot hold a federal office and sit in Congress at the same time. If you hold a federal office, you are not a member of Congress. If you are a member of Congress, you hold no federal office. Do these sentences really say the same thing, or only something close? Logic can settle the question exactly.

Two statements are logically equivalent when they have the same truth value in every row of a truth table, that is, in every possible situation. The test follows directly. Build one table that contains both statements, with the same rows, and compare their final columns. If the columns match in every row, the statements are equivalent. If they differ in even one row, they are not, and that row describes a situation in which one statement is true and the other false.

Equivalence matters because equivalent statements are interchangeable. Replacing a statement with an equivalent one, alone or inside a larger compound, never changes the truth value of anything. That freedom lets you rewrite a clumsy sentence in its clearest form, and later in this course it lets you rewrite a premise into the shape a rule of proof needs.

Here is the Constitution's rule tested.

Step one: name the parts. Let P stand for the statement that the person holds a federal office outside Congress, and let Q stand for the statement that the person is a member of Congress. The first wording, “you cannot do both,” is “not both P and Q.” The second wording is “if P then not Q.”

Step two: compute “not both P and Q” in the four rows. First row, P and Q both true: the conjunction is true, so its denial is false. In the other three rows at least one part is false, so the conjunction is false and its denial is true. The column reads false, true, true, true.

Step three: compute “if P then not Q.” First row: P is true and “not Q” is false, so the conditional has a true antecedent and a false consequent, and it is false. Second row: P is true and Q false, so “not Q” is true and the conditional is true. Third and fourth rows: P is false, so the conditional is true. The column reads false, true, true, true.

Step four: compare. The columns match in all four rows, so the two wordings are equivalent. Each is false in exactly one situation, the one the Constitution forbids: holding federal office while sitting in Congress.

Step five: test the third wording, “if Q then not P.” It too is false only when its antecedent, Q, is true and its consequent, “not P,” is false, which again is the first row. So all three wordings are equivalent, and so is a fourth, “either not P or not Q,” which is false only when both parts are false, the same single row. Four sentences, one claim. The table proves it, where intuition could only suggest it.

The usual mistake is to call two statements equivalent because they agree in the actual situation. Suppose it is true that the bill passed and true that the governor signed it. They agree today, but there are rows in which one is true and the other false: a bill can pass and then be vetoed. Agreement in one row is a fact about the world. Equivalence is agreement in every row, a fact about form. A second form of the mistake runs the other way: assuming that sentences with different connectives must differ. “Not both” and “if, then not” look nothing alike, yet they are equivalent. Only the table decides.

There is also a tie to the previous lesson. Two statements are equivalent exactly when the statement that each implies the other is a tautology. That is one more reason to be able to read a whole column at a glance.

Your turn. Someone paraphrases the rule this way: “If a person is not a member of Congress, then the person holds a federal office.” Is that equivalent to the original, “not both P and Q”? Answer before going on.

It is not. The paraphrase is “if not Q then P.” In the fourth row, where the person neither holds federal office nor sits in Congress, “not Q” is true and P is false, so the paraphrase is false, while the original is true. Most people are in that row: they hold no federal office and are not in Congress, and the Constitution has no complaint about them, but the paraphrase does. The two also differ in the first row, where the paraphrase is true and the original false. One differing row would have been enough to show they are not equivalent.

You can now test any two statements for equivalence by comparing their columns, explain why equivalent statements can replace each other, and find the row that shows two look-alike statements to be different. The next lesson uses whole tables to test arguments.

## Key ideas
- Two statements are logically equivalent when they have the same truth value in every row of a truth table.
- To test equivalence, compute both statements in the same rows and compare their columns, since a single differing row shows they are not equivalent.
- The Constitution's rule against holding federal office while sitting in Congress can be written as not both P and Q, as if P then not Q, or as if Q then not P, and all three are equivalent.
- Two statements that happen to agree in the actual situation are not thereby equivalent, because equivalence is agreement in every possible situation.
- Equivalent statements can replace each other anywhere without changing any truth value.

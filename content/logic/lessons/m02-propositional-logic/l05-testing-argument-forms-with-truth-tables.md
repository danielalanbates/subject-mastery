# Testing Argument Forms with Truth Tables

In the third century BCE, the Stoic logicians of Athens listed five patterns of argument that they treated as needing no proof, and called them indemonstrables. The third ran like this: not both the first and the second; the first; therefore not the second. Their stock example was that it is not both day and night; it is day; therefore it is not night. The Stoics took such patterns as starting points. With truth tables we can do something they could not: check a pattern mechanically, and catch the look-alikes that fail. How does a table decide whether an argument is valid?

Start with two ideas from earlier lessons. An argument is valid when no possible situation makes all its premises true and its conclusion false. And each row of a truth table is a possible situation. Put together, those give a procedure. Write the argument's form with sentence letters, so that it covers every argument with the same shape. Build one table with a column for each premise and one for the conclusion. Find every row in which all the premises are true. Then look at the conclusion in those rows. If it is true in every one of them, the form is valid. If even one of them has a false conclusion, the form is invalid, and that row is a counterexample: a situation the premises allow and the conclusion denies.

Here is the method applied to the Stoic pattern and to a tempting relative, using a made-up budget dispute. A city official says that the city cannot both cut the property tax and keep every library open. Let P stand for “the city cuts the property tax” and Q for “the city keeps every library open.” The shared premise is “not both P and Q.”

Step one: compute the shared premise. In the first row, P and Q are both true, so the conjunction is true and its denial is false. In the second, third and fourth rows, at least one part is false, so “not both P and Q” is true. Its column reads false, true, true, true.

Step two: test the Stoic form. The second premise is P, and the conclusion is “not Q.” P is true only in the first two rows, and the first premise is false in the first row. So the only row where both premises are true is the second: P true, Q false. In that row “not Q” is true. No row has true premises and a false conclusion, so the form is valid. In words: if the city cannot do both, and it does cut the tax, then it does not keep every library open.

Step three: test the look-alike. Same first premise, but now the second premise is “not P” and the conclusion is Q. “Not P” is true in the third and fourth rows, and the first premise is true in both. So there are two rows where both premises are true. In the third row, Q is true, so the conclusion is true. In the fourth row, Q is false, so the conclusion is false.

Step four: read the verdict. The fourth row is a counterexample, so the look-alike form is invalid. The row describes a city that neither cuts the tax nor keeps every library open. Both premises hold there, and the conclusion fails. Libraries can close for reasons that have nothing to do with taxes, and the premise “not both” never promised otherwise. It rules out doing both; it does not say that skipping one guarantees the other.

The usual mistake is to look in the wrong rows. In the first row of step two, the conclusion “not Q” is false, and a careless reader calls the Stoic form invalid. But in that row the first premise is false, so the row is not a situation the premises allow, and it is irrelevant. Only rows with every premise true can count for or against validity. A second mistake is to think an invalid form shows the conclusion is false. In the third row of step three, the conclusion was true. An invalid argument may have a true conclusion; it simply fails to guarantee it.

Your turn. Test this form: if P then Q; if P then not Q; therefore not P. Find the rows where both premises are true, and say whether the form is valid. Answer before going on.

It is valid. In the first row, P and Q are true, so “not Q” is false and the second premise fails. In the second row, P is true and Q false, so the first premise fails. In the third and fourth rows P is false, so both conditionals have false antecedents and both are true. Those are the only rows with both premises true, and in each of them “not P” is true. No counterexample exists. The form says that if P leads both to Q and to its denial, then P must be false, an idea that grows into the method of indirect proof in module four.

The method is complete for this part of logic: it gives a verdict on every argument built from these connectives. Its cost grows quickly. Three letters need eight rows, five need thirty-two, and ten need over a thousand. That is why the next module builds proofs, short chains of steps that each follow by a rule already known to be valid.

## Key ideas
- An argument form is valid exactly when no row of its truth table makes every premise true and the conclusion false.
- To test a form, find every row in which all the premises are true and check the conclusion in each of those rows.
- The Stoic form, not both P and Q; P; therefore not Q, is valid, because its only row with true premises has a true conclusion.
- The look-alike form, not both P and Q; not P; therefore Q, is invalid, because the row with P and Q both false makes the premises true and the conclusion false.
- Rows in which some premise is false are irrelevant to validity, and an invalid form can still have a true conclusion.

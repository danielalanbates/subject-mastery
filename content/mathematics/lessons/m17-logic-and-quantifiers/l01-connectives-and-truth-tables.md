# Connectives and Truth Tables

In 2017 a federal appeals court in Boston ruled on a handful of words in a Maine overtime law. The law exempted from overtime pay the "packing for shipment or distribution" of perishable foods. Dairy delivery drivers read that as one activity, packing, whether for shipment or for distribution, and they did not pack. Their employer, Oakhurst Dairy, read it as two activities, packing for shipment, or else distribution, and the drivers certainly distributed. The court found the wording ambiguous and sided with the drivers, and the dairy later settled for five million dollars. Logic cannot pick a reading for Maine, but it can say exactly where the two readings part company.

A proposition is a sentence that is either true or false. Connectives build larger propositions out of smaller ones, and in logic each connective is a truth function: the truth of the whole depends only on the truth of the parts, never on what the parts are about. "Not P" is true exactly when P is false. "P and Q" is true only when both parts are true. "P or Q" is true when at least one part is true, the inclusive or met in the proof module. "If P then Q" is false in one situation only, P true with Q false. "P if and only if Q", the biconditional, is true when P and Q have the same truth value, both true or both false. A whole number is divisible by six if and only if it is divisible by both two and three: for twelve both sides are true, and for nine both sides are false.

A truth table lists every combination of truth values for the letters, one combination to a row, with the value of the whole in each row. Two letters give four rows, and each new letter doubles the count, so three letters give eight. A connective of two letters is fixed completely by its four outputs, and each output is true or false. So there are two times two times two times two, which is sixteen, possible connectives of two letters.

Here is the worked case: does "if P then Q" say the same thing as "not P, or Q"? Step one: fix the order of the rows. Row one has P true and Q true, row two P true and Q false, row three P false and Q true, and row four P false and Q false. Step two: by definition, "if P then Q" is true, false, true, true down the four rows. Step three: "not P" flips P, so it is false, false, true, true. Step four: "not P, or Q" is true wherever either part is true. Row one has Q true, so true. Row two has both parts false, so false. Rows three and four have not P true, so true. The column reads true, false, true, true. Step five: compare. The two columns agree in every row, so the two sentences are logically equivalent, true in exactly the same situations.

Some propositions are true in every row. Such a proposition is a tautology, and "P or not P" is the simplest. A proposition false in every row is a contradiction, such as "P and not P". Two propositions are equivalent exactly when the biconditional joining them is a tautology, so the worked case found one: "if P then Q", if and only if, "not P, or Q".

Now the dairy. Let K stand for "the work is packing", S for "the packing is for shipment", and D for "the work is distribution". The drivers' reading is K, and the quantity S or D. The dairy's reading is the quantity K and S, or D. Take a driver who distributes but never packs, so K is false, S is false and D is true. Under the drivers' reading the first part is false, so the whole is false and no exemption applies. Under the dairy's reading the last part is true, so the exemption applies. Checking all eight rows shows the readings differ exactly when K is false and D is true, which describes the drivers precisely. Where the grouping falls decides the truth value, and in that case it decided the money.

Translating English needs a few rules. "But" is "and" with a note of contrast. "P unless Q" means "if not Q, then P", which is equivalent to "P or Q". "P if Q" means "if Q then P". And "P only if Q" means "if P then Q": the part after "only if" is the condition that must hold, so it is the conclusion.

The usual mistake is to read "only if" backwards. "X squared is nine only if x is three" says that if x squared is nine, then x is three. It is false, because x could be negative three. Turned around, "x is three only if x squared is nine" is true. The words "only if" mark a necessary condition, not a sufficient one.

Your turn. Is "if P then Q, or if Q then P" a tautology? Answer before going on.

It is. If Q is true, the first conditional is true, because its conclusion holds. If Q is false, the second conditional is true, because its hypothesis fails. Every row makes one of the two true. The result shows that the logical "if" records only truth values, not causes or connections, which is the price of making it a truth function.

You can now build the truth table of a compound proposition, test two sentences for equivalence, and translate English connectives without losing their grouping.

## Key ideas

- Each connective is a truth function, so the truth of "not P", "P and Q", "P or Q", "if P then Q" and "P if and only if Q" depends only on the truth of P and Q.
- With two letters a truth table has four rows, and there are exactly sixteen possible connectives of two letters.
- "If P then Q" and "not P, or Q" agree in all four rows, so they are logically equivalent.
- A tautology is true in every row and a contradiction is false in every row, and two propositions are equivalent exactly when their biconditional is a tautology.
- "P only if Q" means "if P then Q", which is why "x squared is nine only if x is three" is false.

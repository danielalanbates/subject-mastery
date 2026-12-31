# Building Truth Tables

In 1921 two quite different authors published the same device independently. The American mathematician Emil Post set it out in a journal paper, and Ludwig Wittgenstein used it in the work that appeared in English the next year as the Tractatus Logico-Philosophicus. Charles Sanders Peirce had sketched similar tables earlier, in unpublished notes. The device answers a practical question. When a compound statement depends on several atomic ones, how can you be sure you have considered every possible case? The answer is a truth table, and building one is a skill with exact steps.

A truth table lists every way of assigning true and false to the atomic statements in a compound, and gives the truth value of the compound in each case. Each case is called a row. Think of a row as one possible situation, not as a description of the actual world.

How many rows are needed? One atomic statement, P, can be true or false: two rows. Add a second statement, Q, and each of those two situations splits in two, because Q can be true or false in either: four rows. A third statement splits each of those four: eight rows. A fourth gives sixteen. Every new atomic statement doubles the count. The number depends only on how many different atomic statements there are, not on how long the compound is.

The rows should always come in the same order, so that none is missed or repeated. With two statements, the order is this. First row, P true and Q true. Second row, P true and Q false. Third row, P false and Q true. Fourth row, both false. The first letter stays true for the first half of the rows and false for the second half, while the last letter alternates every row. Then work from the inside out, computing the smallest parts first and the main connective last.

Here is a puzzle of the kind the logician Raymond Smullyan made famous in a book of 1978. On an island, every inhabitant is either a knight, who always tells the truth, or a knave, who always lies. You meet two inhabitants, Kit and Lee. Kit says, “Either I am a knave or Lee is a knight.” What are they?

Step one: name the atomic statements and count rows. Let P stand for “Kit is a knight” and Q for “Lee is a knight.” Then “Kit is a knave” is simply “not P.” Kit's statement is “not P, or Q.” Two letters, so four rows.

Step two: compute the innermost part, “not P,” in each row. In the first and second rows P is true, so “not P” is false. In the third and fourth rows P is false, so “not P” is true.

Step three: compute the main connective, the disjunction “not P, or Q.” First row: false or true, so true. Second row: false or false, so false, the only row where both parts fail. Third row: true or true, so true. Fourth row: true or false, so true.

Step four: apply the island's rule. A knight's statement is true and a knave's is false, so Kit's statement must be true exactly in the rows where P is true. First row: Kit is a knight and the statement is true, which fits. Second row: Kit is a knight but the statement is false, which a knight never says, so this row is ruled out. Third row: Kit is a knave but the statement is true, which a knave never says, so this row is out. Fourth row: again a knave making a true statement, so it is out.

Step five: read the answer and check it. Only the first row survives, so both Kit and Lee are knights. Check against the story: Kit, a knight, says that Kit is a knave or Lee is a knight. The second part is true, so the whole statement is true, as a knight's must be.

The usual mistake is to build rows by instinct rather than by the fixed pattern, and so to miss one. With two letters, people often write the case where both are true, the case where both are false, and one of the mixed cases, and stop at three. The missing row is exactly where a surprise can hide. The cure is mechanical: count the different atomic statements, double for each one, and fill the rows in the standard order.

Your turn. On the same island, Kit says, “We are both knaves.” What are Kit and Lee? Use the same four rows. Answer before going on.

Kit's statement is “not P and not Q.” First row: both parts false, so the statement is false, but Kit would be a knight, so the row is out. Second row: “not P” is false, so the conjunction is false, and again Kit would be a knight saying something false, so it is out. Third row: “not P” is true and “not Q” is false, so the statement is false, and Kit is a knave, so a false statement fits. Fourth row: both parts true, so the statement is true, but Kit is a knave, so it is out. Only the third row survives: Kit is a knave and Lee is a knight. A shortcut confirms it: a knight could never call itself a knave.

You can now count the rows a compound needs, list them in an order that misses none, and compute the compound's value row by row from the inside out. The next lesson reads a finished table as a whole.

## Key ideas
- A truth table lists every assignment of true and false to the atomic statements in a compound and gives the compound's value in each row.
- Each new atomic statement doubles the number of rows, so two letters need four rows and three letters need eight.
- Rows follow a fixed order, with the first letter true in the first half of the rows and the last letter alternating every row, so that none is missed.
- A compound is evaluated from the inside out, with the main connective computed last.
- In the knights and knaves puzzle where Kit says that Kit is a knave or Lee is a knight, only the row in which both are knights fits the island's rule.

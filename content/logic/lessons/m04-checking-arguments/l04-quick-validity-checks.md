# Quick Validity Checks

A truth table for an argument with five sentence letters has thirty-two rows, and most of them have a false premise and tell you nothing. How can a search look only where a counterexample could be? The Dutch logician Evert Beth published one answer in 1955, a method he called semantic tableaux. The idea was to test an argument by trying, step by step, to build a situation in which it fails, and to watch where the attempt breaks down. Textbooks later drew the method as a branching diagram and called it a refutation tree, or truth tree.

A refutation tree starts from the definition of validity. An argument is invalid exactly when its premises can all be true with its conclusion false. So the tree begins by writing every premise and the denial of the conclusion, one under another. These lines form the trunk. The tree then breaks each compound line into simpler pieces, following rules that list exactly the ways that line could be true. A line that can be true in only one way sends its pieces straight down the same path. A line that can be true in two ways splits the path into two branches.

The rules follow from the truth tables of module two. "P and Q" is true only one way, so write P and Q on the same path. "P or Q" is true if either part is true, so split: P on one branch, Q on the other. "If P then Q" is true when its antecedent is false or its consequent is true, so split into "not P" and Q. "Not both P and Q" splits into "not P" and "not Q." Three denials go straight down without splitting. The denial of "P or Q" gives "not P" and "not Q." The denial of "if P then Q" gives P and "not Q," because that is the one case where a conditional is false. And "not not P" gives P.

A branch closes when it contains some statement and its denial, counting every line from the trunk down to the tip of that branch. A closed branch describes an impossible situation. The verdict comes at the end. If every branch closes, there is no way for the premises to be true and the conclusion false, and the argument is valid. If some branch stays open after every compound line on it has been broken down, that branch describes a counterexample, and its simple statements give the truth values.

Here is a tree for a made-up trade argument. Let T stand for the tariff rises, I for imports fall, and L for the port lays off workers. The premises are "if T then I," "if I then L," and "not L." The conclusion is "not T."

Step one: write the trunk. Line one, "if T then I." Line two, "if I then L." Line three, "not L." Line four, the denial of the conclusion, which is "not not T."

Step two: use the rule that does not split. Line four gives line five, T.

Step three: break line one. It splits into a left branch with "not T" and a right branch with I. The left branch contains "not T" and also T, from line five, so it closes.

Step four: break line two on the right branch, the only one still open. It splits into "not I" and L. The branch ending in "not I" also contains I, so it closes. The branch ending in L also contains "not L," from line three, so it closes.

Step five: read the verdict. All three branches closed. No situation makes the premises true and the conclusion false, so the argument is valid. The tree needed five lines and two splits, where a table would need eight rows.

Step two shows a strategy: use rules that do not split before rules that do, because every split doubles the work beneath it.

The usual mistake is to close a branch with lines that sit on different branches. In step four, I on the right branch cannot close against "not T" on the left. Only lines on a single path, read from the trunk down, count against each other. A second mistake is to stop too soon. One closed branch proves nothing, and an open branch shows invalidity only once every compound line on it has been broken down, since an unbroken line might still close it.

Your turn. Test this argument with a tree. Either the mayor resigns or the council votes. Either the council does not vote or a new budget is drafted. So a new budget is drafted. Valid or not, and if not, what is the counterexample? Answer before going on.

Write R, V and B. The trunk is "R or V," "not V or B," and "not B." Split the first line into R and V. Under R, split the second line into "not V" and B. The B branch closes against "not B." The "not V" branch has R, "not V" and "not B," every compound line on it is broken down, and nothing clashes, so it stays open. Under V, both branches close, one with "not V" and one with B. One open branch means invalid. Read it off: the mayor resigns, the council does not vote, and no budget is drafted. Both premises are true and the conclusion is false.

You can now build a refutation tree, apply each connective's rule, close branches on a statement and its denial, and read a validity verdict or a counterexample from the finished tree.

## Key ideas
- A refutation tree begins with the premises and the denial of the conclusion and breaks each compound line into the ways it could be true.
- A conjunction, a denied disjunction, a denied conditional and a double denial go straight down one path, while a disjunction, a conditional and a denied conjunction split into two branches.
- A branch closes when a statement and its denial both appear on the path from the trunk to its tip.
- If every branch closes the argument is valid, and an open branch on which every compound line has been broken down gives a counterexample.
- Rules that do not split should be used before rules that split, because each split doubles the work beneath it.

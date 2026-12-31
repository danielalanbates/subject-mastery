# Structural Induction

Can "not p" be written using only "and" and "or"? Try a few. P and p is just p. P or p is just p. P and the quantity q or p is true whenever p is true. Every attempt seems to fail, but failed attempts prove nothing, since the formulas go on forever. The lesson on circuits showed that NAND gates alone can build anything. "And" with "or", it turns out, cannot even build "not". The proof needs induction, but not over numbers. It runs over the way formulas are built.

Many objects in mathematics and computing are defined by a recursive definition of a set: some starting elements, some rules for building new elements from old ones, and the understanding that nothing else belongs. For the formulas in question, every letter is a formula. And if F and G are formulas, then "F and G" and "F or G", each wrapped in brackets, are formulas. Nothing else is.

Structural induction proves that every element of such a set has some property. Show that each starting element has it. Then show that each rule preserves it: if the elements a rule is applied to have the property, so does the result. Why does that cover everything? Every element is built from starting elements by some finite number of rule applications. An element built in n applications comes from parts built in fewer, so strong induction on the number of applications finishes the argument. Structural induction is ordinary induction in disguise. What differs is the bookkeeping. There is no single "next" case, but one case for each rule. A rule may take two parts, and the hypothesis applies to both, whatever their sizes.

Here is the worked case. Step one: name the property. Call a formula safe if it comes out true when every letter in it is true. Step two: the starting elements. A single letter is true when every letter is true, so every letter is safe. Step three: the rule for "and". Suppose F and G are safe. When every letter is true, F is true and G is true, so "F and G" is true, and it is safe. Step four: the rule for "or". Suppose again that F and G are safe. When every letter is true, both are true, so "F or G" is true, and it is safe. Step five: every rule preserves safety, so by structural induction every formula built from letters with "and" and "or" is safe. Step six: draw the conclusion. "Not p" is false when p is true, so it is not safe. Any formula claimed to equal "not p" would have to be true when all its letters and p are true, while "not p" is false there. So no formula of "and" and "or" says "not p". Check the result on one example: p and the quantity q or p, with both letters true, is true and true, which is true.

The same method counts parts of trees. A full binary tree is either a single node, or a new root node joined to two full binary trees below it. A node with no children is a leaf, and a node with two children is internal. Claim: every full binary tree has exactly one more leaf than it has internal nodes. For the single node, there is one leaf and no internal nodes. For the building rule, suppose the left tree below has j internal nodes and so, by hypothesis, j plus one leaves, and the right tree has k internal nodes and k plus one leaves. The new root is internal and is not a leaf. So the new tree has j plus k plus one internal nodes, and j plus k plus two leaves, which is one more. The rule preserves the claim, so every full binary tree satisfies it.

Computer scientists use this every day, often without the name. Lists are defined as either empty or an item followed by a list. Programs are parsed into trees by the same kind of definition. A function that works through such a structure is proved correct by structural induction on the structure, one case for each way the structure can be built. Proof assistants, programs that check proofs, use it constantly.

The usual mistake is to leave out a rule. Suppose the proof of safety had checked "and" but not "or". It would then be a proof only about formulas built without "or". A structural induction needs one case for every starting element and every rule in the definition, and nothing less. A good habit is to write the definition down and tick off its clauses one by one.

Your turn. A knockout tournament has thirty-seven entrants, with byes allowed wherever the numbers do not pair up. How many matches are played? Answer before going on.

Thirty-six. Draw the bracket as a full binary tree: the entrants are the leaves and each match is an internal node, where two players meet and one goes on. The tree has one more leaf than internal nodes, so thirty-seven entrants mean thirty-six matches, whatever the shape of the bracket. A direct check agrees: every match eliminates exactly one player, and all but one player is eliminated.

You can now write a recursive definition of a set, prove a property of every element by structural induction, and see why a missing rule leaves the proof incomplete.

## Key ideas

- A recursive definition of a set gives starting elements, rules for building new elements, and the condition that nothing else belongs.
- Structural induction checks every starting element and shows that every rule preserves the property, and it reduces to ordinary induction on the number of building steps.
- Every formula built from letters with "and" and "or" is true when all its letters are true, so no such formula is equivalent to "not p".
- Every full binary tree has one more leaf than internal node, so a knockout tournament of thirty-seven entrants plays thirty-six matches.
- A structural induction that skips a building rule proves nothing about elements built with that rule.

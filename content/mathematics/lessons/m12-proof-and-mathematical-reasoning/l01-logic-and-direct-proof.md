# Logic, Implication and Direct Proof

Four cards lie on a table. Each has a letter on one side and a number on the other. You see E, K, four and seven. The rule to test is this: if a card has a vowel on one side, then it has an even number on the other. Which cards must you turn over to find out whether the rule is broken? The psychologist Peter Wason posed this puzzle in the 1960s, and most people who try it get it wrong. They turn the E and the four. The right answer is the E and the seven. Seeing why is the first step toward proof.

Mathematics is built from statements, sentences that are either true or false. "Seven is prime" is a true statement, while "is seven prime?" is a question, not a statement. Statements combine through three small words used in strict senses. "P and Q" is true only when both parts are true. "P or Q" is true when at least one part is true, including when both are, unlike the everyday "one or the other but not both". "Not P" is true exactly when P is false. The logic module treats these words in full.

The heart of a proof is the conditional statement, "if P, then Q". P is called the hypothesis and Q the conclusion. A conditional makes one promise: whenever P is true, Q is true. It is broken only by a case with P true and Q false. Now the cards. The E has a vowel, so an odd number on its back would break the rule, and it must be turned. The seven shows an odd number, so a vowel on its back would be exactly a true hypothesis with a false conclusion, and it must be turned too. The K has no vowel, so the rule promises nothing about it. The four cannot break the rule whatever is on its back, because the rule never said that only vowels go with even numbers.

That last point has a name. The converse of "if P, then Q" is "if Q, then P". It is a different statement and can be false when the original is true. "If a number is divisible by four, then it is even" is true, but its converse, "if a number is even, then it is divisible by four", fails at six. Turning the four card tests the converse. The contrapositive is "if not Q, then not P": if a number is odd, then it is not divisible by four. A conditional and its contrapositive are always true together or false together, because both forbid exactly the same situation, P true with Q false. Turning the seven card tests the contrapositive.

The number six is a counterexample, a single case where the hypothesis holds and the conclusion fails, and one counterexample is enough to show that a claim about every case is false. Showing that it is true takes a proof, since no pile of examples covers every case. The most common kind is a direct proof, which assumes the hypothesis and moves step by step, each step justified by a definition or an earlier result, until it reaches the conclusion. Two definitions are needed: an integer is even when it equals two times some integer, and odd when it equals two times some integer, plus one.

Now the worked case. Claim: if m and n are odd integers, then their product is odd. Step one: translate the hypothesis with the definition, using different letters for the two numbers. So m is two j plus one and n is two k plus one, where j and k are integers. Step two: multiply. The quantity two j plus one, times the quantity two k plus one, distributes to four j k plus two j plus two k plus one. Step three: take a factor of two out of the first three terms. The product is two times the quantity two j k plus j plus k, then plus one. Step four: the quantity two j k plus j plus k is an integer, because integers added and multiplied give integers. Call it s. Step five: the product is two s plus one, which is odd by definition. As a check, take three and five, so j is one and k is two. Then s is four plus one plus two, which is seven, and two times seven plus one is fifteen, which is three times five.

The usual mistake is to write both odd numbers with the same letter, as two k plus one and two k plus one. That quietly assumes the numbers are equal, so it proves only that the square of an odd number is odd. Different unknowns need different names. Its contrapositive says that if n squared is even, then n is even, and the next lesson needs exactly that.

Your turn. Take the statement: if a whole number ends in the digit five, then it is divisible by five. Give its converse and its contrapositive, and say which are true. Answer before going on.

The converse is: if a whole number is divisible by five, then it ends in five. It is false, and ten is a counterexample. The contrapositive is: if a whole number is not divisible by five, then it does not end in five. It is true, because it stands or falls with the original, which is true.

You can now separate a conditional from its converse, use its contrapositive, refute a claim with one counterexample, and write a short direct proof from definitions.

## Key ideas

- A conditional "if P, then Q" is false only when P is true and Q is false, which is why the seven card, not the four, must be turned in Wason's puzzle.
- The converse "if Q, then P" can be false when the original is true, as "every even number is divisible by four" fails at six.
- A conditional and its contrapositive "if not Q, then not P" are always true or false together, because they forbid the same case.
- One counterexample disproves a claim about every case, but only a proof can establish one.
- Writing odd numbers as two j plus one and two k plus one shows their product is two times the quantity two j k plus j plus k, plus one, which is odd.

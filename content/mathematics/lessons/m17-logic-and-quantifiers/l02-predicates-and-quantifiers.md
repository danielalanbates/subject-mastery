# Predicates and Quantifiers

"All that glisters is not gold," reads the scroll inside the golden casket in Shakespeare's The Merchant of Venice. Taken word by word, the line says that nothing which glitters is gold, and that is false, since gold glitters. Every audience hears the intended meaning: not everything that glitters is gold. The sentence holds an "all" and a "not", and English leaves the listener to decide which governs the other. Mathematics settles it with quantifiers.

A predicate is a sentence with a blank in it, a variable, which becomes a proposition once the blank is filled. "X is even" is neither true nor false until x is named. With x equal to four it is true, and with x equal to seven it is false. The universe of discourse is the collection the variable ranges over. It must be stated, because a sentence can be true over one universe and false over another.

A quantifier fills the blank in a different way, by speaking about every value at once. "For every x, x has the property" is a universal statement. It is true when each element of the universe has the property, and a single counterexample makes it false. "There exists an x with the property" is an existential statement. It is true when at least one element has the property, and that element is called a witness. A variable governed by a quantifier is bound. The stretch of the sentence a quantifier governs is its scope.

Negation moves through a quantifier by flipping it. "Not every x has the property" means "some x lacks it", because a universal claim fails exactly when one element fails. "There is no x with the property" means "every x lacks it". Shakespeare's intended meaning puts "not" outside the scope of "all": it is not the case that every glittering thing is gold, so some glittering thing is not gold. The word-by-word reading puts "not" inside: every glittering thing is not gold. Over the numbers one to five, "not every number is odd" is true, with two as the witness, while "every number is not odd" is false, since one is odd.

Here is the worked case. The universe is the whole numbers one to five, and the predicate is "x plus y equals six". Step one: take the statement "for every x, there exists a y such that x plus y equals six." Step two: test each x in turn. One pairs with five, two with four, three with three, four with two, and five with one. Every x has a partner, so the statement is true. Step three: swap the quantifiers, giving "there exists a y such that, for every x, x plus y equals six." Step four: test it. This time one y must work for all five values of x at once. If y is five, then x must be one, and x equal to two fails. Any choice of y works only for the single x that is six minus y. So the swapped statement is false. Step five: compare. The predicate, the universe and the two quantifiers are unchanged. Only their order moved, and true became false.

A game makes the order easy to hear. Read the quantifiers left to right as moves: "for every x" is your opponent choosing any x, and "there exists a y" is your reply. In the first statement you reply after seeing x, so your y may depend on it. In the swapped statement you must commit to y first, and it must beat every x your opponent might pick. That is why the version with "there exists" first is the stronger one. If one y works for every x, then certainly every x has a y, namely that same one. Take "x times y is even" on the numbers one to five. The y equal to two works for every x, so both orders are true. So swapping can keep the truth, but only one direction is guaranteed. Two quantifiers of the same kind, two "for every" or two "there exists", can always trade places.

Everyday speech blurs this. "Someone in this town has a birthday every day" means that for every day there is a person, not that one person has a birthday every day.

The usual mistake is to negate a nested statement by flipping only the first quantifier, or by forgetting to negate the predicate. The correct negation moves "not" inward, flipping each quantifier it passes and negating the predicate at the end. So the negation of the first statement is "there exists an x such that, for every y, x plus y is not six." A careless version, "there exist an x and a y with x plus y not six", cannot be right. On the numbers one to five it is true, since one plus one is two, yet the original is also true, and a statement and its negation are never true together.

Your turn. Enlarge the universe to the numbers one to six. Is "for every x, there exists a y such that x plus y equals six" still true? If not, name the x that shows it. Answer before going on.

It is now false, and x equal to six is the counterexample. Its partner would have to be zero, which is not in the universe. One x is enough, but for that x you must check every y.

You can now find a quantifier's scope, negate a nested statement and tell when order matters. "Every input has exactly one output", from the lesson on functions, is a nested statement too.

## Key ideas

- A universal statement is refuted by one counterexample, and an existential statement is proved by one witness.
- "Not every x has the property" means "some x lacks it", which is why "all that glisters is not gold" is meant as "some glittering things are not gold".
- On the numbers one to five, every x has a y with x plus y equal to six, but no single y works for every x.
- "There exists a y for every x" implies "for every x there exists a y", but not the other way round.
- To negate a nested statement, move "not" inward, flipping each quantifier and negating the predicate.

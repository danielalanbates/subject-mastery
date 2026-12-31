# Multiple and Nested Quantifiers

A saying is often credited to Abraham Lincoln, though no record from his lifetime shows that he said it. It runs: you can fool all the people some of the time, and some of the people all the time, but you cannot fool all the people all the time. The middle clause has two readings. It might mean that there are some people who can be fooled at every moment, a permanently gullible few. Or it might mean that at every moment there is somebody you can fool, though perhaps a different somebody each time. The words are the same; the claims are not. Which is stronger, and how can logic keep them apart?

Each reading uses two quantifiers, one over people and one over times. A statement with one quantifier inside the scope of another is said to have nested quantifiers. When both are universal, or both existential, their order makes no difference: "for every x, for every y" says the same as "for every y, for every x." When one is universal and the other existential, the order changes the meaning. Read a nested statement from left to right, as a sequence of choices. Each quantifier picks an object, and an existential choice made later may depend on the universal choices made before it.

Nested quantifiers need a predicate with two gaps, such as "x stops at y," which takes two objects in a definite order. The next lesson studies such relations in their own right. For now it is enough to read "x stops at y" as a sentence that becomes true or false once both gaps are filled.

One shorthand will help the ear. "For every ferry x" abbreviates "for every x, if x is a ferry, then," and "there is some port y" abbreviates "there is some y such that y is a port and." These are the patterns of the previous module, compressed.

Here is a small world, worked in steps. A made-up harbor has two ferries, Alder and Birch, and two ports, Cove and Dune. Alder stops at Cove and nowhere else. Birch stops at Dune and nowhere else.

Step one: the first statement. For every ferry x, there is some port y such that x stops at y. In words, each ferry stops somewhere. Check each ferry in turn. Alder stops at Cove, so a port exists for Alder. Birch stops at Dune, so a port exists for Birch. The statement is true. Notice that the port chosen was different for each ferry, and the statement allowed that.

Step two: the second statement, with the quantifiers swapped. There is some port y such that, for every ferry x, x stops at y. In words, some one port is served by every ferry. Check each port in turn. Cove fails, because Birch does not stop there. Dune fails, because Alder does not stop there. No port works, so the statement is false.

Step three: compare. The same words in a different order gave a true statement and a false one in the same world. So the two statements are not equivalent.

Step four: find the direction that does hold. Suppose some one port is served by every ferry. Then every ferry has a port it stops at, namely that one. So the second statement always implies the first. The reverse fails, as this world shows: each ferry having its own port does not give one port they share. In general, "there is some y such that for every x" implies "for every x there is some y," and never the other way around.

Apply that to the saying. "Some people can be fooled at every moment" has the existential first, and it implies "at every moment, someone can be fooled," which has the universal first. The first reading is the stronger claim.

The usual mistake is the move from the weaker reading to the stronger one, sometimes called the quantifier shift fallacy. Every person has a mother, so there is someone who is the mother of every person. Every event has a cause, so there is one cause of every event. The premise of each is "for every x there is some y," and the conclusion swaps the order. Step four shows why that inference is invalid. A related trap is trusting English word order. "A guard watches every door" suggests one guard for all the doors, yet "a parent signed every form" more likely means each form had its own parent's signature. English leaves the order to context, so a translation must decide it explicitly.

Your turn. In the same harbor, with Alder stopping only at Cove and Birch only at Dune, are these true or false? First: for every port y, there is some ferry x such that x stops at y. Second: there is some ferry x such that, for every port y, x stops at y. Answer before going on.

The first is true. Take each port in turn: Cove has Alder, and Dune has Birch. The second is false. Alder fails because it never stops at Dune, and Birch fails because it never stops at Cove. Once again the version with the existential quantifier first is the stronger one, and here it fails.

You can now read nested quantifiers as a sequence of choices, check them object by object in a small world, explain why swapping a universal and an existential changes the meaning, and say which order implies which.

## Key ideas
- Two quantifiers of the same kind can be swapped without changing the meaning, but a universal and an existential cannot.
- A nested statement is read left to right, and an existential choice may depend on the universal choices made before it.
- In a harbor where Alder stops only at Cove and Birch only at Dune, every ferry stops at some port is true, but some port is served by every ferry is false.
- There is some y such that for every x implies for every x there is some y, but the reverse inference is invalid.
- Moving from every event has a cause to there is one cause of every event is the quantifier shift fallacy, which swaps a universal and an existential.

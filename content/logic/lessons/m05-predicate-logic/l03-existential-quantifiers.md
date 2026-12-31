# Existential Quantifiers

Just before Christmas in 1938, a fishing trawler brought an odd blue fish into the harbor at East London, South Africa. Marjorie Courtenay-Latimer, curator of the town's small museum, saw that it was unusual and sent a sketch to the fish expert J. L. B. Smith. Smith recognized a coelacanth, a kind of fish known only from fossils and thought to have died out tens of millions of years earlier. One fish settled a scientific question: there were living coelacanths. A claim like that names no particular individual in advance, yet one individual is enough to prove it. How does logic say "there is some" precisely?

The tool is the existential quantifier, read aloud as "there is some x such that," or "for some x." Like the universal quantifier of the previous lesson, it binds a variable that ranges over the domain. "There is some x such that x is a coelacanth" is true when at least one object in the domain is a coelacanth, and false when none is. An object that makes the formula true is called a witness. One witness is enough, and more witnesses add nothing to the truth of the claim.

In logic, "some" means at least one, and possibly all. In conversation, "some guests enjoyed the dinner" often hints that others did not. That hint is not part of what the sentence states. If every guest enjoyed the dinner, the sentence is still true, perhaps oddly worded but not false. A speaker who means "some but not all" has to say so, and that adds a second claim.

Over a wide domain, an existential claim about a category takes a conjunction inside the quantifier, not a conditional. "Some fish alive in 1938 was a coelacanth" means there is some x such that x was alive in 1938 and x is a coelacanth. The witness must have both properties at once, which is exactly what "and" requires.

Here is the translation worked and tested in steps. Let the domain be animals. Let L stand for "was alive in 1938" and C for "is a coelacanth."

Step one: translate. "There was a living coelacanth in 1938" becomes: there is some x such that L of x and C of x.

Step two: find a witness. The fish landed at East London was alive when it was caught, and it was a coelacanth. For that object both parts are true, so the conjunction is true, and the existential statement is true.

Step three: test the tempting wrong version. "There is some x such that, if L of x, then C of x." Take a coelacanth that died millions of years ago. For that object the antecedent is false, so the conditional is true, and the existential statement is satisfied. Worse, take a crocodile that died in 1900: again a false antecedent, again a true conditional. The conditional version would come out true even if no coelacanth had survived. It says almost nothing.

Step four: say what would make the correct version false. Since one witness makes it true, refuting it means showing that no object has both properties, which requires checking the whole domain. Before December 1938, that was what scientists believed, and their belief rested on a search of the oceans that could never be complete. That asymmetry is built into the quantifier: an existential claim is proved by one object and refuted only by surveying all of them.

The pairing rule completes the one from the previous lesson. Universals over a category take a conditional, and existentials over a category take a conjunction. Each choice comes from the truth conditions. A conditional lets objects outside the category pass, which suits "every," where outsiders are irrelevant. A conjunction demands that one object meet both conditions, which suits "some," where the witness must be in the category.

The usual mistake is step three's error, the conditional inside an existential, and it is common because it mirrors the universal pattern that students have just learned. The reverse error is to put "and" inside a universal. Both slips have the same cure: ask which objects should make the claim true or false, and test the translation on an object outside the category. If an irrelevant object makes your existential claim true, or makes your universal claim false, the connective is wrong. A second mistake is to read "some" as "not all," and so to judge "some planets orbit the Sun" false because all of them do.

Your turn. Let the domain be the chemical elements. Translate "some metal is a liquid at room temperature," naming your predicates. Then say what single object would prove it, and what it would take to prove it false. Answer before going on.

Let M stand for "is a metal" and R for "is a liquid at room temperature." The translation is: there is some x such that M of x and R of x. Mercury is a witness, a metal that is liquid at room temperature, so the claim is true. To prove it false, you would have to show that every element fails at least one of the two conditions, which means checking them all. Notice that bromine, a liquid that is not a metal, does not help, because a witness must satisfy both parts of the conjunction.

You can now translate a claim of existence, explain why one witness proves it while refuting it takes a survey of the whole domain, keep "some" distinct from "not all," and choose the conjunction rather than the conditional inside an existential quantifier.

## Key ideas
- The existential quantifier, read there is some x such that, makes a statement that is true when at least one object in the domain satisfies the formula after it.
- In logic, some means at least one and possibly all, so a sentence about some members stays true if every member qualifies.
- An existential claim about a category takes a conjunction, as in there is some x such that x was alive in 1938 and x is a coelacanth.
- Putting a conditional inside an existential quantifier makes the claim true whenever any object lies outside the category, so it says almost nothing.
- An existential claim is proved by a single witness and refuted only by showing that no object in the domain qualifies, as the coelacanth landed in South Africa in December 1938 showed.

# Predicates Individuals and Domains

On the third of November 1957, the Soviet Union launched Sputnik 2 with a dog named Laika aboard, the first animal to orbit the Earth. On the thirty-first of January 1961, an American chimpanzee named Ham rode a Mercury capsule up into space and back down, a flight that never circled the planet. Now take two sentences: Laika orbited the Earth, and Ham orbited the Earth. Propositional logic must give them two unrelated letters, say P and Q, as if they had nothing in common. Yet they plainly share something: the same claim, made about two different animals. How can logic see inside a sentence and show what such sentences share?

The answer is to split an atomic sentence into two kinds of part. An individual constant, or simply a name, is a term that picks out exactly one object. Laika is a name; so is Ham. A predicate is the rest of the sentence, the part that says something about the object. In "Laika orbited the Earth," the predicate is "orbited the Earth." A predicate on its own is neither true nor false. It becomes a statement only when a name fills its gap. Predicates of this kind, with one gap, express properties. Predicates with two or more gaps express relations, which module six takes up.

Logicians write predicates with capital letters and names with small letters, and put the predicate first. Let O stand for "orbited the Earth," k for Laika and h for Ham. Then "Laika orbited the Earth" is written O of k, and "Ham orbited the Earth" is O of h. The shared letter O displays exactly what the two sentences share, and the different names display how they differ. Every connective from module two still works on these new atomic sentences. "Laika orbited the Earth and Ham did not" is "O of k, and not O of h."

There is one more piece. A name must pick out an object from some definite collection, and later, words like "every" and "some" will need to know what they range over. That collection is the domain of discourse, or simply the domain: the objects the discussion is about. Choosing a domain is part of setting up any translation, and it has consequences. Each predicate sorts the domain into the objects it is true of and the objects it is false of. The objects a predicate is true of are called its extension.

Here is a small model, worked in steps. Let the domain be three animals: Laika; Ham; and Enos, a chimpanzee who orbited the Earth twice on the twenty-ninth of November 1961. Use the names k, h and e for them, the predicate O as before, and D for "is a dog."

Step one: find each extension. The extension of O is Laika and Enos, the two that orbited. The extension of D is Laika alone.

Step two: evaluate "D of e." Enos is not in the extension of D, so the sentence is false.

Step three: evaluate "O of e, and not D of e." Enos is in the extension of O, so the first part is true. "D of e" is false, so its denial is true. Both parts are true, so the conjunction is true. In words: Enos orbited the Earth and is not a dog.

Step four: evaluate "if O of h, then D of h." Ham is not in the extension of O, so the antecedent is false, and by Philo's rule from module two the conditional is true.

Step five: change the domain. Add the fruit flies that rode a captured German V-2 rocket in 1947, often counted as the first animals sent into space. None of the four sentences above changes its truth value, because names keep pointing at the same objects. But the claim that everything in the domain is a mammal, true of the three-animal domain, is now false. The domain matters most for claims about all or some, which is where the next two lessons begin.

The usual mistake is to treat a description as a name. "A dog orbited the Earth in 1957" looks like "Laika orbited the Earth," but "a dog" does not pick out one particular object. Writing it as O of d, with d standing for "a dog," would claim something about a definite individual that the sentence never named. Sentences with "a," "some" or "every" need quantifiers, the tools of the next lessons, not names. A related slip is to give one name to two objects, or to let a name point outside the domain. Each name must pick out exactly one object, and that object must be in the domain.

Your turn. In the three-animal domain, is "D of e, or O of h" true or false? And how would you write "Ham is not a dog and did not orbit the Earth"? Answer before going on.

"D of e, or O of h" is false. Enos is not a dog, so the first part is false, and Ham did not orbit, so the second part is false, and a disjunction with both parts false is false. The second sentence is "not D of h, and not O of h." In this domain both parts are true, so the conjunction is true. Notice how the same two predicates, applied to different names, built every sentence in this lesson.

You can now split an atomic sentence into a predicate and a name, write it with the predicate first, find a predicate's extension in a domain, and evaluate compound sentences built from these parts.

## Key ideas
- An individual constant, or name, picks out exactly one object, and a predicate is the part of a sentence that says something about that object.
- A sentence such as Laika orbited the Earth is written with the predicate first, O of k, so that sentences sharing a predicate show what they share.
- The domain of discourse is the collection of objects under discussion, and every name must pick out an object in it.
- The extension of a predicate is the set of objects in the domain of which it is true, as Laika and Enos form the extension of orbited the Earth in the three-animal domain.
- A phrase such as a dog is not a name, because it picks out no particular object, so sentences with a, some or every need quantifiers.

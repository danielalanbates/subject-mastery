# Expressing Relations and Identity

Every horse is an animal, so every head of a horse is the head of an animal. Nobody doubts the inference. Yet in the nineteenth century the English logician Augustus De Morgan pointed out that the logic of his day, which still meant Aristotle's syllogistic, could not prove it. Its four forms relate one category to another, but "head of a horse" describes an object by how it stands to another object. What does a logic need in order to capture a claim like that?

It needs relations. A relation is a predicate with two or more gaps, each to be filled by a name or a variable. "x is a head of y" is a two-place relation. "x lies between y and z" is a three-place relation. A relation is written with a capital letter followed by its gaps in a fixed order, so H of x and y might be read "x is a head of y."

Order matters. H of x and y says that x is a head of y. H of y and x says that y is a head of x, which is a different claim and usually false. Some relations do not care about order: if Ottawa is in the same time zone as Toronto, Toronto is in the same time zone as Ottawa. Such relations are called symmetric. Most relations are not, and a translation must keep each object in its proper slot.

Here is De Morgan's inference translated in steps. Let the domain be animals and their body parts. Let R stand for "is a horse," A for "is an animal," and H for the relation "x is a head of y."

Step one: the premise. Every horse is an animal: for every x, if R of x, then A of x.

Step two: the phrase "x is a head of a horse." It says that some horse has x as its head: there is some y such that R of y and H of x and y. The existential sits inside, because the horse is described, not named.

Step three: the phrase "x is a head of an animal," in the same way: there is some y such that A of y and H of x and y.

Step four: the conclusion. For every x, if there is some y such that R of y and H of x and y, then there is some y such that A of y and H of x and y. In words: anything that is a head of some horse is a head of some animal.

Step five: see why it is valid. Take any object that is a head of some horse. That horse is an animal, by the premise. So the object is a head of an animal. The rules of this module make that a formal proof: assume that an arbitrary object is a head of a horse, instantiate the horse to a fresh name, apply the premise, generalize existentially, discharge the assumption, and generalize universally.

One relation is special enough to get its own rule: identity. "x is identical to y" means that x and y are one and the same object. In 1705 Edmond Halley argued that the bright comets seen in 1531, 1607 and 1682 were a single comet returning about every seventy-six years. In the language of logic he asserted an identity: the comet of 1607 is identical to the comet of 1682.

Identity licenses a rule called substitution of identicals, often credited to Leibniz: if b is identical to c, then whatever is true of b is true of c. Halley predicted that the comet of 1682 would return around 1758. By substitution, the comet of 1607 would return then too, and it did, reappearing at the end of 1758. Identity is not resemblance: similar comets share many properties, while identical comets share all of them, because there is only one.

Identity also lets logic count. "There are at least two moons" cannot be said with two existential quantifiers alone, because two variables may pick out the same object. It needs a clause saying the objects differ: x is not identical to y.

The usual mistake is to blur two jobs of the English word "is." In "Halley's comet is bright," "is" joins a name to a predicate: predication. In "the comet of 1607 is the comet of 1682," "is" joins two names: identity. Translate the first as a predicate applied to a name, and the second as the identity relation.

Your turn. Mars has two moons, Phobos and Deimos, discovered by Asaph Hall in 1877. Does "there is some x such that, there is some y such that, x is a moon of Mars and y is a moon of Mars" say that Mars has at least two moons? If not, repair it. Answer before going on.

It does not. Nothing stops x and y from picking out the same object, so the sentence would be true even if Mars had only Phobos. The repair adds distinctness: there is some x such that, there is some y such that, x is a moon of Mars and y is a moon of Mars and x is not identical to y. Now a single moon cannot satisfy it, and Phobos and Deimos together do. It does not rule out a third.

You can now translate statements with two-place and three-place relations, keep objects in their proper slots, express identity and use substitution of identicals, and count with the help of distinctness clauses.

## Key ideas
- A relation is a predicate with two or more gaps, such as x is a head of y, and the order of its gaps carries meaning.
- De Morgan's inference from every horse is an animal to every head of a horse is the head of an animal needs a relation, which Aristotle's categorical forms lack.
- A head of a horse is translated with an existential quantifier inside: there is some y such that y is a horse and x is a head of y.
- Identity says that two names pick out one object, and substitution of identicals lets whatever is true of b be asserted of c once b is identical to c.
- Saying there are at least two of something requires a clause that the two objects are not identical, because two variables can pick out the same object.

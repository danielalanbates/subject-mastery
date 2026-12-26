# Relations

Sets ignore order, yet mathematics needs order everywhere: the point three comma five is not the point five comma three. How can order be built out of sets? In 1921 the Polish mathematician Kazimierz Kuratowski gave the definition that became standard. Define the ordered pair x comma y to be the set whose two elements are the set containing x alone and the set containing both x and y. The first entry is the one that also appears alone. Swap the entries and you get a different set, unless x and y are equal. Once pairs are sets, connections between objects can be sets too.

The Cartesian product of two sets S and T, spoken "S cross T", is the set of all ordered pairs whose first entry comes from S and whose second entry comes from T. It is named after René Descartes, because the coordinate plane is the real line crossed with itself. If S has three elements and T has four, the product has twelve pairs, since each of three first entries can be followed by any of four second entries.

A relation from S to T is any subset of S cross T. A relation on a set S is a subset of S cross S. When the pair x comma y belongs to the relation, we say x is related to y. No formula or rule is required. A relation is simply a chosen collection of pairs, so it can be counted like any set. A set of four elements has four times four, or sixteen, ordered pairs, and a relation keeps or drops each pair. By the counting from the lesson on what sets are, there are two to the sixteenth, or 65,536, relations on a four-element set.

Four properties sort relations into useful kinds. A relation on S is reflexive when every element of S is related to itself. It is symmetric when, whenever x is related to y, y is also related to x. It is antisymmetric when x related to y and y related to x can happen together only if x and y are the same element: two different elements never point at each other both ways. It is transitive when x related to y and y related to z always force x related to z.

Here is the worked case: the relation "divides" on the set one, two, three, four. Step one: list the pairs. One divides everything, giving one comma one, one comma two, one comma three and one comma four. Two divides two and four. Three divides only three. Four divides only four. That is eight pairs out of the sixteen. Step two: reflexive? All four pairs of an element with itself are present, so yes. Step three: symmetric? One comma two is present, but two comma one is not, since two does not divide one. So no. Step four: antisymmetric? The only pairs whose reverses are also present are the pairs of an element with itself, so yes. Step five: transitive? One divides two and two divides four, and one comma four is present. In general, if x divides y then y is x times some whole number, and if y divides z then z is y times another, so z is x times the product of the two, and x divides z. So yes. Divisibility on these numbers is reflexive, antisymmetric and transitive, but not symmetric.

Compare two other familiar relations. Equality has all four properties: every number equals itself, equality runs both ways, numbers equal to each other are the same number, and equality passes along chains. Ancestry, on the set of all people, is not reflexive, since nobody is their own ancestor, and not symmetric. It is transitive, because an ancestor of your ancestor is your ancestor. And it is antisymmetric, for a subtler reason. Antisymmetry forbids two different people from each being an ancestor of the other. That never happens, so the rule is never broken. A rule whose condition never occurs holds automatically, just as the empty set is a subset of every set.

The usual mistake is to think "antisymmetric" means "not symmetric". The two are not opposites. Equality is both symmetric and antisymmetric. A relation can also be neither. On the set one, two, three, take the pairs one comma two, two comma one and two comma three. It is not symmetric, because two comma three is present while three comma two is not. It is not antisymmetric, because one and two point at each other both ways. Test each property on its own definition, not by contrast with another.

Your turn. On the set one, two, three, take the relation whose only pairs are one comma two and two comma one. Is it symmetric? Is it transitive? Answer before going on.

It is symmetric: each pair's reverse is present. It is not transitive. One is related to two and two is related to one, so transitivity would demand that one be related to one, and the pair one comma one is missing. The same reasoning shows that "is a sibling of" is not transitive: if Jordan is a sibling of Sam and Sam is a sibling of Jordan, transitivity would make Jordan a sibling of Jordan.

You can now treat a relation as a set of pairs and test each property, with a proof when it holds and one missing pair when it fails. Two combinations of these properties, reflexive, symmetric and transitive, and reflexive, antisymmetric and transitive, are important enough to need their own lesson.

## Key ideas

- Kuratowski's 1921 definition builds the ordered pair x comma y from sets as the set whose elements are the set containing x and the set containing x and y.
- The Cartesian product S cross T is the set of all ordered pairs with first entry from S and second from T, and it has the product of the two sizes as its size.
- A relation on S is any subset of S cross S, so a four-element set has two to the sixteenth, or 65,536, relations.
- Divides, on the numbers one to four, is reflexive, antisymmetric and transitive but not symmetric.
- Antisymmetric is not the opposite of symmetric: equality is both, and a relation can be neither.

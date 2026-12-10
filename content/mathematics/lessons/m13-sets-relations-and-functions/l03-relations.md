# Relations

When we say that two things are connected, what kind of mathematical object are we actually talking about? We might say that three is less than seven, that twelve is divisible by four, or that one person is the ancestor of another. In our previous lesson, we learned to combine sets by building new collections like the Cartesian product. The Cartesian product pairs every element from one set with every element from another set.

An ordered pair has a designated first entry and a second entry. Order matters here. The pair two comma five is different from the pair five comma two. A relation is nothing more and nothing less than a set of ordered pairs.

To be precise, a binary relation between a set S and a set T is a subset of their Cartesian product. Most often, we look at a relation on a single set S. This means we take a collection of ordered pairs where both the first and second elements come from S.

When the pair x comma y belongs to the relation, we say that x is related to y. For example, consider the set containing the numbers one, two, and three. On this set, the relation "is strictly less than" consists of three ordered pairs: one comma two, one comma three, and two comma three. The pair two comma one is absent, because two is not less than one. This framework turns intuitive connections into concrete mathematical sets.

Mathematicians classify relations using four fundamental properties. These properties are reflexivity, symmetry, antisymmetry, and transitivity.

The first property is reflexivity. A relation on a set S is reflexive if every element in S is related to itself. In terms of pairs, this means that for every element x in S, the pair x comma x must belong to the relation.

Consider equality on the integers. Every integer equals itself, so equality is reflexive. Divisibility on the positive integers is also reflexive, because any positive integer divides itself evenly. For example, seven divides seven, and fifty divides fifty. However, the relation "strictly less than" is not reflexive, because three is not less than three. Similarly, being a biological parent is not reflexive, because no person is their own parent.

The second property is symmetry. A relation is symmetric if whenever x is related to y, y is automatically related to x. The connection always runs both ways.

Equality is symmetric: if x equals y, then y equals x. Being a sibling is symmetric: if Jordan is Taylor's sibling, then Taylor is Jordan's sibling. By contrast, "strictly less than" fails symmetry completely. Two is less than five, but five is certainly not less than two. If the pair two comma five is in our relation, the reversed pair five comma two is not included.

The third property is antisymmetry. A relation is antisymmetric if whenever x is related to y and y is related to x, then x and y must be the exact same element. Put another way, two different elements can never point back and forth to each other. One-way relationships between distinct items are allowed, but two-way relationships are forbidden unless the items are identical.

The relation "less than or equal to" on the real numbers is antisymmetric. If x is less than or equal to y, and y is less than or equal to x, the only way both statements can be true is if x and y are identical.

Divisibility on the positive integers offers another clean example of antisymmetry. Suppose u and v are positive integers. If u divides v, then u must be less than or equal to v. If v also divides u, then v must be less than or equal to u. The only way both conditions hold simultaneously is if u equals v. Thus, divisibility on positive integers is antisymmetric.

Keep in mind that antisymmetric is not the simple opposite of symmetric. A relation can be both, neither, or one without the other. Equality satisfies both symmetry and antisymmetry. The ancestor relation is antisymmetric but not symmetric.

The fourth property is transitivity. A relation is transitive if whenever x is related to y and y is related to z, it follows that x is related to z. Think of this as stepping across a chain. If you can step from x to y, and then from y to z, transitivity guarantees a direct leap from x to z.

Equality is transitive: if x equals y and y equals z, then x equals z. Divisibility is also transitive: if two divides six, and six divides eighteen, then two divides eighteen. Ancestry is transitive as well, since your ancestor's ancestor is your ancestor. By comparison, being a biological parent is not transitive: your parent's parent is your grandparent, not your parent.

By testing whether a relation satisfies reflexivity, symmetry, antisymmetry, and transitivity, we uncover its underlying structure. A relation that is reflexive, symmetric, and transitive is called an equivalence relation. A relation that is reflexive, antisymmetric, and transitive is called a partial order. In our next lesson, we will explore equivalence relations and partial orders in detail, seeing how they sort objects into categories and arrange them into hierarchies.

## Key ideas

- A binary relation on a set is formally defined as a subset of the Cartesian product of that set with itself, consisting of ordered pairs.
- A relation is reflexive if every element is related to itself, and symmetric if relationships always run in both directions.
- A relation is antisymmetric if two distinct elements can never relate to each other in both directions, and transitive if a connection from x to y and y to z guarantees a direct connection from x to z.
- An equivalence relation is a relation that is reflexive, symmetric, and transitive, while a partial order is a relation that is reflexive, antisymmetric, and transitive.

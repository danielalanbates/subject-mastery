# Sets and Functions as a Language

Does the rule "double the number" have an inverse? On the real numbers, yes: halve the result. On the natural numbers, it depends on which outputs are allowed. If the outputs may be any natural number, then three is never produced, and halving three gives no natural number. If the outputs are only the even numbers, every one of them is produced exactly once, and halving undoes doubling perfectly. Questions like this need a precise language, and modern mathematics has one: sets, and functions between them. You have used both informally since the first module. This lesson makes them exact.

A set is a collection of objects, called its elements, where all that matters is which objects belong. Order and repetition do not count, so the set of two, three and five is the same set as five, three, two. A set can be given by listing its elements, or by a rule for membership, such as every integer greater than ten. "Seven is an element of the set of primes" is a statement, true or false, in the sense of the first lesson of this module. One set is a subset of another when every element of the first is also an element of the second. The natural numbers form a subset of the integers. Every set is a subset of itself. The empty set, which has no elements at all, is a subset of every set. In the language of conditionals, "if an object is in the empty set, then it is in the other set" has a hypothesis that is never true, so its promise is never broken.

Sets combine in three ways, and each matches a logical word. Fix a universal set, the whole collection under discussion. The union of two sets holds every element in at least one of them, which matches "or". The intersection holds the elements in both, which matches "and". The complement of a set holds every element of the universal set that is not in it, which matches "not".

Here is a worked case. Let the universal set be the whole numbers from one to ten. The evens are two, four, six, eight and ten. The primes are two, three, five and seven. Step one: the union of the evens and the primes is two, three, four, five, six, seven, eight and ten, eight elements. Step two: the intersection is the single number two, the only even prime. Step three: the complement of the primes is one, four, six, eight, nine and ten. Step four: check the union by counting. Five evens plus four primes is nine, but the union has eight, because two was counted in both. Five plus four minus one is eight, the same overlap correction as the addition rule for probability. Step five: check the complement. Four primes plus six non-primes is ten, the whole universal set.

Now functions, said exactly. A function from a set X to a set Y assigns to every element of X exactly one element of Y. The set X is the domain, as in the functions module, and Y is the codomain, the set where outputs are allowed to land. The range is the set of outputs actually produced, and it can be smaller than the codomain. A function is one-to-one when different inputs always give different outputs. It is onto when every element of the codomain is the output of at least one input. A function that is both pairs the two sets off perfectly, and exactly such a function has an inverse, as the lesson on inverse functions found with its horizontal line test.

Both properties are proved the way the earlier lessons of this module prove things. To show one-to-one, assume two outputs are equal and deduce that the inputs are equal. For doubling, if two m equals two n, then m equals n. To show onto, take any element of the codomain and produce an input that reaches it. To show either property fails, one counterexample is enough. Squaring, from the integers to the integers, is not one-to-one, because three and negative three both give nine. It is not onto either, because two is not the square of any integer.

The usual mistake is to judge onto from the formula alone and forget the codomain. Doubling from the natural numbers to the natural numbers is not onto, since three is missed. Doubling from the natural numbers to the even natural numbers is onto. Same formula, different functions, as the opening showed. A related slip confuses an element with a subset: the number two is an element of the primes, while the set whose only element is two is a subset of the primes.

Your turn. Consider cubing, from the integers to the integers. Is it one-to-one? Is it onto? Answer before going on.

It is one-to-one. Cubing keeps order, so a larger integer always has a larger cube, negatives included, and two different integers cannot share a cube. It is not onto, because two is not a cube: one cubed is one and two cubed is eight, with nothing in between. On the real numbers, cubing is both, since the cube root of two is an input that reaches two.

You can now read and write the basic statements of set language, compute unions, intersections and complements, and decide, with proof, whether a function is one-to-one or onto. The module on sets, relations and functions builds on exactly this vocabulary.

## Key ideas

- A set is determined only by which elements belong, and one set is a subset of another when every element of the first belongs to the second.
- Union, intersection and complement match the logical words or, and, and not.
- Within the numbers one to ten, the evens and the primes have union of eight elements and intersection containing only two.
- A function from X to Y gives every element of X exactly one output in Y; it is one-to-one if different inputs give different outputs and onto if every element of Y is reached.
- Whether a function is onto depends on its codomain: doubling is onto the even natural numbers but not onto all natural numbers.

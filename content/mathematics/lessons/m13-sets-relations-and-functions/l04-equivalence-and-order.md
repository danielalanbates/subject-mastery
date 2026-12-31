# Equivalence and Order

The first of January 2027 is a Friday. What day of the week is the hundredth day after it? The days of the week repeat every seven, and one hundred is fourteen sevens with two left over, so the answer is two days after Friday: Sunday, the eleventh of April. As far as weekdays are concerned, a shift of one hundred days is the same as a shift of two. This lesson makes that kind of sameness exact, and then does the same for one thing coming before another.

From the lesson on relations, an equivalence relation is one that is reflexive, symmetric and transitive. On the integers, call m related to n when m minus n is a multiple of seven. This is clock arithmetic on a seven-hour clock. It is reflexive, because m minus m is zero, which is seven times zero. It is symmetric, because if m minus n is seven times some integer, then n minus m is seven times the negative of that integer. It is transitive, because two differences that are multiples of seven add up to a multiple of seven.

The equivalence class of an element is everything related to it. The class of zero is every multiple of seven, negative seven, zero, seven, fourteen and so on. The class of two is negative five, two, nine, sixteen and so on. There are exactly seven classes, one for each remainder on division by seven, and they are the seven days of the week.

Classes never partly overlap, and the reason uses all three properties. Suppose some element z lies in the class of x and also in the class of y. Then x is related to z and y is related to z. By symmetry, z is related to y, and by transitivity, x is related to y. Now anything related to y is related to x, and the other way round, so the two classes are the same set. Two classes are therefore either identical or share nothing. By reflexivity, every element sits in its own class, so the classes cover the whole set. A collection of non-empty pieces that cover a set without overlapping is called a partition. Every equivalence relation partitions its set, and every partition gives an equivalence relation: "is in the same piece as".

Fractions are built the same way. Take pairs of integers whose second entry is not zero, and relate m comma n to p comma q when m times q equals n times p. The pair one comma two is related to three comma six, because one times six and two times three are both six. A rational number, such as one half, is a whole equivalence class of such pairs.

Now change one property. A partial order is a relation that is reflexive, antisymmetric and transitive. "Less than or equal to" on numbers is one, and so is "divides" on the positive integers. The difference is that a partial order may leave two elements incomparable: neither four nor six divides the other.

A partial order on a small set can be pictured as a Hasse diagram, named after the German mathematician Helmut Hasse. Each element is a dot, larger elements sit higher, and a line joins two elements only when one is directly above the other with nothing in between. Lines that transitivity would supply are left out.

Here is the worked case: the Hasse diagram of the divisors of twelve, ordered by "divides". The divisors are one, two, three, four, six and twelve. Step one: at the bottom is one, which divides everything. Step two: on the next level are two and three, each joined to one below it. Step three: above them are four and six. Four is joined to two. Six is joined to both two and three. Step four: at the top is twelve, joined to four and to six. Step five: count the lines. There are seven, and no line runs from two straight to twelve, because the path through four already shows that two divides twelve.

The greatest element of a partial order is one that every element is below or equal to. A maximal element is one with nothing strictly above it. In the divisors of twelve, twelve is both. Now remove twelve. In what is left, one, two, three, four and six, the elements four and six are both maximal, since nothing remaining lies above either. But there is no greatest element, because four and six are incomparable.

The usual mistake is to treat "maximal" as another word for "greatest". A greatest element must sit above every other element, so there is at most one. A maximal element only needs nothing above it, and there can be several. With "less than or equal to" on numbers, every two elements are comparable, so the two ideas coincide, which is why intuition merges them.

Your turn. Order the set two, three, four, five, six by "divides". Which elements are maximal, which are minimal, and is there a greatest or a least element? Answer before going on.

The maximal elements are four, five and six. Two divides four and three divides six, so neither is maximal. The minimal elements are two, three and five, since nothing else in the set divides them. Five is both maximal and minimal, because it is comparable with nothing else. There is no greatest element and no least one.

You can now prove that a relation is an equivalence, find its classes, and read a partial order's diagram for maximal, minimal, greatest and least elements.

## Key ideas

- An equivalence relation is reflexive, symmetric and transitive, and its classes partition the set into pieces that are either identical or disjoint.
- Relating integers whose difference is a multiple of seven gives seven classes, one per remainder, which is why the hundredth day after a Friday is a Sunday.
- A rational number is an equivalence class of integer pairs, with m comma n related to p comma q when m times q equals n times p.
- A partial order is reflexive, antisymmetric and transitive, and it can leave elements incomparable, as four and six are under "divides".
- A greatest element lies above every element and is unique, while a maximal element merely has nothing above it, so a set can have several maximal elements and no greatest.

# Combining Sets

Which whole numbers from one to twelve are not even or a multiple of three? Said aloud, the question has two readings. If "not" covers the whole phrase, the answer is the numbers that are neither: one, five, seven and eleven. If "not" covers only "even", the answer is every odd number together with six and twelve, eight numbers in all. Set language removes it, with operations whose rules are exact, and this lesson's main result says precisely how "not" passes through "and" and "or".

The lesson on sets as a language introduced union, intersection and complement, matching "or", "and" and "not". One more operation is needed. The difference of two sets, spoken "S minus T", holds the elements of S that are not in T. It is the same as the intersection of S with the complement of T, which is "in S and not in T".

Fix the universal set as the whole numbers from one to twelve. Call the even numbers E: two, four, six, eight, ten and twelve. Call the multiples of three T: three, six, nine and twelve. Then E minus T is two, four, eight and ten, the even numbers that are not multiples of three. T minus E is just three and nine. These are different sets, so for difference, order matters.

Now picture a Venn diagram, a drawing introduced by the English logician John Venn in 1880. A rectangle stands for the universal set. Inside it, two circles overlap: E on the left and T on the right. The two circles cut the rectangle into four regions. There is the part of E outside T, the lens where the circles overlap, the part of T outside E, and the space outside both circles. Every element lands in exactly one region. The regions never share an element, so their sizes can simply be added.

Here is the worked case: sort the twelve numbers into the four regions. Step one: the overlap holds numbers that are both even and multiples of three, which are six and twelve. Step two: E outside T holds two, four, eight and ten. Step three: T outside E holds three and nine. Step four: outside both are one, five, seven and eleven. Step five: check. Two plus four plus two plus four is twelve, so every number has been placed exactly once.

Every combination of E and T is now a set of whole regions. The union is the first three regions, two plus four plus two, which is eight numbers. Adding the sizes of E and T instead gives six plus four, which is ten, because six and twelve were counted once in each circle. That is the overlap correction from the probability lesson, and the regions explain it: count disjoint pieces, and nothing is counted twice.

The complement of the union is the outside region: one, five, seven and eleven. Now compute it a second way. The complement of E is the odd numbers, one, three, five, seven, nine and eleven. The complement of T is everything except the multiples of three: one, two, four, five, seven, eight, ten and eleven. Their intersection, the numbers on both lists, is one, five, seven and eleven. The same four numbers. This is the first of De Morgan's laws, named for the nineteenth-century English logician Augustus De Morgan: the complement of a union is the intersection of the complements.

The proof is a chain of equivalent statements about a single element. An element lies outside the union exactly when it lies in neither set. It lies in neither set exactly when it is outside the first and outside the second. And that holds exactly when it is in both complements. Each step works in both directions, so the two sets have the same elements and are equal, by the two-direction test from the lesson on what sets are. The second law follows by the same kind of chain: the complement of an intersection is the union of the complements. An element fails to be in both sets exactly when it misses at least one of them.

The usual mistake is to push "not" inside a union and leave the "or" alone, writing the complement of E or T as "not E, or not T". On our numbers that union of complements is every number except six and twelve, ten numbers, not four. "Not" never passes through on its own. As it enters, "or" turns into "and", and "and" turns into "or". That is the gap between the two readings of the opening question.

Your turn. With the same E and T, list the numbers that are not both even and a multiple of three. Then list the numbers that are odd or not a multiple of three, and say whether the two lists agree. Answer before going on.

Both lists hold ten numbers: every number from one to twelve except six and twelve. The first list is the complement of the intersection, which removes only the overlap region. The second is the union of the complements: the six odd numbers, plus the even numbers that are not multiples of three, which are two, four, eight and ten. They agree, as the second law says.

With three sets, a Venn diagram has eight regions, one for each pattern of in or out across the three sets, two to the third, just as a three-element set has eight subsets. You can now take differences, sort elements into disjoint regions, and carry "not" through "and" and "or" by swapping one for the other.

## Key ideas

- The difference S minus T holds the elements of S not in T, equals the intersection of S with the complement of T, and changes when the order is reversed.
- Two overlapping sets split the universal set into four regions that share no elements, so counting by regions never counts anything twice.
- De Morgan's laws say the complement of a union is the intersection of the complements, and the complement of an intersection is the union of the complements.
- Among the numbers one to twelve, those neither even nor a multiple of three are one, five, seven and eleven.
- A Venn diagram of three sets has eight regions, one for each pattern of in or out.

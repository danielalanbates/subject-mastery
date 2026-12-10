# Combining Sets

Imagine organizing a campus directory. Some students take Spanish, some take computer science, and some take both. To find the total number of students enrolled in at least one course, you cannot simply add the two roster counts. That would count every student enrolled in both courses twice. To manage collections of data without duplication or omission, discrete mathematics relies on precise rules for combining sets.

In set theory, a set is an unordered collection of distinct elements. When analyzing sets, we begin with a universal set, which we call set U. The universal set is the grand pool containing every object relevant to our discussion. Inside this universe, we can isolate collections such as set S and set T, and combine them using four fundamental operations.

The first operation is the union. The union of set S and set T contains every element that belongs to set S, or to set T, or to both. In mathematics, the word "or" is always inclusive unless stated otherwise. For example, let our universal set contain the whole numbers from one through six. Suppose set S contains the numbers one, two, and three, while set T contains three, four, and five. The union of set S and set T is the set containing one, two, three, four, and five. The number three appears only once, because sets never store duplicate elements.

The second operation is the intersection. The intersection of set S and set T gathers only the elements shared by both sets. In our example, the intersection of set S and set T contains only the single number three. If two sets share no members at all, such as the collection of even integers and the collection of odd integers, their intersection has no elements. We call a collection with no elements the empty set, and when the intersection of two sets is the empty set, we call those sets disjoint.

This distinction explains why combining set sizes requires care. Set S has three members and set T has three members, giving a sum of six. Yet their union contains only five members, because the shared number three was counted in both sets. To find the size of the union, we add the size of set S to the size of set T and subtract the size of their intersection: three plus three minus one equals five. Subtracting the intersection removes the duplicate count.

The third operation is set difference, or the relative complement. The difference of set S minus set T contains all elements that belong to set S but do not belong to set T. In our example, removing the shared number three leaves set S minus set T with the numbers one and two. Unlike addition, set difference is not commutative: the order of the sets matters. If we compute set T minus set S instead, we remove the number three from set T, leaving four and five. Because the set containing one and two is not equal to the set containing four and five, set S minus set T does not equal set T minus set S.

The fourth operation is the absolute complement. The complement of set S contains every element in the universal set that is not in set S. In our universe of numbers from one through six, the complement of set S contains four, five, and six. This operation reveals two extreme cases. The complement of the universal set is the empty set, because nothing in the universe lies outside the universe. Conversely, the complement of the empty set is the universal set itself, because every element lies outside a collection that contains nothing.

These operations interact through two foundational principles called De Morgan's laws, named after the nineteenth-century mathematician Augustus De Morgan. The first law states that the complement of a union is the intersection of the individual complements. If an element is not in the union of set S and set T, it belongs to neither set. Because it is outside set S and simultaneously outside set T, it must belong to both of their complements, placing it in their intersection.

De Morgan's second law states that the complement of an intersection is the union of the individual complements. If an element is not in the intersection, it does not belong to both sets at once. Therefore, it must fail to belong to at least one of them. That means it belongs to the complement of set S, or the complement of set T, or both, which places it in the union of their complements.

Now that we can combine, subtract, and invert collections of objects, we are ready to examine how members of one set pair with members of another. That study of pairings leads directly to relations, the subject of our next lesson.

## Key ideas

- The union of two sets contains all elements belonging to either set or to both, while the intersection contains only the elements shared by both.
- Adding the sizes of two sets counts their intersection twice, which requires subtracting the size of the intersection to determine the size of the union.
- Set difference is not commutative because removing the elements of set T from set S produces a different collection than removing the elements of set S from set T.
- The complement of the universal set is the empty set, and the complement of the empty set is the universal set.
- De Morgan's laws establish that the complement of a union is the intersection of the individual complements, and the complement of an intersection is the union of the individual complements.

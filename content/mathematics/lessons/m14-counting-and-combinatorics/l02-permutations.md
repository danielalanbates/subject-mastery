# Permutations

Imagine eight sprinters settling into their starting blocks for the final heat of an Olympic sprint. When the race finishes, three of those runners will stand on the podium to receive gold, silver, and bronze medals. Does the order in which they cross the finish line matter? It certainly does to the athletes. Finishing first for gold is completely different from finishing third for bronze. In combinatorics, whenever we arrange items and the sequence or position of those items determines distinct outcomes, we call that ordered arrangement a permutation.

Permutations build directly on the product rule of counting. The product rule states that if one task can be done in m ways and a second independent task can be done in n ways, the two tasks together can be done in m times n ways. Suppose we want to line up five distinct books on a shelf. For the first spot on the left, we have five choices. Once that book is placed, four choices remain for the second spot, then three for the third, two for the fourth, and one for the last spot.

Multiplying these together gives five times four times three times two times one. Five times four is twenty. Twenty times three is sixty. Sixty times two is one hundred twenty, and one hundred twenty times one is one hundred twenty. So, there are one hundred twenty possible linear arrangements for five books.

This descending product of successive integers occurs so often that mathematics gives it a dedicated name and symbol: the factorial. For any positive integer n, we write n followed by an exclamation mark, pronounced n factorial, to denote the product of every integer from n down to one. For example, four factorial is four times three times two times one, which equals twenty-four. Five factorial is five times four times three times two times one, which equals one hundred twenty.

By convention, zero factorial equals one. This is not an arbitrary quirk. An empty product defaults to one, and defining zero factorial as one ensures that our counting formulas remain consistent when selecting zero items from a set, reflecting the single way to arrange an empty set.

Now consider our eight sprinters, but this time we care only about the top three medalists. How many different podium finishes are possible? For the gold medal, there are eight contenders. Once gold is decided, seven runners remain eligible for silver, and after silver, six remain for bronze. By the product rule, the number of distinct outcomes is eight times seven times six. Eight times seven is fifty-six, and fifty-six times six equals three hundred thirty-six.

Notice what happened algebraically: we started calculating eight factorial, but stopped after three factors because only three positions were filled. In general, the number of permutations of n distinct objects chosen k at a time is given by n factorial divided by the quantity n minus k factorial. In our race, n is eight and k is three. Eight factorial divided by the quantity eight minus three factorial simplifies to eight factorial divided by five factorial. The product five times four times three times two times one cancels out, leaving eight times seven times six, which equals three hundred thirty-six.

What happens if the objects we arrange are not all distinct? Consider forming six-letter words from the letters in PEPPER. PEPPER contains six letters: three P's, two E's, and one R. If all six letters were distinct, there would be six factorial, or seven hundred twenty, unique arrangements. However, swapping two identical P's creates no visible difference. To correct for overcounting, we divide by the number of ways identical items rearrange among themselves. The three P's rearrange in three factorial, or six, ways, and the two E's rearrange in two factorial, or two, ways.

Thus, the number of distinct anagrams of PEPPER is six factorial divided by the product of three factorial and two factorial. Six factorial is seven hundred twenty. Three factorial times two factorial is six times two, which is twelve. Seven hundred twenty divided by twelve gives sixty unique arrangements.

Another classic variant is circular permutations. Suppose six diplomats sit around a circular table. In a straight line, six people seat in six factorial, or seven hundred twenty, ways. At a round table, however, shifting everyone one seat to the left produces the exact same relative arrangement; everyone keeps the same neighbors. Because there are six possible rotations for any circular seating, a linear count overcounts each unique arrangement by a factor of six. Dividing six factorial by six yields five factorial, which equals one hundred twenty.

Alternatively, you can fix one diplomat in place to establish a reference point, leaving five people to arrange in the remaining five seats, which yields five factorial, or one hundred twenty, ways. In general, n distinct items arranged in a circle yield the quantity n minus one factorial arrangements.

Every arrangement we studied today shares one core rule: order matters. Next, we will examine what happens when order is irrelevant.

## Key ideas

- A permutation is an ordered arrangement of objects where sequence or position determines a distinct outcome.
- The number of ways to arrange n distinct objects in a line is n factorial, while arranging a subset of k objects chosen from n is n factorial divided by the quantity n minus k factorial.
- When arranging objects with repeated elements, divide the total factorial by the product of the factorials of each repeated element's count to eliminate duplicate arrangements.
- Arranging n distinct objects in a circle yields the quantity n minus one factorial unique relative arrangements due to rotational symmetry.

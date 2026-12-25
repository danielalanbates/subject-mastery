# Permutations

In 1610 Galileo announced a new discovery about Saturn in a form nobody could read: a scrambled string of thirty-seven letters. It was an anagram, a rearrangement, of a Latin sentence, and it let him claim the discovery while keeping it secret. In Prague, Johannes Kepler tried to unscramble it and arrived at a Latin line about Mars. Galileo's actual sentence said, in translation, that he had observed the highest planet to be triple. What he had seen was Saturn's rings, blurred by his small telescope. How safe was the secret? That depends on how many different arrangements thirty-seven letters have when many of them repeat, and that is the question of this lesson.

The lesson on counting, permutations and combinations set up the basics. A permutation is an ordering, and n different objects can be put in a row in n factorial ways: n choices for the first place, one fewer for the next, and so on down to one. Arranging only k of the n objects gives n factorial over the quantity n minus k, factorial. Two new situations remain. Some objects may be identical, and the arrangement may be around a circle instead of along a row.

Identical objects first. Here is the worked case: how many different arrangements do the six letters of the word ELEVEN have? Step one: notice the repeat. The letter E appears three times, and L, V and N once each. Step two: pretend the three Es are different, say by painting them red, green and blue. Then all six letters are distinct and there are six factorial, or seven hundred twenty, arrangements. Step three: ask how many painted arrangements look the same once the paint is removed. Any one unpainted arrangement can have its three Es painted in three factorial, or six, ways, so it appears six times among the seven hundred twenty. Step four: divide. Seven hundred twenty over six is one hundred twenty. Step five: check the logic on the word itself. Swapping two Es changes nothing you can see, and the division by six removes exactly those invisible swaps.

The same reasoning gives the general rule. If n objects include groups of identical ones, of sizes p, q and so on, the number of distinct arrangements is n factorial divided by p factorial, times q factorial, and so on for each group. Each group's factorial removes the rearrangements within that group, which cannot be seen.

Back to Galileo. His thirty-seven letters repeat heavily: one letter appears five times, four letters appear four times each, two appear three times, three appear twice, and four appear once. Divide thirty-seven factorial by the factorial of each count and the result is about one point two times ten to the thirty-third arrangements. Nobody could test them all. But an anagram's real weakness is not the count. Kepler did not test arrangements. He looked for Latin words, and many arrangements spell sense. Counting tells you how many possibilities exist, not how hard they are to guess.

Now circles. Five friends sit at a round table with no head and no numbered seats. Two seatings count as the same when every person has the same neighbor on the left and the same neighbor on the right, which happens exactly when one seating is the other turned around the table. There are two ways to count. Rotations first: in a row there are five factorial, or one hundred twenty, orders, and each circular seating appears as five of them, one for each place you could start reading around the table. One hundred twenty over five is twenty-four. Or fix one person first: seat one friend anywhere, since every chair is alike, and then arrange the other four in the remaining chairs, measured from that friend, in four factorial, or twenty-four, ways. Both routes agree. In general, n objects around a circle have the quantity n minus one, factorial, arrangements.

A bracelet of five different beads adds one more symmetry, because it can be flipped over, which turns clockwise into counterclockwise. Each arrangement now matches its mirror image, so divide again by two: twenty-four over two is twelve bracelets. People at a table are different, since flipping a seating swaps everyone's left and right neighbors, and you cannot flip a room.

The usual mistake is to divide by symmetries the situation does not have. If the chairs around the table are numbered, or one is the head of the table, turning everyone one place changes who sits where, and the count goes back to one hundred twenty. Divide by five only when rotations are the same, and by two only when mirror images are the same.

Your turn. How many different arrangements do the four letters of the word NOON have? Find the number by the rule, then list them all. Answer before going on.

There are four letters with two Ns and two Os, so four factorial over the quantity two factorial times two factorial, which is twenty-four over four, or six. To list them, say where the two Ns go, since the Os fill the other places. The Ns can take places one and two, one and three, one and four, two and three, two and four, or three and four. That makes six arrangements, the word NOON itself among them.

You can now count arrangements with repeated items by dividing out invisible swaps, count seatings around a circle, and decide which symmetries a problem really has before dividing.

## Key ideas

- Arrangements of n objects that include identical groups number n factorial divided by the factorial of each group's size.
- The word ELEVEN, with three Es, has six factorial over three factorial, or one hundred twenty, arrangements.
- n different objects around a circle have the quantity n minus one, factorial, arrangements, so five people at a round table can sit in twenty-four ways.
- A bracelet can also be flipped, so five different beads give twelve bracelets, half the number of table seatings.
- Divide only by symmetries the problem treats as the same: numbered chairs bring the count back to five factorial.

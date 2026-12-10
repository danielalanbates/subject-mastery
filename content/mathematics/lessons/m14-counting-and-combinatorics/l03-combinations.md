# Combinations

Suppose you are organizing a three-person committee from a group of five volunteers. Does it matter whether you call out the names as Dan, Elena, and Felix, or Felix, Dan, and Elena? Not at all. The final committee contains the exact same three people. In our previous lesson, we counted permutations, where order mattered, such as assigning specific roles like president, secretary, and treasurer. But when we select a group of items and the order of selection has no effect on the outcome, we are counting combinations. Mathematically, a combination counts the number of subsets of a specific size r that can be formed from an n-element set.

To see how combinations work, let us start with permutations and adjust for overcounting. If we were assigning three distinct leadership positions to five volunteers, the multiplication rule would give us five choices for the first position, four for the second, and three for the third. Five times four times three equals sixty ordered arrangements. But in an unranked committee, the group consisting of Dan, Elena, and Felix was counted multiple times within those sixty arrangements. In fact, that specific committee was counted several times. It appeared in every possible order those three people could be listed.

How many ways can three distinct people be ordered among themselves? That is three factorial, which is three times two times one, or six. Every unique committee of three people appears exactly six times in our list of sixty permutations. To find the true number of unranked committees, we divide the total number of permutations by the number of ways to order each committee. Sixty divided by six equals ten. There are exactly ten different three-person committees that can be formed from five volunteers.

This reasoning leads to the general formula for combinations. We write this as n choose r, where n is the total number of available items and r is the number of items we are selecting. This formula is valid for all integers r from zero to n inclusive. To calculate n choose r, we take n factorial and divide it by the product of r factorial and the quantity n minus r factorial. The r factorial in the denominator removes the different orderings of the selected items, leaving only the count of distinct subsets.

Let us examine a few basic cases, known as trivial cases. What if you choose zero items from a set of n items? The formula gives n factorial divided by the product of zero factorial and n factorial. Since zero factorial equals one, this evaluates to one. There is only one way to choose nothing, which is selecting the empty set. Similarly, n choose n equals one, because there is only one way to select all n items. Finally, n choose one equals n, because choosing one item gives n individual choices. For example, five choose zero equals one, five choose five equals one, and five choose one equals five.

Let us try another calculation, like a simple lottery game. Suppose a game asks you to pick four winning numbers from a set of six numbers, from one to six, where order does not matter. Here, n is six and r is four, so we calculate six choose four. Following our formula, we take six factorial divided by the product of four factorial and two factorial.

Six factorial divided by four factorial leaves six times five in the numerator, which equals thirty. Dividing thirty by two factorial, which is two, gives fifteen. So, there are exactly fifteen possible lottery tickets.

Notice that six choose two also gives fifteen, because six factorial divided by the product of two factorial and four factorial produces the exact same denominator. This illustrates symmetry: choosing r items out of n to keep is equivalent to choosing n minus r items to leave behind. Therefore, n choose r equals n choose the quantity n minus r.

Combinations also satisfy a fundamental recurrence relation known as Pascal's identity: n choose r equals the quantity n minus one choose r minus one, plus the quantity n minus one choose r. Imagine choosing a committee of r people from n volunteers, including one specific person named Maya. Every committee either includes Maya or excludes her. If Maya is included, we choose r minus one remaining members from n minus one volunteers. If Maya is excluded, we choose all r members from n minus one volunteers. For example, five choose three equals four choose two plus four choose three. Four choose two equals six, and four choose three equals four. Six plus four equals ten, matching five choose three.

These combination numbers, also called binomial coefficients, form Pascal's triangle and appear throughout discrete mathematics and algebra.

## Key ideas

- A combination counts the number of unranked subsets of size r that can be chosen from a set of n elements.
- The number of combinations, written as n choose r, equals n factorial divided by the product of r factorial and the quantity n minus r factorial, valid for all integers r from zero to n inclusive.
- Combination calculations exhibit symmetry, meaning n choose r equals n choose the quantity n minus r, along with trivial cases such as n choose zero equals one and n choose n equals one.
- Combinations satisfy Pascal's identity, where n choose r equals the quantity n minus one choose r minus one, plus the quantity n minus one choose r.

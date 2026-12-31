# Counting, Permutations and Combinations

Shuffle an ordinary deck of fifty-two cards well, and the order in your hand is almost certainly one that no deck in history has ever had. The number of possible orders is about eight times ten to the sixty-seventh power, a number sixty-eight digits long. A billion people, each shuffling once a second since the universe began, would have produced fewer than ten to the twenty-seventh orders. Nobody found that count by listing. It follows from one rule, used carefully, and this lesson builds the main counting tools on that rule.

The rule is the multiplication principle. Suppose a task is done in two stages. The first stage can be done in m ways, and for each of those the second can be done in n ways. Then the whole task can be done in m times n ways. The reason is a picture of branches. Each first choice opens its own branch, and each branch splits into n second choices, so the finished paths come in m groups of n. A café with four sandwiches and three drinks offers four times three, or twelve, lunches. The principle extends to any number of stages. What matters is that the number of options at each stage is the same whatever happened earlier, even when the options themselves differ.

Now the deck. Fill the positions one at a time. Any of the fifty-two cards can go first. Whatever went first, fifty-one remain for the second place, then fifty for the third, and so on down to one card for the last place. The count is fifty-two times fifty-one times fifty, and so on down to one, which is fifty-two factorial, the product from the lesson on sequences. In general, n different objects can be put in a row in n factorial ways. An ordering of objects is called a permutation.

Often we arrange only some of the objects, and sometimes we do not care about order at all. An ice cream shop with six flavors shows both cases. A cone holds three different flavors stacked bottom, middle and top, and a cup holds three different flavors mixed together. How many cones and how many cups are possible?

Step one: decide whether order matters. On a cone, vanilla on top of chocolate is a different cone from chocolate on top of vanilla, so order matters. In a cup it does not. Step two: count the cones by the multiplication principle. The bottom scoop can be any of six flavors, the middle any of the five left, and the top any of the four left. Six times five times four is one hundred twenty cones. Step three: relate cups to cones. Any one cup of three flavors can be stacked into a cone in three factorial ways, which is six. So the one hundred twenty cones fall into groups of six, each group being the same cup. Step four: divide. One hundred twenty over six is twenty cups. Step five: check by another route. Cups that contain vanilla need two more flavors from the other five, which gives five times four over two, or ten. Cups without vanilla take three flavors from the other five, which gives five times four times three over six, also ten. Ten plus ten is twenty.

Those steps are the two general formulas. A permutation of k objects chosen from n is an ordered arrangement, and there are n times n minus one, and so on, for k factors. As factorials, that is n factorial over the quantity n minus k, factorial, because dividing removes the unused tail of the product. For the cones, six factorial is seven hundred twenty, three factorial is six, and seven hundred twenty over six is one hundred twenty. A combination of k objects from n is a selection where order does not matter. The count is spoken "n choose k", and it equals the number of permutations divided by k factorial. For the cups, six choose three is twenty.

The usual mistake is to skip step one. Students who count cups by multiplying six times five times four get one hundred twenty, counting each cup six times. The test is to swap two of the chosen items and ask whether the outcome changes. If it does, as with stacked scoops, ranked candidates or seats in a row, order matters. If it does not, as with a cup, a committee or a hand of cards, divide by the number of orders of the chosen items. The second slip is dividing by the wrong factorial. The divisor is the factorial of the number chosen, three here, not of the number available.

Your turn. A film club considers five films. One ballot asks each member to rank a first and a second choice. Another asks each member to pick any two. How many different ballots of each kind are there? Answer before going on.

Ranking is ordered: five choices for first, then four for second, so twenty ballots. Picking ignores order, and each pair of films appears in two orders, so there are twenty over two, or ten ballots.

You can now count by stages, arrange whole sets with factorials, count ordered arrangements of part of a set, and turn them into unordered selections by dividing out the orders. Counting arrangements with repeated items or around a circle comes in the module on combinatorics.

## Key ideas

- The multiplication principle says that m ways followed by n ways gives m times n ways, because each first choice branches into the same number of second choices.
- A deck of fifty-two different cards can be ordered in fifty-two factorial ways, about eight times ten to the sixty-seventh.
- The number of ordered arrangements of k objects from n is n factorial over the quantity n minus k, factorial.
- The number of selections, n choose k, is the number of ordered arrangements divided by k factorial, because each selection can be ordered in k factorial ways.
- From six flavors there are one hundred twenty stacked three-scoop cones of different flavors, but only twenty cups.

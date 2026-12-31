# The Product and Sum Rules

A braille cell has six dot positions, arranged in two columns of three, and each position is either raised or flat. Louis Braille published his system in 1829, and its letters and punctuation marks are patterns of raised dots in that cell. How many patterns exist? Two choices for each of six positions gives two to the sixth, or sixty-four. One of them, with no dot raised, is the blank space, so sixty-three patterns can carry a symbol. That count used two rules, one that multiplies and one that adds groups with nothing in common, here run in reverse to take the blank away. Nearly every count in this module is built from them.

The product rule concerns a task done in stages. If the first stage can be done in m ways, and for each of those the second can be done in n ways, then the whole task can be done in m times n ways. In the language of sets, it is the size of a Cartesian product: a set of m elements crossed with a set of n elements has m times n ordered pairs. The rule extends to any number of stages, as the braille count shows.

The sum rule says that if the outcomes split into groups that share nothing, with m outcomes in one group and n in the other, then there are m plus n outcomes in all. In set language, the size of a union of two disjoint sets is the sum of their sizes. The word disjoint carries the weight. If the groups overlap, adding counts the overlap twice, which is the correction the lesson on combining sets explained with regions.

So the question before any count is which rule applies. Multiply when you make one choice and then another. Add when the outcome is one kind or another kind, with no outcome of both kinds.

Here is the worked case. A toy keypad has four buttons, and a code is a sequence of one, two or three presses, with repeats allowed. How many codes are there? Step one: split into cases by length. A code has exactly one length, so the cases share nothing, and the sum rule will combine them. Step two: codes of length one. There are four. Step three: codes of length two. Four choices for the first press and four for the second, so four times four is sixteen. Step four: codes of length three. Four times four times four is sixty-four. Step five: add the cases. Four plus sixteen plus sixty-four is eighty-four codes. The product rule worked inside each case and the sum rule joined the cases.

A tree diagram shows why the product rule works, and also when it fails. Start at a single point, and draw one branch for each way to do the first stage. From the end of each branch, draw one branch for each way to do the next stage, and so on. Every complete path from the start to a final tip is one outcome. When every branch point at a given stage sprouts the same number of branches, the tips come in equal groups and you can multiply. When the numbers differ, you cannot multiply, and you add up the tips branch by branch instead.

A best-of-three match between two players, call them Kim and Lee, shows the difference. The match stops as soon as one player wins two games. Game one has two branches, Kim or Lee. Game two again has two branches from each. Now the tree becomes uneven. If the same player won both games, the match is over and that path ends. If the first two games were split, a third game adds two more branches. So there are two paths that end after two games and four that end after three, for six possible match records in all.

That is the usual mistake: multiplying two times two times two and answering eight. The product rule needs the same number of choices at every branch point of a stage, and here two of the paths never reach a third game. Eight counts game sequences that would include games never played. Whenever the number of options depends on what happened earlier, split into cases and add.

One more habit belongs before any count: decide whether order matters. On the keypad it does. Pressing button one and then button three is a different code from three and then one. But suppose the keypad also accepted chords, two different buttons pressed at the same time. Then "one and three" and "three and one" are the same chord, and there are only six two-button chords: the twelve ordered pairs of different buttons, divided by two. Asking whether swapping two choices changes the outcome settles which count you need.

Your turn. Count the keypad codes of length one, two or three in which no button is used twice. Answer before going on.

Split by length again. Length one gives four codes. Length two gives four choices, then three remaining, which is twelve. Length three gives four times three times two, which is twenty-four. The lengths share nothing, so add: four plus twelve plus twenty-four is forty codes.

You can now break a count into disjoint cases and multiply within each, draw a counting tree in your head and tell whether it is even enough to multiply, and check whether order matters before you count. The lessons on permutations and combinations are built from exactly these moves.

## Key ideas

- The product rule multiplies the number of ways for each stage, which is the size of a Cartesian product, and gives sixty-four patterns for a six-dot braille cell.
- The sum rule adds the sizes of groups that share no outcomes, which is the size of a union of disjoint sets.
- A four-button keypad has eighty-four codes of one to three presses with repeats allowed, and forty with no button repeated.
- The product rule needs the same number of choices at every branch point, so a best-of-three match has six possible records, not eight.
- Before counting, ask whether swapping two choices changes the outcome, which decides whether order matters.

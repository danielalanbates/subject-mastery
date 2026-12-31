# Patterns and Algorithms

In 1896 Fannie Merritt Farmer published The Boston Cooking-School Cook Book, and one of its lasting effects had nothing to do with flavor. Older recipes often asked for butter the size of an egg, or enough flour to make a stiff dough. Farmer insisted on standard, level measurements: a cup filled and leveled off with a knife, a teaspoon leveled the same way. A recipe written her way could be followed by a cook who had never seen the dish made. That shift, from instructions that lean on the reader's experience to instructions that need only careful obedience, is the step from a description to an algorithm. How do we get from noticing what works in a few cases to a procedure that anyone, or anything, can carry out?

Start with the words. A pattern is a regularity that shows up across separate cases: the same steps, the same shape, the same relation between what goes in and what comes out. Generalizing means stating the pattern so that it covers cases you have not yet seen, by separating what changes from case to case, the inputs, from what stays the same, the method. An algorithm is a finite list of precise steps that turns any allowed input into the wanted output. Precise means every step can be carried out without judgment: no season to taste, no bake until golden.

Here is the worked case: a cashier giving change with as few coins as possible, using United States coins of twenty-five, ten, five and one cent.

Step one: collect cases. A cashier owes sixty-eight cents and hands over two quarters, a dime, a nickel and three pennies, seven coins in all. For forty cents, a quarter, a dime and a nickel. For nine cents, a nickel and four pennies.

Step two: look for the pattern. In every case the cashier reaches first for the largest coin that does not overshoot what is still owed, and keeps doing so.

Step three: generalize. The input is any amount in cents. The method is the same whatever the amount.

Step four: write the algorithm. First, set the amount still owed to the full amount. Second, look at the coins from largest to smallest and choose the largest one that is no more than the amount still owed. Third, hand over that coin and subtract its value from the amount still owed. Fourth, if the amount still owed is zero, stop; otherwise go back to the second step.

Step five: test it on a case you did not use to find the pattern. For ninety-four cents, the steps give three quarters, leaving nineteen cents; then a dime, leaving nine; then a nickel, leaving four; then four pennies. That is nine coins, and no smaller handful makes ninety-four cents.

Notice what the written version adds to the cashier's habit. It says where to start, what to do at each step, how to decide, when to repeat and when to stop. Those are the ingredients of nearly every algorithm: a sequence of steps, a decision that picks between paths, a repetition, and a clear end. Directions to a friend's house have the same ingredients. Turn left at the third traffic light is precise; turn where the road looks busy is not. The precision matters because a computer has no judgment to fill the gaps. It does exactly what the steps say, including in cases the writer never pictured.

That brings us to the danger in generalizing. Suppose a country, made up for this question, issues only twenty-five-cent, ten-cent and one-cent coins, with no five. Use the same algorithm to make thirty cents. How many coins does it hand over, and is that the fewest possible? Answer before going on.

The algorithm takes a quarter first, leaving five cents, and then has no choice but five pennies: six coins. Three dimes would do it with three. The steps were followed perfectly; the pattern was what failed. It held for every case we collected because United States coins happen to have a special structure, and we generalized beyond the evidence. This is the usual mistake: treating a pattern seen in a handful of cases as if it had been shown for all cases. A procedure can be perfectly precise and still give the wrong answer. Whether an algorithm is correct for every input is a separate question, and a later module takes it up with care.

So the pieces fit together in order. A pattern gives you a candidate method. Generalizing turns it into a procedure for a whole family of inputs. Writing it as exact steps makes it something a machine can follow. Then comes testing on fresh cases, especially odd ones, because the cases you learned from are the ones least likely to break your method. Decomposition, from the previous lesson, often comes first: giving change is already one small piece of running a shop.

You can now watch someone solve a few instances of a problem, pull out the steps they share, write those steps so that no judgment is needed, and probe the result with a case designed to break it.

## Key ideas

- A pattern is a regularity across separate cases, and generalizing it means separating the inputs, which change, from the method, which stays the same.
- An algorithm is a finite list of steps precise enough to follow without judgment, turning any allowed input into the wanted output.
- Most algorithms combine a sequence of steps, decisions between paths, repetition and a clear point at which to stop.
- Taking the largest coin that fits, again and again, gives the fewest United States coins, nine coins for ninety-four cents.
- With coins of twenty-five, ten and one cent, the same steps give six coins for thirty cents when three dimes would do.
- A pattern seen in a few cases is not proof that it holds in all cases, so a new algorithm should be tested on cases built to break it.

# Measuring Efficiency with Big O

In February 2021 a programmer who wrote under the name t0st published an account of why the online mode of the video game Grand Theft Auto Five took several minutes to load. With no access to the game's source code, he traced the delay to the handling of one data file listing about sixty-three thousand items for sale in the game. One of the culprits was simple. Before storing each item, the game compared it with every item already stored, to make sure it was not a duplicate. That adds up to nearly two billion comparisons. His patched version cut the loading time by about seventy percent, and the game's maker soon shipped its own fix and paid him a ten-thousand-dollar reward. Nobody had written anything slow on purpose. The duplicate check was perfectly fast with a few hundred items. How do we measure how an algorithm's work grows, so that we see such trouble before the data does?

The first step is to count steps instead of seconds. A stopwatch measures the machine, the language, and whatever else the computer was doing at the time. Counting basic operations, such as comparisons or additions, measures only the algorithm. We write n for the size of the input, such as the number of items, and ask how the count of steps grows as n grows.

Here is the worked case: the duplicate check itself, counted.

Step one: count the comparisons. The second item is compared with one earlier item, the third with two, the fourth with three, and so on. For ten items that is one plus two plus up to nine, which is forty-five comparisons.

Step two: double the input. Twenty items need one plus two plus up to nineteen, which is one hundred ninety. Doubling the input multiplied the work by a little more than four.

Step three: find the formula. Adding one up to n minus one always gives n times n minus one, divided by two. That is half of n squared, minus half of n.

Step four: keep only what matters. As n grows, the n squared part swamps the rest. At sixty-three thousand items, half of n squared is almost two billion, and half of n is only thirty-one thousand five hundred. And the factor of one half does not change how the work grows when n doubles. So we drop both and say the duplicate check runs in big O of n squared. Big O names the growth of the work, ignoring constant factors and smaller terms, usually for the worst case.

Step five: compare an alternative. A structure called a hash table, met in a later module, can check whether an item has been seen in about the same small number of steps however many items there are. With it, the whole job takes about n steps, roughly sixty-three thousand instead of two billion.

The common classes are easiest to remember by what happens when the input doubles. Constant time, big O of one, means the work does not grow at all, as when a program reads the item at a known position in a list. Logarithmic time, big O of log n, adds one step per doubling, as binary search does. Linear time, big O of n, doubles the work, as linear search does. Big O of n log n slightly more than doubles it; the fast sorting methods two lessons from now run in this class. Quadratic time, big O of n squared, multiplies the work by four, as the duplicate check did. Exponential time, big O of two to the n, is different in kind: adding a single item doubles the work. An algorithm that tries every possible selection from n items faces two to the n selections, over a billion for thirty items and more than a billion billion for sixty.

Now a check. A quadratic program takes two seconds on ten thousand items. About how long will it take on forty thousand? And a linear program that also takes two seconds on ten thousand? Answer before going on.

The input has doubled twice. Quadratic work multiplies by four each time, so by sixteen in all: about thirty-two seconds. Linear work doubles each time, so by four: about eight seconds. The gap keeps widening; at four hundred thousand items it would be more than fifty minutes against eighty seconds.

The usual mistake is to read big O as a stopwatch, as if the algorithm in the better class must be faster on every input. Big O describes growth, and it deliberately throws away constant factors. An algorithm with a heavy cost for each item can lose, on small inputs, to a quadratic one with a tiny cost for each pair. That is why the fastest practical sorting methods hand very short pieces of a list to a simple quadratic method. Big O tells you which method wins once the input is large, and how quickly the loser falls behind.

You can now count the steps of a simple algorithm, reduce the count to its big O class, name the six common classes with an example of each, and predict how running time changes when the input grows.

## Key ideas

- Efficiency is measured by counting basic steps as a function of the input size n, because seconds depend on the machine.
- Comparing each of n items with every earlier item takes n times n minus one, divided by two, comparisons, which is forty-five for ten items and one hundred ninety for twenty.
- Big O keeps only the fastest-growing term and drops constant factors, so that duplicate check runs in big O of n squared.
- When the input doubles, constant work stays the same, logarithmic work gains one step, linear work doubles, n log n slightly more than doubles, and quadratic work quadruples, while exponential work doubles with every added item.
- A quadratic program taking two seconds on ten thousand items takes about thirty-two seconds on forty thousand, where a linear one takes about eight.
- Big O describes growth, not speed on small inputs, where an algorithm in a worse class can still be faster.

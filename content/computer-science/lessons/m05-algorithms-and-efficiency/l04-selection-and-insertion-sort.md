# Simple Sorting: Selection and Insertion Sort

In 1973 Donald Knuth published the volume of The Art of Computer Programming devoted to sorting and searching. In it he reported that computer makers of the 1960s estimated more than a quarter of all the running time on their machines went to sorting. Payrolls were sorted by employee number, bank transactions by account, mailing lists by postal code. An earlier lesson showed why sorted data is worth having: binary search needs it. So how does a computer put a list in order, and how much work does it take?

Start with two methods simple enough to do by hand. Both work by comparing two items at a time, and both build the sorted list from the front, one position per pass. They differ in what each pass does.

Selection sort works like this. Look through the unsorted part of the list, find the smallest item, and swap it into the first unsorted position. That position is now final. Repeat on the rest.

Insertion sort works the other way round. Keep a sorted section at the front, starting with just the first item. Take the next item and compare it with the sorted items from the right, sliding each larger one a place to the right, until you reach a smaller item or the front. Drop the new item into the gap. Repeat until every item has been inserted.

Here is the worked case: both methods on the list twenty-nine, twelve, forty-one, seven, eighteen.

Step one, selection sort, first pass: scan all five items, which takes four comparisons, and find seven. Swap it with twenty-nine. The list is now seven, twelve, forty-one, twenty-nine, eighteen.

Step two, selection sort, remaining passes: among the last four items, three comparisons find twelve, already in place. Among the last three, two comparisons find eighteen, which swaps with forty-one, giving seven, twelve, eighteen, twenty-nine, forty-one. One last comparison confirms twenty-nine before forty-one. That is ten comparisons and two swaps.

Step three, insertion sort, first two items: twelve is compared with twenty-nine, and twenty-nine slides right, giving twelve, twenty-nine. Then forty-one is compared with twenty-nine and stays put. That is two comparisons so far.

Step four, insertion sort, last two items: seven is compared with forty-one, twenty-nine and twelve, all of which slide right, so seven goes to the front, three comparisons. Eighteen is compared with forty-one and twenty-nine, which slide, and then with twelve, which is smaller, so eighteen drops in after twelve, three more comparisons. The list is sorted after eight comparisons.

Why does the work grow with the square of the list's length? Look at selection sort's passes. With five items it made four comparisons, then three, two and one, which adds up to ten. With n items it makes n minus one, then n minus two, and so on down to one, which totals n times n minus one, divided by two. There are about n passes and each one scans, on average, about half the list. In the language of the last lesson, that is big O of n squared. For a hundred thousand items it comes to about five billion comparisons. Insertion sort's worst case, a list in reverse order, makes every new item slide all the way to the front, and it adds up to exactly the same total.

Now a check. Suppose the list is already in order: seven, twelve, eighteen, twenty-nine, forty-one. How many comparisons does each method make? Answer before going on.

Selection sort still makes ten. It cannot know that seven is the smallest without comparing it with all the others, and the same holds on every pass. Insertion sort makes only four. Each new item is compared once with the item to its left, finds it smaller, and stays where it is. On sorted input, insertion sort does work proportional to n, not n squared.

That is the usual mistake: assuming that two methods in the same big O class do the same work on every list. Big O of n squared describes the worst case for both. Selection sort does the same number of comparisons whatever the input. Insertion sort adapts: the closer the list is to sorted, the less it does. Each method therefore has its own niche. Selection sort makes at most n minus one swaps, which matters when moving an item is expensive, such as rewriting a large record. Insertion sort is quick on short lists and on lists that are nearly in order, such as yesterday's sorted list with a few new entries added at the end.

Neither is fast for large, jumbled lists. Five billion comparisons is a long wait even for a fast machine, and a million items would mean a hundred times that. Faster methods exist, and they reach their speed by splitting the list into pieces, an idea that needs the technique of the next lesson. Even those faster methods, in practice, often hand their smallest pieces to insertion sort.

You can now carry out selection sort and insertion sort by hand, count their comparisons, explain why both grow with the square of the list's length in the worst case, and say which input favors insertion sort.

## Key ideas

- Selection sort repeatedly finds the smallest unsorted item and swaps it into the next position at the front.
- Insertion sort takes each item in turn and slides it left past larger items into its place in a growing sorted section.
- On twenty-nine, twelve, forty-one, seven, eighteen, selection sort makes ten comparisons and two swaps, and insertion sort makes eight comparisons.
- Selection sort always makes n times n minus one, divided by two, comparisons, about five billion for a hundred thousand items, so both methods are big O of n squared in the worst case.
- On a list already in order, insertion sort makes only n minus one comparisons while selection sort still makes all of them.
- Selection sort suits costly moves because it swaps at most n minus one times, and insertion sort suits short or nearly sorted lists.

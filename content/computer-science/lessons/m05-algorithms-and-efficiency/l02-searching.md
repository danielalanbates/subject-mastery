# Searching Ordered and Unordered Data

In June 2006 Joshua Bloch, an engineer at Google who had worked on the standard library of the Java language, published a blog post with an alarming title: nearly all binary searches and merge sorts are broken. The binary search in that library, used by programs everywhere for years, contained a bug that surfaced only on lists of more than about a billion items. The algorithm itself is old and simple, and generations of students had learned it. Yet one line, the one that finds the middle of the list, could fail. To see why, we need the algorithm itself. How do you find an item in a collection, how many looks does it take, and what does putting the collection in order buy you?

Start with no order at all. Linear search looks at the items one by one, from the first, until it finds the one it wants or runs out. On unordered data it is the only safe method, because an item you have not looked at could be anything. Count the looks, which we will call guesses. If the target is in position eleven, linear search makes eleven guesses. If it is absent, the search must check every item before it can say so. For a list of n items, that is n guesses in the worst case and, when the target is present and equally likely to be anywhere, about half of n on average.

Order changes everything. Binary search works only on a sorted list. It looks at the middle item. If that is the target, it stops. If the target is larger, then the middle item and everything before it are too small, so it discards them. If the target is smaller, it discards the middle and everything after. Then it repeats on what remains. Each guess removes at least half of the remaining items, and that is the whole source of its speed.

Here is the worked case. A sorted list holds fifteen numbers: four, nine, thirteen, twenty-one, twenty-six, thirty, thirty-eight, forty-one, forty-seven, fifty-two, fifty-eight, sixty-three, seventy, seventy-seven and eighty-five. We search for fifty-eight.

Step one: the range is positions one to fifteen, and the middle is position eight, which holds forty-one. Fifty-eight is larger, so positions one to eight are discarded, leaving nine to fifteen.

Step two: the middle of nine to fifteen is position twelve, which holds sixty-three. Fifty-eight is smaller, so twelve to fifteen go, leaving nine to eleven.

Step three: the middle is position ten, which holds fifty-two. Fifty-eight is larger, leaving position eleven alone.

Step four: position eleven holds fifty-eight. Found, in four guesses. Linear search would have needed eleven.

Step five: now search for forty-four, which is not in the list. The guesses land on forty-one, then sixty-three, then fifty-two, then forty-seven, and after that the range is empty. Four guesses prove that forty-four is absent. Linear search would need all fifteen.

The pattern behind the count is halving. Fifteen items become seven, then three, then one, so four guesses always suffice. Thirty-one items need at most five. Each time the list doubles in length, binary search needs just one more guess. So a million sorted items need at most twenty guesses, and a billion need at most thirty, where linear search could need a billion.

Now a check. At most how many guesses does binary search need on a sorted list of two hundred fifty-five items? Answer before going on.

Eight. Halving leaves one hundred twenty-seven, then sixty-three, thirty-one, fifteen, seven, three and finally one, and each of those ranges costs a guess. Linear search could need all two hundred fifty-five.

Back to the bug. The library found the middle by adding the first and last positions of the range and halving the sum. Positions were stored as thirty-two-bit signed whole numbers, whose largest value is two billion one hundred forty-seven million four hundred eighty-three thousand six hundred forty-seven, as the lesson on overflow explained. In a list of more than about a billion items, the two positions could add up to more than that, the sum wrapped around to a negative number, and the program failed. The fix was to take half the distance between the two positions and add it to the first, which never overflows. The algorithm had been correct on paper; one step of the program was not correct for every input.

The usual mistake is to run binary search on data that is not sorted. Nothing crashes. The search simply discards halves on the strength of an order that is not there, and it may announce that an item is absent when it is sitting in the half it threw away. The opposite mistake is to sort just to search once. Sorting a list takes far more work than one pass through it, as the coming lessons on sorting show. Sorting pays when the same data will be searched many times, as a phone's contact list or a library catalog is.

You can now carry out linear and binary search by hand, count the guesses each needs, and say when sorting the data first is worth it.

## Key ideas

- Linear search checks items one by one, so on n unordered items it needs up to n guesses, and about half of n on average when the target is present.
- Binary search works only on sorted data, comparing the target with the middle item and discarding the half that cannot contain it.
- Searching for fifty-eight in a sorted list of fifteen numbers takes four binary-search guesses against eleven for linear search.
- Doubling the length of a sorted list adds only one binary-search guess, so a million items need at most twenty and a billion at most thirty.
- Running binary search on unsorted data can wrongly report that a present item is absent, and sorting pays only when the data will be searched many times.
- In 2006 a widely used binary search was found to fail on lists of more than about a billion items, because adding two positions to find the middle could overflow.

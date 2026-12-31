# Faster Sorting: Merge Sort and Quicksort

Around 1960 Tony Hoare, a young British graduate, was a visiting student at Moscow State University, working on translating Russian into English by machine. The words of each sentence had to be put in order before they could be looked up in a dictionary kept on magnetic tape, so he needed a fast way to sort. The method he devised, published in 1961, is now called quicksort, and versions of it still run inside many sorting routines. Selection and insertion sort need work that grows with the square of the list's length. How can sorting be done fundamentally faster, and what can still go wrong?

Both fast methods use divide and conquer: split a problem into smaller problems of the same kind, solve those the same way, and combine the results. That is recursion, from the last lesson, applied to sorting. The base case is a list of one item, which is already sorted.

Merge sort, usually credited to John von Neumann in 1945, does the dividing blindly and the real work while combining. It splits the list in half, sorts each half recursively, and then merges the two sorted halves. Merging is easy because each half is already in order: compare the front items of the two halves, move the smaller one to the output, and repeat. Each comparison places one item, so merging two halves holding m items in all takes at most m minus one comparisons.

Here is the worked case, on the list fifty-two, seventeen, eighty-eight, thirty-four, six, seventy-one, forty-five, twenty-three.

Step one: split into halves, then quarters, then single items. Each single item is a sorted list.

Step two: merge single items into sorted pairs, one comparison each: seventeen and fifty-two, thirty-four and eighty-eight, six and seventy-one, twenty-three and forty-five. That is four comparisons.

Step three: merge pairs into fours. Seventeen against thirty-four sends seventeen out; fifty-two against thirty-four sends thirty-four; fifty-two against eighty-eight sends fifty-two; eighty-eight goes last with nothing left to compare. That gives seventeen, thirty-four, fifty-two, eighty-eight in three comparisons, and the other side becomes six, twenty-three, forty-five, seventy-one in three more.

Step four: merge the two fours. Seven comparisons produce six, seventeen, twenty-three, thirty-four, forty-five, fifty-two, seventy-one, eighty-eight. The total is seventeen comparisons.

Why is this faster? Each level of merging handles every item once, at most about n comparisons per level. And the number of levels is the number of times n can be halved, which is log n: three levels for eight items, about seventeen for a hundred thousand. So merge sort makes about n log n comparisons. For a hundred thousand items that is about one point seven million, against about five billion for selection sort.

Quicksort does the real work while dividing. It picks one item, the pivot, and compares every other item with it, putting the smaller ones on its left and the larger ones on its right. The pivot is now in its final place, and the two sides are sorted the same way. On our list, taking the first item as pivot: fifty-two is compared with the other seven, leaving seventeen, thirty-four, six, forty-five and twenty-three on its left and eighty-eight and seventy-one on its right. The left side, with seventeen as pivot, needs four comparisons and splits into six on one side and thirty-four, forty-five, twenty-three on the other; that group, with thirty-four as pivot, needs two more. The right side needs one. The total is fourteen comparisons.

Now a check. Run the same quicksort, first item as pivot, on a list of eight items already in order. How many comparisons does it make? Answer before going on.

Twenty-eight. The first item is the smallest, so the pivot splits off nothing on its left and leaves seven items on its right, after seven comparisons. The next pivot leaves six, after six comparisons, and so on: seven plus six plus five down to one makes twenty-eight. Merge sort on the same sorted list needs only twelve. With a bad pivot every time, quicksort shrinks the problem by one item per level instead of halving it, and its work grows with n squared.

That is the usual mistake: believing that quicksort always runs in about n log n steps. That is its average, not its guarantee. Its weakness can be blunted by choosing the pivot at random, or by taking the middle value of the first, middle and last items, which makes a disastrous run very unlikely. Programmers still choose quicksort because it sorts within the list itself, while merge sort needs a second list as big as the first to merge into.

So real systems combine methods. Introsort, described by David Musser in 1997, starts with quicksort, watches how deep its recursion goes, and switches to a method with a guaranteed n log n bound if the splits keep going badly. Timsort, written by Tim Peters for the Python language in 2002, merges stretches of the list that are already in order. Both hand very short pieces to insertion sort, which is fastest on tiny lists, as the earlier lesson predicted.

You can now trace merge sort and quicksort on a short list, explain why each level of halving costs about n comparisons, and say why quicksort's worst case is quadratic and how real libraries guard against it.

## Key ideas

- Merge sort and quicksort use divide and conquer, splitting a list, sorting the parts recursively and combining them, with a one-item list as the base case.
- Merge sort splits blindly and merges sorted halves, and on fifty-two, seventeen, eighty-eight, thirty-four, six, seventy-one, forty-five, twenty-three it makes seventeen comparisons.
- Each level of merging costs at most about n comparisons and there are about log n levels, so merge sort needs about n log n comparisons, about one point seven million for a hundred thousand items.
- Quicksort places a pivot by comparing every other item with it, and is fast when pivots split the list roughly evenly.
- Taking the first item as pivot on an already sorted list of eight costs twenty-eight comparisons, showing that quicksort's worst case grows with n squared.
- Real libraries combine methods, as introsort and Timsort do, handing short pieces to insertion sort.

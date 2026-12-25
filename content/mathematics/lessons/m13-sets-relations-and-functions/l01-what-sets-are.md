# What Sets Are

How many different collections can you make from the three numbers one, two and three, if a collection may hold none of them, some of them or all of them? The answer is eight, and the reason it is eight is one of the most useful counting facts about sets. Getting there takes a precise idea of what a set is and when two sets are the same.

The lesson on sets as a language gave the working definition. A set is a collection of objects, called its elements, where only membership matters. Order and repetition carry no information. That is exactly what separates a set from a playlist. A playlist that plays one song, then a second, then the first again is a different playlist from one that starts with the second song. Yet the set of songs on both playlists is the same set, with two elements. When order or repeats matter, mathematicians speak of a list or a sequence, not a set.

There are two ways to say which objects belong. The first lists them, as in "the set whose elements are two, four and six". The second states a test, in what is called set-builder notation, read aloud as "the set of all x in some larger set such that a condition holds". Take the set of all integers x such that x squared is less than ten. Run the test. Negative three squared is nine, which passes. Four squared is sixteen, which fails, and so does negative four. So the set is the seven integers from negative three to three. The larger set matters. The same condition on the natural numbers, which in this course begin at one, gives only one, two and three.

Because only membership counts, two sets are equal exactly when each is a subset of the other: every element of the first is in the second, and every element of the second is in the first. A proof of equality therefore has two directions. Compare the set of integers x such that x squared equals x with the set whose elements are zero and one. First direction: if x squared equals x, then x squared minus x is zero, so x times the quantity x minus one is zero, and x must be zero or one. Second direction: zero squared is zero and one squared is one, so both numbers pass the test. The two sets are equal, one given by a condition and one by a list.

Sets can themselves be elements of other sets, and that allows a new object. The power set of a set is the set of all its subsets.

Here is the worked case: list the power set of the set whose elements are one, two and three, and count it. Step one: subsets with no elements. There is exactly one, the empty set, which is a subset of every set. Step two: subsets with one element. There are three, the set containing one, the set containing two and the set containing three. Step three: subsets with two elements. Each leaves out exactly one of the three numbers, so there are three again: one and two, one and three, two and three. Step four: subsets with all three elements. There is one, the whole set. Step five: add. One plus three plus three plus one is eight.

Why eight? Building a subset means deciding, for each element in turn, whether it goes in or stays out. That is two choices for the number one, two for the number two and two for the number three, and each pattern of decisions gives a different subset. Two times two times two is eight. Add a fourth element and every old subset splits in two, one copy with the new element and one without, so the count doubles to sixteen. In general, a set with n elements has two to the n subsets. The empty set fits too: its only subset is itself, and two to the zero is one.

The usual mistake is to treat the empty set and the set containing the empty set as the same thing. The empty set has no elements. The set whose only element is the empty set has one element. Think of an empty folder and a folder that holds an empty folder: the second one is not empty. That is why the power set of the empty set is not empty. It has exactly one element, the empty set, just as two to the zero says.

Three listening habits help when sets are spoken rather than seen. Name every set the moment it appears. For every description, ask what the membership test is and what the larger set is. And whenever an object is mentioned, ask whether it is a single thing or a collection of things, because "two" and "the set containing two" behave differently.

Your turn. A set has five elements. How many subsets does it have, and how many of those contain one particular element? Answer before going on.

It has two to the fifth, or thirty-two, subsets. For a subset that contains the particular element, that element's decision is already made, so only the other four elements are free, giving two to the fourth, or sixteen. Exactly half, because each subset without the element pairs off with the same subset with the element added.

You can now describe a set by a list or by a test, prove two sets equal in both directions, and list and count a power set.

## Key ideas

- A set is fixed by its membership alone, so order and repetition, which matter in a playlist or sequence, are ignored.
- Set-builder notation describes a set by a test within a larger set: integers whose square is less than ten run from negative three to three, but natural numbers give only one, two and three.
- Two sets are equal exactly when each is a subset of the other, so a proof of equality checks both directions.
- The power set is the set of all subsets, and a set with n elements has two to the n subsets because each element is either in or out.
- The empty set has no elements, while the set containing the empty set has one element.

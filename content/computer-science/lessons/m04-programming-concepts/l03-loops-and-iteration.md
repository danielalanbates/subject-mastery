# Loops and Iteration

On the last day of 2008, Microsoft's thirty-gigabyte Zune music players froze around the world. Owners switched them on, saw the start-up screen and got no further. The fault lay in code that turned the player's clock, a count of days since the first of January 1980, into a year and a day within that year. The player was running the same few instructions again and again with no way out. Microsoft told owners to let the battery run down and start the player again the next day. What makes a program repeat steps, and how does it know when to stop?

Repeating steps is called iteration, and the structure that does it is a loop. Every loop has three parts: a body, the steps to repeat; a test that decides whether to go round again; and something in the body that changes what the test looks at. In the processor, a loop is simply a jump back to an earlier instruction.

Loops come in three common forms. A counting loop runs its body a fixed number of times, keeping a counter: set the counter to one, and while it is at most twelve, print that month's statement and add one to the counter. A condition-controlled loop keeps going while some condition holds, for when nobody knows in advance how many passes are needed: keep asking for the password while the answer is wrong. Its test is checked once at the top of each pass, not continuously. And a loop over a collection visits every item once, in order, with the language keeping track of the position: set total to zero, then for each rainfall reading in the list, add the reading to total. When the last reading has been added, the loop ends by itself.

The worked case is the Zune's loop, described in words. Its variables were days, the count since 1980 with the first of January 1980 as day one, and year, starting at 1980. While days is more than three hundred sixty-five, the body runs. If the year is a leap year, by the rule from the last lesson, then a second question follows: if days is more than three hundred sixty-six, subtract three hundred sixty-six and add one to the year. Otherwise, in a common year, subtract three hundred sixty-five and add one to the year. When the loop ends, year is the current year and days is the day within it.

Step one: on the thirty-first of December 2008, the count was ten thousand five hundred ninety-three.

Step two: each pass peels off one year. 1980 was a leap year, so three hundred sixty-six days come off; 1981 was common, so three hundred sixty-five come off; and so on. After twenty-eight passes, year is 2008 and days is three hundred sixty-six.

Step three: the test asks whether three hundred sixty-six is more than three hundred sixty-five. It is, so the body runs. 2008 is a leap year, so the inner question asks whether three hundred sixty-six is more than three hundred sixty-six. It is not, so nothing is subtracted and the year does not change.

Step four: back at the test, the values are exactly what they were in step three, so the body runs again with the same result, and again, forever. There was a path through the body along which nothing changed.

Now a check. On the first of January 2009, the count is one higher, ten thousand five hundred ninety-four. Trace the loop. Does it finish, and with what answer? Answer before going on.

After the same twenty-eight passes, year is 2008 and days is three hundred sixty-seven. That is more than three hundred sixty-six, so the body subtracts three hundred sixty-six, leaving one, and sets the year to 2009. Now the test asks whether one is more than three hundred sixty-five. It is not, so the loop ends: day one of 2009, which is right. The loop failed only when days landed exactly on three hundred sixty-six in a leap year, which happens on the last day of every leap year, and that is why the players recovered by themselves.

A loop whose test never becomes false is an infinite loop. Sometimes that is intended: a game or an operating system keeps looping until it is told to quit. By accident, it freezes a program. The defense is a rule you can check: every path through the body must move the loop closer to its exit. The Zune's inner decision had a path that did not.

The usual mistake with loops is quieter: the off-by-one error, running one pass too many or too few. A loop that starts its counter at zero and runs while the counter is at most ten goes round eleven times, not ten. Errors of this kind hide at the edges, on the first pass, the last pass, an empty list, or a boundary value like day three hundred sixty-six. So the habit that catches them is to trace the first and last passes by hand, as you just did, and to try the boundary on purpose.

You can now name a loop's parts, choose the right form of loop, and trace a loop at its edges to see whether it finishes and how many times it runs.

## Key ideas

- A loop repeats a body of steps, using a test checked at the top of each pass and a change in the body that should eventually make the test fail.
- A counting loop runs a fixed number of times, a condition-controlled loop runs while a condition holds, and a loop over a collection visits each item once.
- Zune players froze on the last day of 2008 because, with three hundred sixty-six days left in a leap year, their loop's body changed nothing and its test stayed true forever.
- On the next day, three hundred sixty-seven days remained, so the same loop finished correctly with day one of 2009.
- Every path through a loop's body must move it closer to its exit, or the loop can run forever.
- Off-by-one errors hide at the edges, so a counter running from zero while at most ten makes eleven passes, and the first and last passes should be traced by hand.

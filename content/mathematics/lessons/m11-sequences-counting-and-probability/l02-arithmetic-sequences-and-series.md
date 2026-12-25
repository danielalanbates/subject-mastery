# Arithmetic Sequences and Series

A clock that strikes the hours rings once at one o'clock, twice at two, and so on up to twelve times at twelve. How many strikes does it make in a full day? You could add one plus two plus three all the way to twelve, then double the total for the second half of the day. There is a faster way, and it works for any list of numbers that climbs or falls by the same amount at every step.

Such a list is an arithmetic sequence: each term is the previous term plus a fixed number called the common difference. The strikes go one, two, three, with common difference one. The list five, nine, thirteen, seventeen has common difference four. The list forty, thirty-seven, thirty-four has common difference negative three, because each term is three less than the one before. To test whether a list is arithmetic, subtract each term from the next and see whether you always get the same answer.

The recursive rule, add the difference each time, leads to an explicit formula. Call the common difference d. To reach the second term from the first, you add d once. To reach the third, twice. To reach the tenth, nine times. In general, the n-th term is the first term plus the quantity n minus one, times d. For five, nine, thirteen, the tenth term is five plus nine times four, which is forty-one. Notice the shape: as the position goes up by one, the term goes up by d. That is the constant rate of change of a line, from the lessons on slope. An arithmetic sequence is a linear function sampled at the whole numbers, with slope d.

Now the sum. Return to the clock. Write the morning strikes in order, one through twelve, and pair the first with the last: one plus twelve is thirteen. Pair the second with the second last: two plus eleven is thirteen. Three plus ten, four plus nine, five plus eight and six plus seven are all thirteen. Why must every pair agree? Moving inward one step, the left number rises by the common difference and the right number falls by the same amount, so their total cannot change. Twelve numbers make six pairs, and six times thirteen is seventy-eight. A day has two such halves, so the clock strikes one hundred fifty-six times.

What if the count is odd? Then the middle term has no partner. A cleaner version of the argument handles every case. Write the sum forwards, write it again backwards beneath it, and add the two rows column by column. Every column adds to the first term plus the last term, and there are n columns. So twice the sum is n times the quantity first plus last, and the sum itself is half of that. In words: the sum is the number of terms times the average of the first and last terms. That makes sense, because the terms are spread evenly, so their average is the average of the two ends.

Here is a worked case. A theater has fifteen rows. The front row has twenty seats, and each row behind has two more than the row in front of it. How many seats are there in all? Step one: name the pieces. The first term is twenty, the common difference is two, and there are fifteen terms. Step two: find the last term. The fifteenth row has twenty plus fourteen times two, which is forty-eight seats. Step three: average the ends. Twenty plus forty-eight is sixty-eight, and half of that is thirty-four. Step four: multiply by the number of terms. Fifteen times thirty-four is five hundred ten. So the theater holds five hundred ten seats. Step five: check. The middle row, the eighth, has twenty plus seven times two, which is thirty-four seats, exactly the average, as it should be in an evenly spread list.

The usual mistake is an off-by-one error in the term formula. Students write the fifteenth row as twenty plus fifteen times two, which is fifty. But the first row has its twenty seats with no steps added, the second row has one step, and so the fifteenth has fourteen. The same slip appears when counting terms. From twenty to forty-eight in steps of two, the gap is twenty-eight, which is fourteen steps, and fourteen steps join fifteen terms. A fence with fourteen gaps needs fifteen posts.

Your turn. How many odd numbers are there from eleven to twenty-nine, counting both ends, and what is their sum? Answer before going on.

The gap from eleven to twenty-nine is eighteen, which is nine steps of two, so there are ten terms. The first and last add to forty, so their average is twenty, and ten times twenty is two hundred. Pairing confirms it: eleven plus twenty-nine, thirteen plus twenty-seven, and so on, gives five pairs of forty.

You can now spot an arithmetic sequence by its constant difference and find any term as the first term plus n minus one steps. You can also add the terms, either by pairing the ends or by multiplying the count by the average of the ends.

## Key ideas

- An arithmetic sequence adds the same common difference at every step, so it is a linear function of the position whose slope is that difference.
- The n-th term is the first term plus the quantity n minus one, times the common difference, because the first term has had no steps added.
- Pairing the first term with the last, the second with the second last, and so on gives equal totals, since one partner rises by the difference as the other falls by it.
- The sum of an arithmetic series is the number of terms times the average of the first and last terms.
- A theater whose fifteen rows start at twenty seats and grow by two seats per row holds five hundred ten seats.

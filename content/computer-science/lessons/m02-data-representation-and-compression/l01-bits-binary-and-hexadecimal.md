# Bits, Binary and Hexadecimal

In 1948 Claude Shannon, a mathematician at Bell Telephone Laboratories, published a paper on the mathematics of communication that measured information in a new unit. He called it the bit, short for binary digit, and credited the word to his colleague John Tukey. A bit is the answer to one yes-or-no question: one of two possible values, written as zero or one. Every photo, song and message in a computer is stored as bits. Why two values, and how do strings of them stand for numbers?

Start with why two. A computer stores a bit as a physical state: a voltage that is high or low, a tiny region magnetized one way or the other, a small charge present or absent. Telling two states apart is easy even when the signal is weakened or disturbed, because the gap between them can be wide. Telling ten levels apart in the same range would mean narrow gaps, and a small disturbance could turn a seven into an eight. The Pennsylvania machine of 1946 did compute in decimal, with a ring of ten switching circuits for each digit, but nearly every machine since has used two states, because two is the most reliable number of states to build. Electronics shows how much disturbance a two-level signal can tolerate.

One bit says little, so bits are grouped. A group of eight bits is a byte, the standard unit of computer storage since the 1960s. How many patterns can eight bits make? Each added bit doubles the count, because every old pattern can be followed by either a zero or a one. One bit gives two patterns, two bits give four, three bits give eight, and eight bits give two hundred fifty-six.

To read those patterns as numbers, we use place value, the same idea as decimal. In decimal each place is worth ten times the place to its right: ones, tens, hundreds. In binary each place is worth two times the place to its right: ones, twos, fours, eights, sixteens, thirty-twos, and so on.

Here is a worked case: convert the binary number one, zero, zero, one, one, zero to decimal.

Step one: label the places from the right. The rightmost digit is in the ones place, then come the twos, fours, eights and sixteens, and the leftmost digit is in the thirty-twos place.

Step two: note which places hold a one. Reading from the left, the thirty-twos place holds one, the sixteens and eights hold zero, the fours holds one, the twos holds one, and the ones holds zero.

Step three: add the values of those places. Thirty-two plus four plus two is thirty-eight.

Now the other direction: convert forty-five to binary.

Step one: find the largest place value that fits. Sixty-four is too big, so start with thirty-two. Forty-five minus thirty-two leaves thirteen.

Step two: work down the places. Sixteen does not fit in thirteen, so that digit is zero. Eight fits, leaving five. Four fits, leaving one. Two does not fit, so zero. One fits, leaving nothing.

Step three: read off the digits in order: one, zero, one, one, zero, one. Check it: thirty-two plus eight plus four plus one is forty-five.

Long strings of bits are hard for people to read and easy to miscopy, so programmers use hexadecimal, a base-sixteen system. Its digits are zero to nine, followed by the first six letters of the alphabet for the values ten to fifteen. Its usefulness comes from one fact: sixteen is two times two times two times two, so one hexadecimal digit stands for exactly four bits. To convert, split the bits into groups of four from the right and replace each group by its digit. Forty-five in eight bits is zero, zero, one, zero, then one, one, zero, one. The first group is two, and the second is thirteen, written D. So forty-five is two D in hexadecimal. A full byte is always exactly two hexadecimal digits, which is why memory contents and color codes are so often written that way.

Your turn. Convert the hexadecimal number C three into binary and then into decimal. Answer before going on.

C is twelve, which is one, one, zero, zero. Three is zero, zero, one, one. Together they make one, one, zero, zero, zero, zero, one, one. In decimal that is one hundred twenty-eight plus sixty-four plus two plus one, which is one hundred ninety-five. You can check it another way: C three means twelve sixteens and three ones, and twelve sixteens are one hundred ninety-two.

The usual mistake is to think the computer stores hexadecimal, or that hexadecimal numbers are a different kind of number. Memory holds only bits. Hexadecimal is a way of writing those bits for human eyes, just as forty-five, two D, and one, zero, one, one, zero, one are three spellings of the same quantity. A related point carries through the rest of this module: a byte has no meaning on its own. The same eight bits can be a number, a letter or part of a color, depending on how a program reads them.

You can now say why computers use two states, count the patterns a group of bits can make, convert between binary and decimal in both directions, and use hexadecimal as shorthand for groups of four bits.

## Key ideas

- A bit is one of two values, zero or one, and computers use two states because two widely separated states are the easiest to tell apart reliably.
- Each added bit doubles the number of patterns, so a byte of eight bits has two hundred fifty-six patterns.
- In binary each place is worth twice the place to its right, so one, zero, zero, one, one, zero is thirty-two plus four plus two, which is thirty-eight.
- Converting a decimal number to binary means taking the largest place values that fit, so forty-five becomes one, zero, one, one, zero, one.
- One hexadecimal digit stands for exactly four bits, so a byte is two hexadecimal digits, and forty-five is two D.
- Hexadecimal is only a way of writing bits for people, and a byte's meaning depends on how a program reads it.

# Fractions and Floating Point

On 25 February 1991, during the Gulf War, a Patriot missile battery at Dhahran in Saudi Arabia failed to intercept an incoming Scud missile, which struck a barracks and killed twenty-eight American soldiers. A report by the United States General Accounting Office traced the failure to a number any child can write: one tenth. The system counted time in tenths of a second and turned the count into seconds by multiplying by one tenth, a value it held in twenty-four bits. It could not hold one tenth exactly, and the battery had been running for about one hundred hours. Why can a computer not store one tenth, and what happens when it tries?

Begin with how fractions work in binary. In decimal, the places after the point are worth tenths, hundredths and thousandths. In binary they are worth halves, quarters, eighths and sixteenths, each half the one before. A fraction can be written exactly in binary only if it is a sum of finitely many of those pieces. One half is zero point one in binary. Three quarters is zero point one, one.

Here is the worked case: write one tenth in binary by repeated doubling. Each doubling moves the fraction one binary place to the left, and whatever crosses past the point is the next digit.

Step one: double one tenth to get two tenths. It is less than one, so the first digit after the point is zero.

Step two: double to four tenths. Still less than one, so the digit is zero.

Step three: double to eight tenths. Zero again.

Step four: double to sixteen tenths, which is one and six tenths. The digit is one; keep the six tenths.

Step five: double six tenths to twelve tenths, which is one and two tenths. The digit is one; keep the two tenths.

Step six: notice that we are back at two tenths, where step two began, so the digits now repeat forever. One tenth in binary is zero point zero, followed by zero, zero, one, one repeating without end.

The reason is the same one that makes one third endless in decimal. A fraction in lowest terms ends in binary only if its denominator is a power of two. Ten is two times five, and the factor five can never be cleared. So a machine with any fixed number of bits must cut one tenth off somewhere and keep an approximation.

For the Patriot, the error in its stored tenth was less than one ten-millionth of a second per tick. But one hundred hours is three million six hundred thousand ticks, and by then the clock had drifted by about a third of a second. A Scud covers more than one and a half kilometers a second, so the system looked for the target more than half a kilometer from where it really was, and never fired.

The Patriot used fixed-point numbers, with the binary point at a set place. Most programs use floating point instead, a binary form of scientific notation. Just as a scientist writes a huge distance as a few significant digits times a power of ten, floating point stores a sign, a fixed number of significant bits, and a power of two that slides the binary point left or right. The common sixty-four-bit format, set by an international standard, keeps fifty-three significant bits, about sixteen decimal digits, and its powers of two reach from about ten to the minus three hundred eighth power up to about ten to the three hundred eighth.

That range is enormous, but it does not escape the problem. One tenth still needs infinitely many bits, so it is stored as the nearest value that fits, which matches one tenth for the first seventeen places after the decimal point and then differs. Rounding errors follow. Add one tenth to a running total ten times, and a typical program ends with zero point nine nine nine nine nine nine nine nine nine nine nine nine nine nine nine nine, sixteen nines, rather than one. Each addition rounds its result to the nearest value it can store, and the small roundings do not cancel. A program that tests whether that total equals one gets the answer no.

Here is a check. Which of these can a computer store exactly in binary: one half, three eighths, one fifth? Answer before going on.

One half and three eighths can be stored exactly, because their denominators, two and eight, are powers of two; three eighths is zero point zero, one, one in binary. One fifth cannot, because its denominator has the factor five, so its binary digits repeat forever, just like those of one tenth.

The usual mistake is to think more bits would solve the problem. More bits shrink the error, as the move from thirty-two-bit to sixty-four-bit numbers did, but one tenth is never exact in any number of binary places. Two habits follow. First, never test two computed fractions for exact equality; test whether they lie within a small tolerance of each other. Second, when exact decimal amounts matter, as with money, count in whole units such as cents, or use a decimal number type built for the job. Whole numbers are exact in binary as long as they stay within range, as the previous lesson showed.

You can now explain how floating point stores a number, convert a simple fraction to binary by doubling, say which fractions binary can hold exactly, and guard a program against the rounding errors that follow.

## Key ideas

- Floating point stores a sign, a fixed number of significant bits and a power of two, a binary form of scientific notation.
- A fraction in lowest terms has a finite binary form only if its denominator is a power of two, so one half and three eighths are exact and one tenth and one fifth are not.
- Doubling one tenth again and again shows that its binary digits repeat forever: zero point zero, then zero, zero, one, one without end.
- Each stored result is rounded, so adding one tenth ten times gives a total just below one, and exact equality tests on fractions fail.
- The 1991 Patriot failure at Dhahran came from one tenth stored in twenty-four bits, an error that grew to about a third of a second after one hundred hours.
- More bits shrink rounding error but never remove it, so programs compare within a tolerance and count money in whole cents.

# Whole Numbers and Overflow

In 2015 the United States Federal Aviation Administration ordered airlines to cut and restore power to every Boeing seven eighty-seven at regular intervals. The reason was a software counter inside the units that control the plane's generators. If the airplane stayed powered for two hundred forty-eight days, the counter would overflow, all the units could shut down at once, and the airplane would lose its alternating-current electrical power. Why would a counter fail after that particular length of time, and why does a counter fail at all?

The answer begins with a fact from the previous lesson. A group of bits has a fixed number of patterns: eight bits give two hundred fifty-six, sixteen bits give sixty-five thousand five hundred thirty-six, and thirty-two bits give a little over four billion. Programs store whole numbers in fixed-size groups like these, chosen in advance. Read as plain binary, eight bits hold zero to two hundred fifty-five. Add one to two hundred fifty-five, and the true answer needs a ninth bit that does not exist. The carry is lost, and the stored result is zero. This is overflow: an arithmetic result too large for its container, which wraps around to the other end of the range.

Negative numbers need a scheme too. The one nearly every computer uses is called two's complement, and its idea is easy to state: the leftmost bit counts as negative. In four bits, the places are worth negative eight, four, two and one. So zero, one, one, one is four plus two plus one, which is seven, the largest value. One, zero, zero, zero is negative eight, the smallest. One, one, one, one is negative eight plus seven, which is negative one. Four bits therefore hold negative eight to seven, and eight bits hold negative one hundred twenty-eight to one hundred twenty-seven. There is always one more negative value than positive, because zero uses up one of the patterns whose leftmost bit is zero.

Here is a worked case in four bits.

Step one: write five. It is zero, one, zero, one.

Step two: find negative five by the standard recipe: flip every bit, then add one. Flipping gives one, zero, one, zero. Adding one gives one, zero, one, one.

Step three: check it by place values. Negative eight plus two plus one is negative five. The recipe works because flipping every bit of a four-bit number turns it into negative one minus that number, and adding one corrects that to the negative.

Step four: add five and negative five as plain binary. Zero, one, zero, one plus one, zero, one, one gives one, zero, zero, zero, zero, which is five bits long. The fifth bit falls off the end, leaving zero, zero, zero, zero. The ordinary adding circuit gave the right answer with no special handling of the sign. That is why two's complement won: subtraction becomes adding a negative, on the same hardware.

Step five: now overflow. Add six and three, zero, one, one, zero plus zero, zero, one, one. The sum is one, zero, zero, one. Read as two's complement, that is negative eight plus one, which is negative seven. The true answer, nine, does not fit in the range, so two positive numbers have added up to a negative one.

The usual mistake is to think the leftmost bit is only a minus sign stuck on the front, so that one, zero, one, one would mean negative three. Some early machines did store numbers that way. Under two's complement, though, the leftmost bit carries a weight, and one, zero, one, one is negative five.

Now back to the airplane. The directive said only that a counter would overflow after two hundred forty-eight days. The number itself is a strong clue. A thirty-two-bit signed counter tops out just above two billion one hundred forty-seven million. If it counts hundredths of a second, that limit divided by one hundred is about twenty-one and a half million seconds. Dividing by the eighty-six thousand four hundred seconds in a day gives about two hundred forty-eight and a half days. The match is close enough that outside engineers widely took it to be the cause.

Your turn. A sixteen-bit signed number tops out at thirty-two thousand seven hundred sixty-seven; a value too big for that size destroyed the first Ariane five rocket less than a minute after its launch in June 1996. If a sixteen-bit signed counter counted seconds, about how many hours would pass before it overflowed? Answer before going on.

Thirty-two thousand seven hundred sixty-seven seconds divided by the three thousand six hundred seconds in an hour is just over nine hours. With a counter that small, a program left running overnight fails.

A wider counter is the usual cure. Many older systems count seconds since the start of 1970 in a signed thirty-two-bit number, which overflows in January 2038 and jumps back to December 1901. Sixty-four bits push the limit far past any date that matters.

You can now give the range of any number of bits, signed or unsigned, write a negative number in two's complement, and predict when a counter will overflow.

## Key ideas

- A fixed number of bits holds a fixed range of whole numbers, and a result outside that range overflows and wraps around to the other end.
- In two's complement the leftmost bit counts as negative, so four bits hold negative eight to seven and eight bits hold negative one hundred twenty-eight to one hundred twenty-seven.
- To negate a two's complement number, flip every bit and add one, so five, written zero, one, zero, one, becomes one, zero, one, one.
- Two's complement lets the same adding circuit handle subtraction, but adding six and three in four bits overflows to negative seven.
- A thirty-two-bit signed counter of hundredths of a second overflows after about two hundred forty-eight days, matching the Boeing seven eighty-seven directive of 2015.
- Wider counters push the limit away, which is why signed thirty-two-bit clocks counting seconds from 1970 fail in 2038.

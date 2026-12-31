# Logic Levels and Binary Representation

Copy a cassette tape, then copy the copy, and after ten generations the hiss has grown loud enough to bury the quiet passages. Copy a music file ten thousand times and the last copy is identical to the first, down to every bit. Both travel as voltages on wires that pick up the same noise. Why does one signal decay while the other survives untouched?

The answer is that a digital circuit agrees to care about only two conditions. An analog signal uses every value of voltage, so any disturbance changes the message. A digital signal is read as either low or high, and a disturbance changes nothing unless it is large enough to push a low into the high range or the reverse. These two conditions are called logic levels. In the usual convention, called positive logic, low stands for the binary digit zero and high stands for the binary digit one. One binary digit is called a bit.

Here is the key point: neither level is a single voltage. Each is a range. Take a long-established family of five-volt logic chips. An input is guaranteed to read as zero anywhere from zero up to eight tenths of a volt, and guaranteed to read as one anywhere from two volts up to the supply. Between eight tenths of a volt and two volts lies an undefined region, where a chip may read either way. A healthy signal passes through that region only briefly, while it is switching.

A logic input acts like the comparator from the op-amp module, reporting only which side of a threshold the voltage falls on. A logic output is a transistor switch driven hard into cutoff or full conduction, which is why it sits near ground or near the supply.

Now the part that makes digital signals tough. The same chips promise more at their outputs than they demand at their inputs. A low output is at most four tenths of a volt, and a high output is at least two point four volts. Work out what that buys. First, a high output of at least two point four volts arrives at an input that needs only two volts, leaving four tenths of a volt to spare. Second, a low output of at most four tenths of a volt arrives at an input that accepts anything up to eight tenths, again leaving four tenths to spare. That spare amount is called the noise margin. Third, apply it. Suppose a worst-case high output of two point four volts loses three tenths of a volt along a long wire. It arrives at two point one volts, still above two volts, so the receiving gate reads a one. That gate then produces a fresh output of at least two point four volts. The error has not been passed on. It has been erased.

That answers the opening. Every gate restores the signal to a clean level, so a thousand stages later the bits are exactly what they were, while a thousand analog amplifiers would each add noise that piles up.

Now a check. A low output of four tenths of a volt picks up half a volt of interference on the way to the next chip. Is the result guaranteed to be read correctly? Answer before going on. Four tenths plus five tenths is nine tenths of a volt. That is above the eight-tenths limit for a guaranteed zero and below the two volts needed for a one, so it lands in the undefined region. The chip might read it either way. The noise exceeded the margin, and the guarantee is gone.

The usual mistake is to picture a one as exactly five volts and a zero as exactly zero, and to suspect a fault whenever a meter shows two point eight volts on a high line. Any voltage inside the guaranteed range is a perfectly good one. A related mistake is to assume that an unconnected input reads as zero. It floats, drifting with stray charge, so designers tie unused inputs to the supply or to ground, often through a resistor of about ten kilohms called a pull-up or pull-down resistor.

So far we have single bits. Group several bits and they can stand for a number, using the binary system. In decimal, each place is worth ten times the place to its right. In binary, each place is worth twice the place to its right: ones, twos, fours, eights, and so on. Throughout this course, binary numbers are spoken digit by digit, from left to right, so one zero one one means four binary digits, not the number one thousand and eleven.

Read one zero one one. The leftmost digit sits in the eights place, the zero in the fours place, the next one in the twos place, and the last one in the ones place. Eight plus zero plus two plus one is eleven. Try one yourself: what number is one one zero one? Eight plus four plus zero plus one gives thirteen.

Each added bit doubles the number of patterns. Four bits give sixteen patterns, so they count from zero to fifteen. Eight bits, called a byte, give two hundred fifty-six patterns, from zero to two hundred fifty-five. The hardware only moves highs and lows; an agreed code decides whether a pattern means a number, a letter or a sound sample.

You can now explain why a digital signal survives noise that would ruin an analog one, compute a noise margin from a chip's limits, and read a binary number from its place values.

## Key ideas

- A digital input reads any voltage in a low range as zero and any voltage in a high range as one, with an undefined region between the two.
- In a common five-volt logic family, outputs promise at most four tenths of a volt low and at least two point four volts high, while inputs need eight tenths and two volts, leaving a noise margin of four tenths of a volt.
- Each gate regenerates a clean output level, so noise smaller than the margin is erased at every stage instead of accumulating.
- An unconnected input floats and reads unpredictably, so unused inputs are tied high or low, often through a pull-up or pull-down resistor.
- In binary each place is worth twice the place to its right, so one zero one one is eleven and eight bits represent zero to two hundred fifty-five.

# Logic Levels and Binary Representation

Everything in electronics so far has been analog. A voltage could be any value at all, three volts, three point one, three point one four, and every tiny change carried meaning. That richness has a price. Every wire picks up a little noise, every amplifier adds a little distortion, and every copy of a signal is slightly worse than the original. Digital electronics takes a radically different approach. It agrees to care about only two conditions, low and high, and in exchange it gains signals that can be copied, stored, and sent across the world without degrading at all.

The two conditions are called logic levels. By the most common convention, called positive logic, a low voltage stands for the binary digit zero and a high voltage stands for the binary digit one. A single binary digit is called a bit. Neither level is a single exact voltage. Each is a range, and the gap between the ranges is what makes digital circuits so tough.

A classic example comes from a long-lived family of five volt logic chips. Any input voltage from zero up to zero point eight volts is guaranteed to be read as a zero. Any input voltage from two volts up to the five volt supply is guaranteed to be read as a one. Voltages between zero point eight and two volts are a forbidden zone: the chip might read them either way, so a properly working circuit only passes through that zone briefly while switching.

The outputs of those chips are held to a stricter standard than the inputs. A low output must be no higher than zero point four volts, and a high output must be at least two point four volts. Compare those numbers with the input thresholds. A high output of at least two point four volts arrives at an input that needs only two volts, leaving four tenths of a volt to spare. A low output of at most zero point four volts arrives at an input that accepts anything up to zero point eight, again with four tenths of a volt to spare. That spare amount is called the noise margin. Noise, interference, or voltage lost along a wire can disturb the signal by up to that much, and the receiving chip still reads it correctly.

Better still, each logic gate restores its signal. Suppose a high signal sags to two point two volts after a long trace on a circuit board. The next gate reads it as a one and produces a crisp new high output near its full value. The small error is not passed along; it is erased. Chain a thousand gates together and the last signal is as clean as the first. An analog signal sent through a thousand amplifiers would arrive buried in noise.

Modern chips often run from three point three volts, one point eight volts, or less, because lower voltages switch faster and waste less energy. Their thresholds are usually expressed as fractions of the supply. A typical rule is that anything above seventy percent of the supply counts as high and anything below thirty percent counts as low. Connecting chips that use different supply voltages needs care. A five volt output fed directly into a three point three volt input can push current into the smaller chip and damage it, so designers add simple circuits called level shifters between them.

Now for what those bits represent. A single bit can say yes or no, on or off, true or false. Group bits together and they can represent numbers, using the binary number system. In our everyday decimal system, each place is worth ten times the place to its right: ones, tens, hundreds. In binary, each place is worth twice the place to its right: ones, twos, fours, eights, sixteens, and so on.

Read the binary number one, zero, one, one from left to right. The leftmost one sits in the eights place, the zero in the fours place, the next one in the twos place, and the last one in the ones place. Add eight, zero, two, and one, and you get eleven. Going the other way, the decimal number two hundred becomes one, one, zero, zero, one, zero, zero, zero in eight bits: one hundred twenty-eight plus sixty-four plus eight makes two hundred.

A group of eight bits is called a byte. A byte can hold two to the eighth power different patterns, which is two hundred fifty-six, so it can represent the whole numbers from zero to two hundred fifty-five. Every extra bit doubles the range. Sixteen bits give sixty-five thousand five hundred thirty-six patterns, and thirty-two bits give more than four billion. The same patterns can stand for letters, colors, sound samples, or instructions to a processor. The meaning comes from an agreed code; the hardware just moves highs and lows.

Two practical points round out the picture. First, an input left unconnected does not reliably read as zero. It floats, drifting with stray charge and noise, and may flicker between values. Designers tie unused inputs firmly high or low, often through a resistor called a pull-up or pull-down resistor, typically around ten kilohms. Second, switching between levels is never truly instant. Each transition takes a few billionths of a second, and during it the voltage passes through the forbidden zone. Digital designs therefore wait until signals have settled before reading them, an idea that returns when we study memory and clocks.

With two dependable voltage levels and a way to count with them, we are ready to build circuits that make logical decisions.

## Key ideas

- Digital circuits represent each bit with a range of voltages, usually low for zero and high for one, with a forbidden zone between the ranges.
- Outputs are held to tighter limits than inputs, and the difference is a noise margin that lets signals survive interference.
- Every logic gate regenerates a clean signal, so digital information can pass through many stages without degrading.
- In binary, each place is worth twice the place to its right, so eight bits can represent the whole numbers from zero to two hundred fifty-five.
- Unused inputs must be tied high or low, often through a pull-up or pull-down resistor, because a floating input reads unpredictably.

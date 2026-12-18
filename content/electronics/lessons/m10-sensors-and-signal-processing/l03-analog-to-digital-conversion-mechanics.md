# Analog-to-Digital Conversion Mechanics

A conditioned sensor signal is a smooth, continuous voltage. A microcontroller understands only patterns of bits. The circuit that turns one into the other is the analog to digital converter, often just called a converter in this lesson. It measures a voltage and reports it as a whole number. Nearly every sensor reading you see on a screen, from a thermostat's temperature to a phone's recorded voice, has passed through one.

The key idea is that a converter does not measure a voltage exactly. It sorts the voltage into one of a fixed number of bins. The number of bins depends on how many bits the converter produces. A converter with some number of bits has two raised to that number of possible output codes. An eight-bit converter has two hundred fifty-six codes, a ten-bit converter has one thousand twenty-four, and a twelve-bit converter has four thousand ninety-six.

Those codes are spread across a voltage span set by a reference voltage. The size of one bin, called the step size or the least significant bit, equals the reference voltage divided by the number of codes. Take a ten-bit converter with a three point three volt reference. Three point three volts divided by one thousand twenty-four is about three point two two millivolts. Every input voltage is reported as a whole number of these steps. An input of exactly one volt is one divided by three point three times one thousand twenty-four, about three hundred ten point three steps, so the converter reports the code three hundred ten. Converting back, three hundred ten steps of three point two two millivolts each is about zero point nine nine nine volts. The small difference is called quantization error, and it can never be larger than about one step. More bits mean smaller steps and less error.

The reference voltage matters as much as the bit count. If the reference is off by one percent, every reading is off by one percent, no matter how many bits the converter has. Precision designs use a dedicated reference chip rather than the possibly noisy supply voltage.

Before conversion, the input must hold still. A converter takes a little time to do its work, and if the voltage changes partway through, the result is garbled. So most converters begin with a sample-and-hold circuit: an electronic switch, a small capacitor, and a buffer. While the switch is closed, the capacitor charges to follow the input. At the moment of sampling, the switch opens and the capacitor holds that voltage steady while the converter measures it. This is one of the buffer uses we met in the op-amp module.

Several designs do the actual conversion, each with its own trade-off between speed, precision, and cost.

The fastest is the flash converter. It compares the input against every possible threshold at once using a separate comparator for each one. An eight-bit flash converter needs two hundred fifty-five comparators fed from a long chain of equal resistors, and logic that turns their outputs into a binary code. It can convert billions of times per second, which suits oscilloscopes and radio receivers, but each extra bit doubles the number of comparators, so flash designs rarely exceed eight bits.

The workhorse of microcontrollers is the successive approximation converter. It plays a game of higher or lower, like guessing a number between one and one hundred by always splitting the range in half. It contains one comparator and a small digital to analog converter that can produce any trial voltage. Here is a four-bit example with a reference of three point two volts, so each step is two tenths of a volt, and an input of two point three volts. First, it tries the halfway point, one point six volts. The input is higher, so the first bit is one. Next it tries two point four volts. The input is lower, so the second bit is zero. Then it tries two volts. The input is higher, so the third bit is one. Finally it tries two point two volts. The input is higher, so the last bit is one. The answer is one, zero, one, one, which is eleven steps, or two point two volts, the bin that contains two point three volts. A converter with some number of bits needs that many trials, so a twelve-bit conversion takes twelve steps. These converters typically manage from thousands to a few million readings per second.

When precision matters more than speed, designers use a sigma-delta converter. It uses a very simple, coarse converter running extremely fast, many times faster than the final reading rate, and feeds back its errors so that they average out. Digital filtering then combines thousands of these rough measurements into one fine result. Sigma-delta converters reach twenty-four bits, with steps of well under a millionth of the reference, and they appear in digital audio equipment and in kitchen and laboratory scales.

A fourth type, the dual-slope or integrating converter, charges a capacitor from the input for a fixed time and then measures how long a known reference takes to discharge it. It is slow, but very accurate and naturally rejects power line hum if its charging time is a whole number of hum cycles. Many handheld multimeters use it.

Real converters fall short of their bit count. Noise, small errors in step size, and drift with temperature mean a twelve-bit converter may deliver only ten or eleven bits that are truly trustworthy. Datasheets express this as the effective number of bits.

A converter answers the question of how finely a single voltage is measured. The next lesson asks a different question: how often must we measure a changing signal to capture it faithfully?

## Key ideas

- An analog to digital converter sorts an input voltage into one of two raised to its bit count possible codes.
- The step size equals the reference voltage divided by the number of codes, so a ten-bit converter with a three point three volt reference has steps of about three point two two millivolts.
- A sample-and-hold circuit freezes the input on a capacitor so it stays steady during conversion.
- Flash converters are fastest, successive approximation converters search bit by bit and dominate microcontrollers, and sigma-delta converters trade speed for very high resolution.
- Accuracy depends on the reference voltage and on noise, so the effective number of bits is often lower than the nominal bit count.

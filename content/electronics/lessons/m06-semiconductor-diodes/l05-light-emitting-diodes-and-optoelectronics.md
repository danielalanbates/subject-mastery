# Light-Emitting Diodes and Optoelectronics

The 2014 Nobel Prize in Physics went to Isamu Akasaki, Hiroshi Amano and Shuji Nakamura for inventing efficient blue light-emitting diodes. Red and green ones had existed for decades, but the prize committee singled out blue because it made bright, energy-saving white light from diodes possible. Why should one color be so much harder to make than another, and what decides the color of a diode's light at all?

A light-emitting diode, or LED, is a p-n junction built from a material chosen so that recombination gives off light. Recall what happens under forward bias: electrons pour across the junction into the p side and holes into the n side, and they recombine, each free electron dropping back into a broken bond. Freeing an electron took at least the band gap of energy, so when it drops back, about that much energy is released. The question is where the energy goes.

In silicon it goes almost entirely into heat. The reason is a detail of silicon's crystal. There, an electron and a hole cannot recombine on their own; a vibration of the lattice must take part, and that route rarely produces light. In materials such as gallium arsenide and gallium nitride, an electron and a hole can recombine directly, and the energy commonly leaves as a single particle of light, called a photon. Turning electric current into light this way is called electroluminescence.

Now the color. A photon's energy fixes its wavelength, and for visible light we see wavelength as color. A handy rule connects them: the wavelength in nanometers is about one thousand two hundred forty divided by the photon's energy in electronvolts. Since each photon carries about one band gap of energy, the material's band gap sets the color.

Here is the worked case. Step one: a red LED's photons carry about one point nine electronvolts, and one thousand two hundred forty divided by one point nine is about six hundred fifty nanometers, which is red. Step two: gallium arsenide has a band gap of about one point four electronvolts, giving about eight hundred seventy nanometers. That is infrared, beyond what eyes can see, and infrared LEDs are what television remote controls use. Step three: blue light near four hundred sixty nanometers needs photons of about two point seven electronvolts, so it needs a material with a wide band gap that also forms a good p-n junction. Gallium nitride fit, but growing good crystals of it and making a working p-type side defeated researchers for years. Solving those problems was the prize.

The same arithmetic sets an LED's voltage. Each electron that crosses the junction and recombines gives up, at most, the energy the circuit gave it, and an electronvolt is exactly the energy an electron gains through one volt. So to make photons of about one point nine electronvolts, the LED needs at least about one point nine volts. Red LEDs typically drop about two volts when lit, and blue and white ones about three.

Check yourself. Can a single one-and-a-half-volt cell light a red LED directly? Decide before going on. No. The cell gives each electron only one and a half electronvolts of energy, less than the one point nine a red photon carries, so the junction barely conducts and no useful light comes out.

An LED is still a diode, so its current climbs steeply with voltage, and its brightness follows the current. It must be driven through something that sets the current. Take a nine-volt battery, a blue LED that drops about three volts, and a desired current of ten milliamps. The resistor must take the remaining six volts, so its value is six volts divided by one hundredth of an ampere, six hundred ohms. The resistor then turns six volts times ten milliamps, sixty milliwatts, into heat, while the LED receives three volts times ten milliamps, thirty milliwatts. Only a third of the battery's power reaches the LED, which is why lighting built for efficiency avoids burning off the extra voltage in a resistor.

White light is the payoff of the blue LED. Most white LEDs are blue LEDs coated with a phosphor, a material that absorbs some of the blue light and gives it off again as yellow. Blue and yellow together look white to the eye.

The usual mistake is to think an LED's color comes from its colored plastic. Many LEDs do have tinted cases, partly so that you can tell their color while they are off. But a red LED in a clear case still shines red, because the color is set by the band gap of the semiconductor inside.

Optoelectronics also runs the other way. In a photodiode, a junction is reverse biased, and a photon with more than the band gap of energy can break a bond inside the depletion region. The field there sweeps the freed electron and hole apart, producing a current that grows with the light. Silicon's band gap of about one point one electronvolts means silicon detectors respond to visible light and to infrared out to about 1100 nanometers. Put an LED and a photodiode facing each other in one sealed package, and you have an optoisolator: a signal crosses an insulating gap as light, with no electrical connection, keeping a low-voltage control circuit separate from equipment connected to household wiring.

You can now explain why some junctions glow and silicon does not, predict an LED's color and minimum voltage from its photon energy, and size the resistor that sets its current.

## Key ideas

- In an LED, recombining electrons and holes release their energy as photons, which happens readily in materials such as gallium nitride but rarely in silicon.
- Each photon carries about one band gap of energy, and the wavelength in nanometers is about one thousand two hundred forty divided by that energy in electronvolts.
- Red photons of about one point nine electronvolts are near six hundred fifty nanometers and blue photons of about two point seven electronvolts near four hundred sixty, and an LED needs at least its photon energy in volts.
- A nine-volt battery driving a three-volt blue LED at ten milliamps needs a six-hundred-ohm resistor, which wastes twice the power the LED receives.
- An LED's color comes from its band gap, not its plastic, and most white LEDs are blue LEDs with a yellow phosphor.
- A reverse-biased photodiode turns absorbed photons into current, and an optoisolator uses an LED and a photodiode to pass a signal across an insulating gap.

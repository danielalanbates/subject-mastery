# Detecting Errors Through Dimensional Analysis

Open an American hydraulics manual to the Manning equation, which predicts how fast water flows in an open channel, and you will find a constant of one point four eight six at the front. Open a metric manual to the same equation and the constant is exactly one. The difference is the cube root of the number of feet in a meter, and it is there because the equation, as engineers use it, does not balance its units. The constant quietly carries the units that the formula leaves out. How can an engineer tell when a formula is sound, and when it is hiding something?

The tool is dimensional analysis. Every physical quantity has dimensions, the combination of length, mass and time it is built from. A velocity is a length per time. A stress, the force per area carried inside a material, has the dimensions of force per area, the same as pressure, measured in pascals. A correct physical equation obeys three rules. Both sides have the same dimensions. Every term added or subtracted has the same dimensions. And whatever goes inside a logarithm, an exponential or a sine must reduce to a pure number, because those functions cannot carry meters or seconds.

The Manning equation fails the first rule in its usual form, which is why it works only in the units it was written for. Such empirical formulas, fitted to experiments, are useful, but they must be fed exactly the units their source states.

Here is a worked case. An engineer checks a colleague's spreadsheet for the stress in the wall of a steel pipe under internal pressure. The pipe has a radius of five hundred millimeters, a wall ten millimeters thick, and an internal pressure of two megapascals. The spreadsheet's formula is pressure times radius divided by the wall thickness squared.

Step one, find the correct formula by reasoning. Imagine slicing the pipe in half along its length. The pressure pushes the two halves apart with a force equal to the pressure times the diameter times the length. Two strips of wall, each as thick as the wall, hold them together. Setting the two forces equal gives a wall stress of pressure times diameter over twice the thickness, which is pressure times radius over thickness.

Step two, check its dimensions. Pressure has dimensions of force per area. Radius over thickness is a length over a length, a pure number. So the result is a force per area, a stress, as it should be.

Step three, check the spreadsheet. Pressure times radius over thickness squared is force per area, times length, over length squared. One length is left in the bottom. The result is a stress per meter, which is not a stress at all. The formula is wrong, without a single number entered.

Step four, see why this matters. With the inputs in megapascals and millimeters, the correct formula gives two times five hundred over ten, one hundred megapascals. The spreadsheet gives two times five hundred over one hundred, ten megapascals. Ten megapascals looks like an ordinary stress, and it is ten times too low. Had the inputs been entered in meters and pascals, the same wrong formula would have given ten billion, an obvious absurdity. Whether the error shows depends on the units you happen to use. The dimensional check catches it every time.

Step five, know the check's limit. The stress along the pipe's length, from the pressure on its end caps, is pressure times radius over twice the thickness. That formula has the same dimensions as the first one. If you confuse the two, a factor of two goes missing and dimensional analysis cannot see it. Pure numbers carry no dimensions, so a missing two, pi or one half always passes the check.

Here is the usual mistake. People treat a dimensional check as proof. Passing the check means a formula could be right. Failing it means it is certainly wrong. To catch errors in pure numbers, use a second test: an independent derivation like the sliced pipe, a limiting case where the answer is obvious, or a comparison with a known result. A related mistake is to convert the inputs of an empirical formula like Manning's into new units without changing its constant, which silently corrupts every answer it gives.

Now a check. A spreadsheet computes the power a pump delivers to water as the pressure rise across the pump times the flow rate. Pressure is in pascals and flow is in cubic meters per second. Does the formula give a power, and what is the result for a rise of two hundred kilopascals at five hundredths of a cubic meter per second? Answer before going on. A pascal is a newton per square meter. Times cubic meters per second, it leaves newton meters per second, which are joules per second, which are watts. So the formula passes. Two hundred thousand times five hundredths is ten thousand watts, ten kilowatts. The check confirms the form but not the whole story: the motor must supply more than ten kilowatts, because the pump wastes some energy, and no dimensional check will tell you how much.

Errors caught this way cost minutes. A real pressure system is still designed to its governing code and checked by a qualified engineer.

You can now check any formula for consistent dimensions, spot units hidden in an empirical constant, and say what a dimensional check can and cannot prove.

## Key ideas
- A correct physical equation has the same dimensions on both sides, the same dimensions in every added term, and pure numbers inside functions such as logarithms and sines.
- Empirical formulas such as the Manning equation hide units in their constants, which is why its constant is one point four eight six in feet and one in meters.
- The stress in a pipe wall is pressure times radius over thickness, and a spreadsheet using thickness squared gives a stress per meter, so it fails the check before any number is entered.
- For a two-megapascal pipe of radius five hundred millimeters and wall ten millimeters, the correct stress is one hundred megapascals, while the faulty formula gives a plausible but unsafe ten.
- A dimensional check can prove a formula wrong but never right, because missing pure numbers such as a factor of two have no dimensions to reveal them.

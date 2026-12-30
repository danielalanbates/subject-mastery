# Converting Units with Precision

One pound of force is, by definition, exactly four point four four eight two two one six one five two six zero five newtons. The digits are not a measurement. They come from multiplying the exact mass of a pound, zero point four five three five nine two three seven kilograms, by the exact standard gravity of the definition, nine point eight zero six six five meters per second squared. Nobody needs fifteen digits to size a bolt. So when do the digits matter, and how does an engineer convert between unit systems without losing either accuracy or track of the units?

The method rests on one idea. A conversion factor is a fraction whose top and bottom are the same quantity in different units, so the fraction is equal to one, as the Chemistry lesson Unit Conversions explains. Multiplying by one changes how a quantity is written without changing the quantity. You write each factor the way up that makes the unwanted unit cancel, and you write the units at every step, so the canceling is visible.

Engineering adds two demands. The first is that factors for areas and volumes must be raised to the same power as the unit. An inch is twenty-five point four millimeters, so a square inch is twenty-five point four times twenty-five point four, six hundred forty-five point one six square millimeters. A cubic inch is that times twenty-five point four again. The second demand is to know which factors are exact. The inch, the pound and the pound-force are exact by definition. A factor you remember as four point four is not, and rounding it early carries an error of about one percent into everything that follows.

The stakes are not academic. In September 1999, NASA lost the Mars Climate Orbiter because one team's software reported thruster impulse in pound-force seconds where the navigation software expected newton-seconds. Every such firing was misread by a factor of about four point four five, and over months of small corrections the errors placed the spacecraft far too low as it reached Mars. No single calculation was hard. The units simply were not carried across a boundary between two teams.

Here is a worked case. A hydraulic hose from an American supplier is rated for three thousand pounds per square inch. The rest of the machine is designed in megapascals. What is the rating in megapascals?

Step one, write the target. A megapascal is a newton per square millimeter, so convert pounds to newtons and square inches to square millimeters.

Step two, convert the force. One pound-force is about four point four four eight newtons; keep the full factor in the calculator.

Step three, convert the area, squaring the factor. One square inch is six hundred forty-five point one six square millimeters, exactly.

Step four, combine. One pound per square inch is four point four four eight newtons spread over six hundred forty-five point one six square millimeters, which is about zero point zero zero six eight nine five newtons per square millimeter. That is the same as about zero point zero zero six eight nine five megapascals.

Step five, scale. Three thousand times zero point zero zero six eight nine five is about twenty point six eight. The hose is rated for about twenty point seven megapascals.

Step six, check against a memorized ratio. One megapascal is about one hundred forty-five pounds per square inch. Three thousand divided by one hundred forty-five is about twenty point seven. The two routes agree.

How many digits should the answer keep? No more than the input deserves. Three thousand is a round catalog figure, so about twenty point seven megapascals says all the input knows. The full factor stayed inside the calculation so that rounding happens once, at the end.

Here is the usual mistake. People convert a squared unit with an unsquared factor. To turn pounds per square inch into newtons per square millimeter, they divide by twenty-five point four once instead of by six hundred forty-five point one six. The result is too large by a factor of twenty-five point four, a hose that claims over five hundred megapascals. Written units catch it, because an inch is left over that will not cancel. A related trap is mixing mass and force. A pound of mass and a pound of force share a name, and only the second converts to newtons by four point four four eight.

Now a check. For decades the most common American structural steel had a specified minimum yield strength of thirty-six thousand pounds per square inch. Metric tables give the same steel two hundred fifty megapascals. Convert the American figure and decide whether the tables agree. Answer before going on. Thirty-six thousand times zero point zero zero six eight nine five is about two hundred forty-eight megapascals. The metric figure of two hundred fifty is that value rounded to a convenient number, so the two tables describe the same steel.

When a conversion feeds a safety decision, the rated value, the converted value and the factor used all belong in the calculation record, so a checker can repeat it, and the design itself follows the governing code and a qualified engineer's review.

You can now build conversion factors that equal one, square or cube them for areas and volumes, keep exact factors at full precision until the end, and use written units to catch a missing factor.

## Key ideas
- A conversion factor is a fraction equal to one, so multiplying by it changes the units without changing the quantity, and written units show whether the factor is the right way up.
- Factors for areas and volumes must be raised to the same power as the unit, so a square inch is exactly six hundred forty-five point one six square millimeters.
- One pound of force is exactly four point four four eight two two one six one five two six zero five newtons, the exact pound mass times exact standard gravity.
- Three thousand pounds per square inch is about twenty point seven megapascals, and thirty-six thousand is about two hundred forty-eight, which tables round to two hundred fifty.
- The Mars Climate Orbiter was lost in 1999 because thruster impulse given in pound-force seconds was read as newton-seconds, an error of about four point four five.

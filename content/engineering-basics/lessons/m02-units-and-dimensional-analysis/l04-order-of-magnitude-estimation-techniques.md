# Order-of-Magnitude Estimation Techniques

Before a ten-story office building is designed in any detail, someone has to answer a blunt question: will the ground hold it up? The answer decides whether the budget needs deep foundations and a soil investigation before anything else. Nobody has drawn a column yet. The answer has to come from powers of ten.

An order of magnitude is a power of ten: ten, a hundred, a thousand. An order-of-magnitude estimate aims only to find which power of ten an answer falls near, as the Physics lesson Significant Figures and Estimation sets out. This lesson adds three techniques an engineer uses to make such estimates trustworthy: arithmetic in exponents, decomposition into factors you can bound, and the geometric mean for turning a range into a single figure.

First, arithmetic in exponents. Ten to the fourth times ten to the third is ten to the seventh, because multiplying powers of ten adds their exponents, and dividing subtracts them. Round each factor to a power of ten, and multiplication becomes addition you can do aloud.

Second, decomposition. A quantity you cannot guess, such as a building's weight, is split into factors you can: floor area, weight per square meter of floor, number of floors.

Third, the geometric mean. When you can say only that a factor lies between a low and a high value, the best single guess is the square root of their product. It is the midpoint on a scale of ratios: as many times larger than the low value as it is smaller than the high one.

Here is the worked case. The building has ten stories, each about thirty by thirty-three meters, so each floor covers about a thousand square meters.

Step one, the total floor area. Ten floors of ten to the third square meters gives ten to the fourth square meters.

Step two, bound the weight per square meter of floor. A reinforced concrete floor slab about twenty centimeters thick, with concrete at about two thousand four hundred kilograms per cubic meter, has about four hundred eighty kilograms per square meter, call it five hundred. That is a firm lower bound, since every floor has at least a slab. Beams, columns, walls, finishes and contents add to it, but it is hard to see them adding more than three times the slab again, so take an upper bound of two thousand kilograms per square meter.

Step three, take the geometric mean. Five hundred times two thousand is a million, and its square root is one thousand. So use ten to the third kilograms per square meter of floor.

Step four, the mass and weight. Ten to the fourth square meters times ten to the third kilograms per square meter is ten to the seventh kilograms, ten thousand metric tons. Multiplying by gravity, about ten meters per second squared, gives a weight of about ten to the eighth newtons.

Step five, the pressure on the ground. If that weight is spread over the building's footprint of ten to the third square meters, the pressure is ten to the eighth divided by ten to the third, ten to the fifth pascals, which is one hundred kilopascals.

Step six, compare. The International Building Code, used across the United States, lists presumptive bearing values for ordinary soils, from clays to sandy gravels, of roughly seventy to one hundred fifty kilopascals. The estimate lands inside that band. So it has done its job: this foundation is not obviously easy, the soil must be investigated, and the budget should allow for a mat or for piles. A geotechnical engineer and the governing code set the real allowable pressure.

Notice how much uncertainty the answer can carry. Each factor might be off by a factor of two. If the errors are independent, some push up and some push down, so the product is usually off by less than the worst case. And the decision, investigate and budget for a heavier foundation, would be the same whether the true pressure were seventy kilopascals or one hundred fifty.

Here is the usual mistake. With a wide range, people average the ends. For bounds of five hundred and two thousand, the ordinary average is one thousand two hundred fifty, which leans toward the high end. The distortion grows with the range. For bounds of ten and one thousand, the ordinary average is five hundred five, fifty times the low bound and only half the high bound, while the geometric mean is one hundred, ten times from each. When you know a quantity only within factors, average on the scale of factors.

A second mistake is false precision. Writing ninety-eight kilopascals because gravity is nine point eight one implies a knowledge of the building that nobody has yet. Report one hundred kilopascals, and say it is an order-of-magnitude figure.

Now a check. The owner asks for twenty stories instead of ten on the same footprint. What bearing pressure does the estimate give, and what does it suggest? Answer before going on. Twice the floors gives twice the weight on the same area, about two hundred kilopascals. That is above the band ordinary soil is allowed, so spread footings are unlikely to work, and the project should expect a mat or piles reaching firmer ground. The estimate changed the plan before a single drawing existed.

You can now multiply and divide in powers of ten by adding and subtracting exponents, decompose a quantity into factors you can bound, and turn a range into a single estimate with the geometric mean.

## Key ideas
- Multiplying powers of ten adds their exponents and dividing subtracts them, which turns rough multiplication into addition that can be done aloud.
- Decomposition splits a quantity that cannot be guessed, such as a building's weight, into factors that can be bounded, such as floor area and weight per square meter.
- The geometric mean of a low and a high bound, the square root of their product, is the best single guess when a quantity is known only within factors.
- A ten-story building of ten to the fourth square meters of floor at about ten to the third kilograms per square meter presses about one hundred kilopascals onto a thousand-square-meter footprint.
- An order-of-magnitude answer is enough when the decision would be the same anywhere within its likely error, as investigating the soil is for seventy or one hundred fifty kilopascals.

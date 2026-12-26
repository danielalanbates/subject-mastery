# Significant Figures and Estimation

On 16 July 1945, at the first nuclear test in the New Mexico desert, Enrico Fermi stood at a base camp about sixteen kilometers away holding scraps of paper. As the blast wave arrived he let them fall, saw them carried about two and a half meters, and from that one crude measurement estimated the energy released as about ten thousand tons of TNT. Later careful analyses put it at roughly twice that. A number good only to within a factor of two sounds poor, yet it was valuable, because Fermi knew how good it was. That raises the question running through this lesson: how many digits does a number deserve?

Every measurement has an uncertainty, and the digits you write should say how large it is. Two words help. Accuracy is how close a measurement is to the true value. Precision is how finely and repeatably it is stated. A clock that is consistently ten minutes fast is precise but not accurate.

The significant figures of a measurement are the digits that carry real information: every digit you are sure of, plus one final digit that you estimate. Suppose a tape measure is marked in centimeters and a table edge falls between the seventy-four and seventy-five centimeter marks, a little closer to seventy-five. You can write zero point seven four seven meters. The seven and the four are certain, the final seven is your estimate, and the measurement has three significant figures. Writing zero point seven four six eight two would claim a precision the tape cannot give.

Zeros need care. Zeros at the front of a small number, as in zero point zero zero four two kilograms, only place the decimal point, so that number has two significant figures. Zeros between other digits count, so one hundred five has three. Zeros at the end after a decimal point count, because someone measured them: twelve point zero zero meters claims precision to the nearest centimeter. Zeros at the end of a whole number, as in one thousand five hundred, are ambiguous. Scientific notation removes the doubt. One point five times ten to the third claims two significant figures, and one point five zero zero times ten to the third claims four.

Calculations must not invent precision. When you multiply or divide, round the answer to as many significant figures as the least precise input has. A floor measured as three point six two meters by two point one meters gives a calculator product of seven point six zero two square meters. The two point one has only two significant figures, so the area is seven point six square meters. When you add or subtract, the rule is about decimal places instead: the answer stops at the last decimal place that every input reaches. Twelve point four seven meters plus three point two meters is fifteen point six seven on a calculator. But the second length is known only to the tenth of a meter, so the sum is fifteen point seven meters. To round, look at the first digit you drop: five or more rounds up, less than five leaves the kept digit alone.

Here is the usual mistake: copying every digit the calculator shows. The calculator does not know how good your inputs were. Seven point six zero two square meters looks more careful than seven point six, but it is less honest, because the last two digits are noise.

Now the other extreme. An order of magnitude estimate keeps only the nearest power of ten, a number with essentially one significant figure. Such quick, rough calculations are often called Fermi problems. They catch absurd answers and tell you whether a careful calculation is worth doing.

Here is a worked case: roughly what mass of air fills a room five meters long, four meters wide and three meters high?

Step one: find the volume. Five times four times three is sixty cubic meters.

Step two: recall the density of air near sea level and room temperature, about one point two kilograms per cubic meter. Rounding to one is fine for an estimate.

Step three: multiply. Sixty cubic meters times one point two kilograms per cubic meter is about seventy kilograms. Using one instead gives sixty, the same order of magnitude.

Step four: check the sense. The air in an ordinary room has about the mass of an adult person, on the order of a hundred kilograms, or ten to the second. That surprises most people, which is exactly what estimation is for: it corrects the feeling that air weighs nothing.

Now a check. A cart covers two point zero meters, timed with a stopwatch at four point two seven seconds. What speed should you report? Answer before going on.

The calculator gives zero point four six eight three meters per second, and more digits after that. The distance has two significant figures and the time has three, so the answer gets two. The speed is zero point four seven meters per second. Reporting more digits would claim you knew the distance to the millimeter, when you knew it only to the tenth of a meter.

You can now count the significant figures in a measurement, carry them honestly through a calculation, and make a one-digit estimate that tells you the scale of an answer before you compute it carefully.

## Key ideas

- Significant figures are the digits you are sure of plus one estimated digit, so the way a number is written states its uncertainty.
- Leading zeros never count, zeros between digits always count, trailing zeros after a decimal point count, and scientific notation settles whether trailing zeros in a whole number count.
- A product or quotient keeps as many significant figures as its least precise input, while a sum or difference stops at the last decimal place every input reaches.
- An order of magnitude estimate keeps only the nearest power of ten, and the air in a room five by four by three meters has a mass of about seventy kilograms, roughly ten to the second.
- Fermi's estimate of the first nuclear test's energy was off by about a factor of two yet useful, because its uncertainty was understood.

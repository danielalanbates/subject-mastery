# First Order Linear Equations

Swallow a tablet and the drug does not reach the bloodstream at once. It passes from the gut into the blood over time, while the liver and kidneys clear it. The level in the blood rises, peaks and falls, and drug labels often report the time of that peak. Where does the peak come from, and how can we compute it?

A first order differential equation is linear when it can be written this way: the derivative of y, plus p of x times y, equals q of x, where p and q are functions of x alone. The unknown y and its derivative appear only to the first power, never multiplied together and never inside a root or a sine. When q is zero the equation is separable; otherwise it usually is not.

The trick runs the product rule backward. The derivative of m times y is m times the derivative of y, plus the derivative of m, times y. Multiply the whole linear equation by a function m whose derivative is p times m. The left side becomes m times the derivative of y, plus p times m times y, which is exactly the derivative of m times y, and one integration finishes the job. Which function has derivative p times itself? E raised to an antiderivative of p, by the chain rule. That function is called the integrating factor.

Here is the worked case, with made-up numbers. A patient swallows one hundred milligrams. The drug leaves the gut at a rate proportional to the amount there, with constant two per hour. By the decay law from the module on applications of integration, the gut then holds one hundred e to the negative two t milligrams after t hours. It passes drug into the blood at twice that: two hundred e to the negative two t milligrams per hour. The body clears the blood at a rate proportional to the amount there, with constant one per hour. Let B be the amount in the blood, starting at zero.

Step one: write the equation. The derivative of B equals what comes in minus what goes out: two hundred e to the negative two t, minus B. In standard form, the derivative of B plus B equals two hundred e to the negative two t. Here p is the constant one.

Step two: find the integrating factor. An antiderivative of one is t, so the factor is e to the t.

Step three: multiply through. The left side, e to the t times the derivative of B plus e to the t times B, is the derivative of e to the t times B. The right side becomes two hundred e to the negative two t times e to the t, which is two hundred e to the negative t.

Step four: integrate both sides. E to the t times B equals negative two hundred e to the negative t, plus a constant c. At time zero, B is zero, so zero equals negative two hundred plus c, and c is two hundred.

Step five: divide by the factor. B equals two hundred e to the negative t, minus two hundred e to the negative two t.

Step six: check. The derivative of B is negative two hundred e to the negative t, plus four hundred e to the negative two t. Adding B leaves two hundred e to the negative two t, as required, and B starts at zero.

The derivative of B is zero when four hundred e to the negative two t equals two hundred e to the negative t, that is, when e to the negative t equals one half. That happens at t equal to the natural logarithm of two, about zero point six nine hours, or about forty-two minutes. Then B is two hundred times one half, minus two hundred times one quarter: fifty milligrams. Two facts confirm it. At that moment the gut holds twenty-five milligrams and has been passing two times twenty-five, fifty milligrams per hour, into the blood, while the blood loses one times fifty, also fifty per hour. The peak is the moment inflow equals outflow. And the accounts balance: twenty-five in the gut, fifty in the blood and twenty-five already cleared make the full hundred.

The usual mistake is to add the constant after dividing by the integrating factor. Without it, step four gives e to the t times B equals negative two hundred e to the negative t, and dividing gives negative two hundred e to the negative two t. A constant added now and fitted to the start gives two hundred minus two hundred e to the negative two t, which climbs toward two hundred milligrams, twice the dose swallowed. It fails the check. The constant must be divided by the factor too.

Your turn. For positive x, solve the derivative of y plus y over x equals x. What is the integrating factor, and what is the general solution? Answer before going on.

Here p is one over x, an antiderivative is the natural logarithm of x, and e raised to that is x itself. Multiplying through, the left side becomes the derivative of x times y, and the right side becomes x squared. Integrating, x times y equals one third x cubed plus c. So y equals one third x squared plus c over x.

You can now put a linear equation in standard form, build its integrating factor, solve it with the constant in the right place, and check the answer.

## Key ideas

- A first order linear equation has the form the derivative of y plus p of x times y equals q of x, and it is usually not separable when q is not zero.
- Multiplying by the integrating factor, e raised to an antiderivative of p, turns the left side into the derivative of the factor times y, by the product rule.
- For a made-up tablet of one hundred milligrams, the blood holds two hundred e to the negative t minus two hundred e to the negative two t milligrams after t hours.
- That level peaks at the natural logarithm of two hours, about forty-two minutes, at fifty milligrams, the moment when inflow from the gut equals clearance.
- The constant of integration must be added before dividing by the integrating factor; added afterward, it predicts twice the swallowed dose in the blood.

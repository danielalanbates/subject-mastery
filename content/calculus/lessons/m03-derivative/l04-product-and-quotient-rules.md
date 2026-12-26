# Product and Quotient Rules

A made-up concert hall charges forty dollars a ticket and sells five hundred tickets a week. The manager is raising the price by two dollars a week, and sales are dropping by ten tickets a week. Is weekly revenue rising or falling right now, and how fast? Multiplying the two rates, two dollars times negative ten tickets, gives negative twenty dollars per week. That answer is wrong, even in its sign. Seeing why gives the product rule.

Look at one week of change. The price goes from forty to forty-two dollars, and sales from five hundred to four hundred ninety. Revenue, price times sales, goes from twenty thousand dollars to 20,580, a rise of five hundred eighty. The price rise earns two dollars more on all five hundred tickets, one thousand dollars. The ten lost tickets cost forty dollars each, four hundred dollars. And the two changes together, two extra dollars on ten lost tickets, take away another twenty. One thousand, minus four hundred, minus twenty, is five hundred eighty.

Now shrink the time step. Over any short time, revenue changes by three parts: the change in price times the sales, plus the price times the change in sales, plus the change in price times the change in sales. Divide by the time step and let it shrink. The first two parts become rates. The third part is a product of two small changes, so even after dividing by the time step it keeps one small change as a factor, and it goes to zero. In the limit, revenue changes at forty times negative ten, plus five hundred times two. That is negative four hundred plus one thousand, or six hundred dollars per week. Revenue is rising.

That is the product rule. If a function is the product of f of x and g of x, its derivative is f prime of x times g of x, plus f of x times g prime of x. Differentiate each factor in turn, keeping the other, and add. Each factor's change is weighted by the current size of the other factor.

A quotient yields to the same idea. Call the quotient q, equal to f over g, where g is not zero. Then f is the product of q and g. By the product rule, f prime is q prime times g, plus q times g prime. Solving for q prime, replacing q by f over g and clearing fractions gives the quotient rule. The derivative of f over g is g times f prime, minus f times g prime, all over g squared. In short: bottom times derivative of top, minus top times derivative of bottom, over bottom squared.

Here is the worked case, from a made-up dye test. Dye is poured into a stream, and its concentration at a gauge downstream, t hours later, is ten t over the quantity t squared plus four, in milligrams per liter. How fast is it changing, and when does it peak?

Step one: name the parts. The top is ten t, with derivative ten. The bottom is t squared plus four, with derivative two t.

Step two: bottom times derivative of top is ten times the quantity t squared plus four, or ten t squared plus forty.

Step three: top times derivative of bottom is ten t times two t, or twenty t squared.

Step four: subtract. Ten t squared plus forty, minus twenty t squared, leaves forty minus ten t squared, which is ten times the quantity four minus t squared.

Step five: divide by the bottom squared. The rate of change is ten times the quantity four minus t squared, over the quantity t squared plus four, all squared.

Step six: read it. At one hour the rate is ten times three, over five squared, which is thirty over twenty-five, or one point two milligrams per liter per hour. The top is zero when t is two, so the concentration levels off at two hours, at twenty over eight, which is two point five milligrams per liter. After that it falls. At four hours the concentration is two, as at one hour, but the rate is negative zero point three: the same level, now falling slowly.

The usual mistake is the opening's: taking the derivative of a product to be the product of the derivatives. For x times x, that would give one times one, which is one, but x times x is x squared, whose derivative is two x. In the quotient rule the usual slip is the order of subtraction. Reversing it flips the sign of the answer, and here it would have the dye level falling during its first two hours.

Your turn. Use the product rule to find the derivative of x times the square root of x, at x equal to four. Then check it with the power rule. Answer before going on.

The first factor, x, has derivative one. The second, the square root of x, has derivative one over two times the square root of x. The product rule gives the square root of x, plus x over two times the square root of x. At four that is two, plus four over four, which is three. As a check, x times the square root of x is x to the three halves, and the power rule gives three halves times the square root of x, which at four is three halves times two, or three.

You can now differentiate products and quotients, and explain where the two terms of the product rule come from.

## Key ideas

- The derivative of f times g is f prime times g, plus f times g prime, because each factor's change is weighted by the current size of the other.
- In the made-up concert hall, revenue rises at six hundred dollars per week, not the negative twenty that multiplying the rates suggests.
- The product of two small changes vanishes in the limit, which is why the product rule has two terms.
- The derivative of f over g is g times f prime, minus f times g prime, all over g squared, wherever g is not zero.
- For ten t over the quantity t squared plus four, the derivative is ten times the quantity four minus t squared, over the bottom squared, so the level peaks at t equal to two.

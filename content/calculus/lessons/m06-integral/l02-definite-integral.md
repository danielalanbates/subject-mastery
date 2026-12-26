# The Definite Integral

In 1854 Bernhard Riemann, applying for the right to lecture at the University of Göttingen, submitted an essay on a question that troubled mathematicians of his day: which functions can be written as sums of sines and cosines? Along the way he had to decide exactly which functions have a well-defined area under them, and he gave the definition still taught today. Riemann died in 1866, and the essay was published only after his death. When do sums of thin rectangles settle on one number, and what is that number?

Augustin-Louis Cauchy had already defined the integral of a continuous function as a limit of sums, in 1823. Riemann's version asks for less and covers more. Take a function f on the closed interval from p to q. Split the interval into pieces, choose a sample point in each piece, and form a Riemann sum: function value times width, added up. Now make the pieces thinner and thinner, so that even the widest one shrinks toward zero. If the sums approach one single number, however the sample points are chosen, that number is the definite integral of f from p to q, and f is called integrable. It is written the integral from p to q of f of x, d x. The number p is the lower limit and q the upper limit.

The notation is Leibniz's. In a manuscript of October 1675 he wrote an elongated letter s, for the Latin summa, meaning sum. The d x after the function recalls the width of each thin piece. The symbol says what the definition does: add up heights times tiny widths.

Here is the worked case: the integral from zero to two of the quantity two x plus one, d x, computed straight from the definition.

Step one: split the interval from zero to two into n equal pieces. Each has width two over n. Use the right end of each piece as its sample point. The right end of the k-th piece is two k over n.

Step two: find the height there. Two times two k over n, plus one, is four k over n, plus one.

Step three: add the areas. Each rectangle's area is its height times two over n. The plus one in each height contributes two over n, and there are n rectangles, so together those parts make two. The rest is eight over n squared, times the sum of the whole numbers from one to n.

Step four: use the sum of the whole numbers from one to n, which is n times the quantity n plus one, over two. Pairing the first with the last, the second with the second to last, and so on shows why. Eight over n squared, times that sum, simplifies to four, plus four over n.

Step five: put it together. The Riemann sum is six, plus four over n. With ten pieces it is six point four. With one hundred it is six point zero four.

Step six: take the limit. As n grows without bound, four over n goes to zero, and the sums approach six. Left ends give six minus four over n, which approaches six from below. So the integral is six. As a check, the region under the line is a trapezoid of width two whose sides have heights one and five. Its average height is three, and three times two is six.

Riemann's definition also says when there is no integral. Consider a function described by Dirichlet, equal to one at every rational number and zero at every irrational number, on the interval from zero to one. Every piece, however thin, contains numbers of both kinds. Choose rational sample points and every sum is one. Choose irrational ones and every sum is zero. The sums never settle, so the function has no integral in Riemann's sense. Every function continuous on a closed interval is integrable, and so is a bounded function with only finitely many jumps.

When the function is negative, each product of height and width is negative. So the definite integral counts area below the horizontal axis as negative. It measures net signed area: area above, minus area below. Two rules follow from the sums. Swapping the limits reverses the sign, and integrals over side-by-side intervals add.

The usual mistake is to read every integral as a total area. The integral from negative one to one of x, d x, is zero. The graph is a line through the origin, with a triangle of area one half below the axis on the left and one of area one half above it on the right, and they cancel. The total shaded area is one, but the integral is zero. Total area needs the interval split where the function changes sign, with the sizes of the pieces added.

Your turn. Find the integral from zero to three of the quantity x minus one, d x, using areas of triangles. Answer before going on.

The line crosses the axis at one. From zero to one it lies below, forming a triangle with base one and height one, area one half, counted as negative. From one to three it lies above, forming a triangle with base two and height two, area two. The integral is two minus one half, which is three halves, even though the total shaded area is five halves.

You can now state what a definite integral is, compute one from its definition for a simple function, and read it as net signed area.

## Key ideas

- The definite integral from p to q of f of x, d x, is the single number that Riemann sums approach as the pieces become arbitrarily thin, whatever sample points are chosen.
- For two x plus one from zero to two, right-end sums equal six plus four over n, so the integral is six, matching the area of a trapezoid.
- A function equal to one at rationals and zero at irrationals has no Riemann integral, because its sums can be made one or zero.
- The definite integral measures net signed area, counting area below the axis as negative, so the integral from negative one to one of x is zero.
- Leibniz's integral sign, first written in 1675, is an elongated s for summa, and the d x recalls the width of each thin piece.

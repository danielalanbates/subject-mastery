# The Binomial Theorem

The Victorian scientist Francis Galton built a board to show how chance piles up into a pattern. Balls drop in at the top and fall through rows of pins. At each pin a ball bounces left or right, and at the bottom it lands in one of a row of bins. Pour in many balls and the bins never fill evenly. They make a hump, tallest in the middle and thin at the edges. The shape of that hump is a row of Pascal's triangle, and the reason is the binomial theorem.

The lesson on the binomial theorem in the sequences module built Pascal's triangle and used it to expand powers of a sum. Rows are numbered from zero, so row two is one, two, one, and row four is one, four, six, four, one. Each inside entry is the sum of the two above it, and the entry in position k of row n, counting positions from zero, is n choose k.

Here is the worked case: a board with four rows of pins. Step one: describe a path. A ball meets four pins, and at each it goes left or right, so a path is a sequence of four choices, such as left, right, right, left. Step two: count all paths. Two choices at each of four pins gives two to the fourth, or sixteen, paths. Step three: decide what fixes the bin. Every right bounce moves the ball one step to the right, so the bin depends only on how many of the four bounces were to the right, from zero to four. The order of the bounces does not matter. Step four: count the paths into each bin. To land in the bin for exactly two right bounces, choose which two of the four pins sent the ball right, which is four choose two, or six ways. Doing the same for zero, one, three and four right bounces gives one, four, four and one. Step five: check. One plus four plus six plus four plus one is sixteen, every path counted once. If each bounce is equally likely to go either way, all sixteen paths are equally likely, so the middle bin catches six sixteenths, or three eighths, of the balls, while each edge bin catches only one sixteenth. That is the hump.

Now the algebra. Write L for a left bounce and R for a right one, and multiply out the quantity L plus R, to the fourth. Multiplying four copies of L plus R means choosing L or R from each copy and writing the choices side by side, so the full expansion is a list of all sixteen paths, each as a string of four letters. Collecting like terms groups the paths by how many Rs they contain. There is one term L to the fourth, then four times L cubed R, six times L squared R squared, four times L R cubed, and one R to the fourth. The binomial theorem says the same for every power. In the quantity x plus y, to the n, the term with y to the k has coefficient n choose k, because it counts the sequences of n choices that pick y exactly k times.

The same row counts other things because they are the same choice in disguise. Subsets of a four-element set by size: choosing which elements to include is choosing which pins send the ball right. Shortest walks on a city grid that go two blocks east and two blocks north: choosing which two of the four blocks go east gives six routes. Sequences of four coin tosses with exactly two heads: six again.

Two identities fall out by substituting numbers into the expansion. Put both L and R equal to one. The left side becomes two to the fourth, sixteen, and the right side becomes the sum of the row. The same substitution makes row n add up to two to the n, the subset count from the lesson on what sets are. Now put L equal to one and R equal to negative one. The left side is zero to the fourth, which is zero, and the right side alternates: one minus four plus six minus four plus one, which must be zero too. In subset terms, a four-element set has as many subsets of even size, one plus six plus one, as of odd size, four plus four. Each is eight.

The usual mistake is to misnumber the rows. Counting from the top, the row one, four, six, four, one is the fifth row printed, and it is tempting to call it row five. It is row four, the row for four pins, four elements or the fourth power, because the top row is row zero. Positions also start at zero: the first entry of a row is n choose zero.

Your turn. A board has five rows of pins. How many paths lead to the bin for exactly two right bounces, and what fraction of balls should land there? Answer before going on.

Choose which two of the five pins send the ball right: five choose two, which is five times four over two, or ten paths. There are two to the fifth, or thirty-two, paths in all, so the fraction is ten thirty-seconds, which is five sixteenths. Row five reads one, five, ten, ten, five, one, and ten sits in position two.

You can now read a row of Pascal's triangle as paths, subsets, routes or coin sequences, and explain the binomial theorem and its row sums by counting choices.

## Key ideas

- Entry k of row n of Pascal's triangle, counting both from zero, is n choose k, the number of ways to make k of one choice among n two-way choices.
- On a board with four rows of pins, the sixteen paths land in five bins in the numbers one, four, six, four and one.
- Expanding the quantity L plus R, to the n, lists every sequence of n choices, so the coefficient of L to the quantity n minus k, times R to the k, is n choose k.
- Setting both terms to one shows that row n sums to two to the n, and setting one to negative one shows a nonempty set has equally many even-sized and odd-sized subsets.
- The row one, four, six, four, one is row four, because the top row is row zero.

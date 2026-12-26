# Arc Length and Physical Applications

In 1967 Benoit Mandelbrot published a paper in the journal Science titled "How Long Is the Coast of Britain?" Using measurements gathered by Lewis Fry Richardson, he noted that a coastline measured with a shorter ruler comes out longer. The shorter ruler follows smaller bays and headlands, and the total keeps growing as the ruler shrinks. For a smooth curve the opposite happens: ever shorter chords add up to totals that settle on one number. That number is the length of the curve. This lesson computes it, then uses the same move, chopping into pieces simple enough to measure, to find work and mass.

Start with length. Take a curve y equals f of x from p to q, and look at a short piece over a step d x. Over that step the curve rises by about its slope times the step, f prime of x times d x. The piece is nearly the long side of a right triangle whose other sides are d x across and f prime of x times d x up. By Pythagoras its length is d x times the square root of the quantity one plus the square of f prime of x. Add the pieces and let them shrink: the arc length is the integral from p to q of the square root of the quantity one plus the square of f prime of x, d x. The argument needs a slope at every point that changes smoothly, which is exactly what a coastline lacks.

Here is the worked case: the length of the curve y equals two thirds of x to the three halves, from x equal to zero to x equal to three. The curve starts flat at the origin and bends upward.

Step one: find the slope. The power rule gives two thirds times three halves times x to the one half. The constants multiply to one, so f prime of x is the square root of x.

Step two: square the slope. The square of the square root of x is just x.

Step three: build the integrand. One plus x, under a square root, gives the square root of the quantity one plus x.

Step four: integrate from zero to three. An antiderivative is two thirds of the quantity one plus x, to the three halves. At three, one plus x is four, and four to the three halves is eight, so the value is sixteen thirds. At zero it is two thirds. The length is sixteen thirds minus two thirds, which is fourteen thirds, about four point six seven.

Step five: check against a straight line. The curve ends at height two thirds of three to the three halves, which is two times the square root of three, about three point four six. The straight chord to that point has length the square root of nine plus twelve, the square root of twenty-one, about four point five eight. The curve is slightly longer, as it must be.

The same chopping handles work. When a constant force moves an object, the work done is the force times the distance moved, in joules when force is in newtons and distance in meters. Suppose a rope twenty meters long, with a mass of half a kilogram per meter, hangs down a well, and you haul all of it up to the rim. The force is not one fixed amount over one fixed distance, so chop the rope. A short piece of length d y hanging y meters below the rim has mass one half times d y, and weight that mass times g, about nine point eight meters per second squared. So the piece weighs four point nine times d y newtons and must rise y meters. Its work is four point nine y, d y. The total is the integral from zero to twenty of four point nine y, d y, which is four point nine times twenty squared over two, or nine hundred eighty joules.

The usual mistake in such problems is to multiply the whole weight by the whole distance. The rope weighs about ninety-eight newtons, and ninety-eight times twenty is one thousand nine hundred sixty joules, exactly double. The error is to pretend every piece travels twenty meters. Only the bottom piece does. The top piece barely moves, and on average a piece rises ten meters. The integral keeps track of each piece's own distance.

Mass works the same way. A rod that gets denser along its length has a linear density, mass per meter, that depends on position. A short piece of length d x at position x has mass nearly the density there times d x, and the rod's mass is the integral of the density along its length.

Your turn. A rod two meters long has density three plus x kilograms per meter, where x is the distance in meters from its lighter end. What is its mass? Answer before going on.

The mass is the integral from zero to two of three plus x, d x. An antiderivative is three x plus x squared over two, which at two is six plus two, so the mass is eight kilograms. A check: the density grows steadily from three to five, so its average is the value at the midpoint, four, and four kilograms per meter over two meters is eight.

You can now find the length of a smooth curve, the work done against a changing force and the mass of an uneven rod, all by one move: name a small piece, measure it simply, and integrate.

## Key ideas

- Arc length is the integral of the square root of the quantity one plus the square of f prime of x, from Pythagoras on each small piece.
- The curve y equals two thirds of x to the three halves has length fourteen thirds from zero to three, slightly longer than its chord of about four point five eight.
- Work is found by adding force times distance over small pieces, so hauling a twenty-meter rope of half a kilogram per meter takes about nine hundred eighty joules.
- Multiplying the whole weight by the whole distance doubles the rope's work, because the pieces rise different distances.
- Mass is the integral of linear density, so a two-meter rod of density three plus x kilograms per meter has mass eight kilograms.

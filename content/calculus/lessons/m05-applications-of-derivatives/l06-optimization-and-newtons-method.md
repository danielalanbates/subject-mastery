# Optimization and Newton's Method

A builder has a made-up arch whose height, x meters out from its center line, is twelve minus x squared meters. It stands twelve meters tall in the middle and meets the ground about three and a half meters to either side. The builder wants a rectangular doorway under it, standing on the ground, with the largest possible area. How wide should it be? The answer comes from a zero of a derivative, and when that equation will not yield to algebra, Newton's method finishes the job.

An optimization problem asks for the largest or smallest value of some quantity under constraints. Name the quantity to be made best. Use the constraints to write it as a function of one variable. Find the interval of allowed values. Then use the closed interval method from earlier in this module: compare the values at the critical numbers and at the endpoints.

Here is the first worked case, the doorway.

Step one: name the variable. The doorway is centered under the arch, so let x be half its width. Its top corners must touch the arch, so its height is twelve minus x squared.

Step two: write the area. The width is two x and the height is twelve minus x squared, so the area is twenty-four x minus two x cubed.

Step three: find the interval. The half-width x runs from zero up to the square root of twelve, about three point four six, where the arch meets the ground. At both ends the doorway has no area.

Step four: differentiate and solve. The derivative is twenty-four minus six x squared, which is zero when x squared is four, so x is two.

Step five: compare. At two the doorway is four meters wide and eight meters tall, with area thirty-two square meters. The endpoints give zero, so thirty-two is the largest possible area.

Step six: answer the question that was asked. The doorway should be four meters wide. Its height, eight meters, is two thirds of the arch's height, and the same algebra shows that is true for any arch of this shape.

Here the equation was easy. Often it is a cubic or worse, with no tidy solution, and a root must be approximated.

Newton's method solves an equation f of x equals zero by repeated linear approximation. Start with a guess. Near the guess, replace the curve by its tangent line, and find where that line crosses zero. The tangent line starts at height f of the guess and falls or rises with slope f prime of the guess, so it reaches zero after a run of f of the guess divided by f prime of the guess. The next guess is the old guess minus that quotient. Then repeat.

Isaac Newton worked a version of this on the equation x cubed minus two x minus five equals zero, in a manuscript written around 1669 and published only decades later. Joseph Raphson published a simpler version in 1690, which is why the method is often called Newton-Raphson. The tangent-line form used today, stated with derivatives, was worked out later still.

Here is the second worked case, Newton's own equation.

Step one: name the parts. The function is x cubed minus two x minus five, and its derivative is three x squared minus two.

Step two: start at two. The function there is eight minus four minus five, which is negative one, and the derivative is ten. Negative one over ten is negative one tenth, and subtracting it gives two point one.

Step three: repeat at two point one. The function there is about zero point zero six one, and the derivative is about eleven point two three. Their quotient is about zero point zero zero five four, and subtracting it gives about two point zero nine four six.

Step four: check. The true root is about two point zero nine four five five, so two steps already give four correct decimal places. One more step gives about nine.

Why so fast? The first lesson of this module showed that a tangent line's error grows like the square of the step. So an error of one thousandth in a guess leaves an error of roughly a millionth in the next, and the number of correct digits roughly doubles each time.

The usual mistake is a careless starting guess. Where the tangent line is nearly level, it crosses zero far away. Start Newton's equation at zero instead of two. The tangent there has slope negative two, so the next guess is negative two and a half, in the wrong direction. Eleven guesses in a row land on negative numbers before the method finds its way. Choose a start near the root. Here the function is negative one at two and sixteen at three, so the intermediate value theorem puts a root between them.

Your turn. Take one step of Newton's method on x squared minus ten, starting at three, to estimate the square root of ten. Answer before going on.

At three the function is nine minus ten, or negative one, and the derivative, two x, is six. Subtracting negative one sixth gives three and one sixth, about three point one six seven. The true square root of ten is about three point one six two, so one step is already close.

You can now set up and solve an optimization problem on a closed interval, and use Newton's method when the equation that results will not yield to algebra.

## Key ideas

- An optimization problem is solved by writing the quantity as a function of one variable, finding its allowed interval, and comparing values at critical numbers and endpoints.
- The largest rectangular doorway under the arch of height twelve minus x squared is four meters wide and eight meters tall, with area thirty-two square meters.
- Newton's method replaces the curve by its tangent line at each guess, so the next guess is the old guess minus f over f prime.
- Starting at two on x cubed minus two x minus five, two Newton steps give about two point zero nine four six, with correct digits roughly doubling each step.
- A starting guess where the tangent is nearly level can send Newton's method far off, so the start should be near the root.

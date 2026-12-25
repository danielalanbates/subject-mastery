# Geometric Sequences and Series

Zeno of Elea, a Greek thinker of the fifth century BCE, argued that a runner can never finish a race. Before reaching the end, the runner must cover half the distance, then half of what remains, then half of that, and so on without end, and infinitely many tasks cannot all be done. We know the argument only through later writers, chiefly Aristotle. Part of the answer is a piece of arithmetic: a sum of infinitely many shrinking pieces can be an ordinary finite number. This lesson shows when, and why.

Zeno's pieces form a geometric sequence, in which each term is the previous term times a fixed number called the common ratio. The pieces one half, one quarter, one eighth have common ratio one half. The list three, six, twelve, twenty-four has ratio two. The list five, negative ten, twenty has ratio negative two. Where an arithmetic sequence adds the same amount at each step, a geometric one multiplies by the same factor, which makes it the whole-number version of the exponential functions met earlier in the course.

Call the common ratio r. To reach the second term, multiply the first by r once. To reach the third, multiply twice, and to reach the n-th, n minus one times. So the n-th term is the first term times r to the power of the quantity n minus one. For three, six, twelve, the sixth term is three times two to the fifth, which is three times thirty-two, or ninety-six.

Now a finite sum, as a worked case. A school spreads closure news with a phone tree. At the start only the principal knows. In the first round of calls, the principal phones three parents. In each later round, everyone just called phones three new people. After four rounds, how many people know? The total is one plus three plus nine plus twenty-seven plus eighty-one.

Step one: name the total S. Step two: multiply every term by the ratio, three. Three times S is three plus nine plus twenty-seven plus eighty-one plus two hundred forty-three. Step three: subtract the first line from the second. The terms three, nine, twenty-seven and eighty-one appear in both lines, so they cancel. What survives is two hundred forty-three minus one. So three S minus S, which is two S, equals two hundred forty-two. Step four: divide by two. The total S is one hundred twenty-one people. Step five: check by adding directly. One plus three is four, plus nine is thirteen, plus twenty-seven is forty, plus eighty-one is one hundred twenty-one.

The same shift and subtract works for any ratio other than one. Multiplying the sum by r slides every term one place along, so subtracting leaves only the term just past the end and the first term. So the sum of n terms is the first term times the quantity r to the n, minus one, all over the quantity r minus one. For the phone tree, that is two hundred forty-three minus one, over two, which is one hundred twenty-one. When r is one, the formula would divide by zero, but then every term is the same and the sum is simply n times the first term.

Now let the number of terms grow without end. Zeno's pieces start at one half with ratio one half. The runner's totals go one half, three quarters, seven eighths, and after ten pieces, 1,023 parts out of 1,024. The shortfall each time equals the last piece added, and it halves at every step, so the totals close in on one and never pass it. In the formula, the part that changes is r to the n. When r is between negative one and one, raising it to higher powers shrinks it toward zero. Drop it from the formula, and what remains is the first term times negative one, over the quantity r minus one, which is the first term over the quantity one minus r. For Zeno, one half over one half is one: the whole race. Making "settles at" fully precise is the job of limits, which belong to the separate subject of Calculus.

The usual mistake is to use that infinite formula when the ratio is too big. Try it on one plus two plus four plus eight, and so on. The first term over the quantity one minus r is one over negative one, which is negative one. That is an absurd total for positive numbers whose running sum grows without bound. The formula is earned only when the powers of r shrink, which happens exactly when r lies strictly between negative one and one. With any other ratio, an infinite geometric series has no finite sum.

Your turn. Which of these infinite series has a finite sum, and what is it: three plus six plus twelve and so on, or eight plus four plus two and so on? Answer before going on.

The first has ratio two, so its terms grow and it has no finite sum. The second has ratio one half, so its sum is eight over one half, which is sixteen. As a check, the running totals are eight, twelve, fourteen and fifteen, each one halfway from the last total to sixteen.

You can now recognize a geometric sequence by its constant ratio, find any term, add a finite run by shifting and subtracting, and tell when an infinite run has a finite total.

## Key ideas

- A geometric sequence multiplies by the same common ratio at every step, and its n-th term is the first term times the ratio to the power of the quantity n minus one.
- Multiplying a geometric sum by its ratio and subtracting the original cancels every term except the first and the one just past the end.
- The sum of n terms is the first term times the quantity r to the n, minus one, over the quantity r minus one, provided the ratio r is not one.
- An infinite geometric series has a finite sum, the first term over the quantity one minus r, exactly when r lies strictly between negative one and one.
- One plus three plus nine plus twenty-seven plus eighty-one is one hundred twenty-one, which is two hundred forty-three minus one, over two.

# Three Variables, Matrices and Row Reduction

About two thousand years ago, the Chinese text called the Nine Chapters on the Mathematical Art posed this problem. Three bundles of top-grade grain, two of medium and one of low yield thirty-nine dou, a measure of volume. Two of top, three of medium and one of low yield thirty-four. One of top, two of medium and three of low yield twenty-six. What does one bundle of each grade yield? The book solved it by laying the numbers out with counting rods in a rectangular array and subtracting one column from another, again and again. The answer is nine and a quarter dou for top grade, four and a quarter for medium and two and three quarters for low. That procedure is the method of this lesson.

With three unknowns you generally need three equations. A linear equation in x, y and z describes a flat plane in space, and a single solution is the one point where three planes meet, the way two walls and the floor of a room meet at a corner. The plan extends elimination from the previous lesson: use one equation to remove an unknown from the other two, then remove another, until one unknown is left.

Rewriting every x, y and z at each step is slow, so record only the numbers. An augmented matrix is a rectangular array with one row per equation. Each row lists the coefficients of x, y and z in order, then, after a dividing bar that stands for the equals sign, the constant. Here is the system for the worked case: x plus y plus z equals four, x plus two y plus three z equals nine, and x plus three y plus six z equals seventeen. Read aloud by rows, its matrix is: one, one, one, bar, four. One, two, three, bar, nine. One, three, six, bar, seventeen.

Three row operations are allowed. Swap two rows. Multiply a row by a number other than zero. Add a multiple of one row to another, which includes subtracting. Each matches something you may do to equations: reorder them, multiply both sides by the same number, or add one true equation to another. Why do they keep exactly the same solutions? Each can be undone. Swap back, multiply by the reciprocal, or subtract the same multiple again. Because the original system can always be recovered, no solution is gained or lost. Multiplying by zero is banned because it wipes out an equation and cannot be undone.

Now the worked case. Step one: clear the first column below the top row. Replace row two by row two minus row one, which gives zero, one, two, bar, five. Replace row three by row three minus row one, which gives zero, two, five, bar, thirteen. Step two: clear the second column below the middle row. Replace row three by row three minus two times row two. Two minus two is zero, five minus four is one, and thirteen minus ten is three, so the new row three is zero, zero, one, bar, three. Step three: notice the staircase. Each row now starts further right than the row above, with zeros below each leading entry. That shape is called row-echelon form. Step four: read from the bottom up, which is called back-substitution. The bottom row says z equals three. The middle row says y plus two z equals five, so y is five minus six, which is negative one. The top row says x plus y plus z equals four, so x is four plus one minus three, which is two. Step five: check in the original equations. Two minus one plus three is four. Two minus two plus nine is nine. Two minus three plus eighteen is seventeen. The solution is x equals two, y equals negative one, z equals three.

Clearing the entries above each leading entry as well, until each row names one unknown and its value, gives reduced row-echelon form. The whole method is often named Gaussian elimination, after Carl Friedrich Gauss, though the Nine Chapters shows it is far older.

The usual mistake is to forget the number after the bar. It belongs to the equation, so every row operation applies to it too. Suppose in step one you left row two's constant as nine. The rest of the work would then give z equals negative five, and that answer fails the check at once.

Row reduction also tells you when there is no single answer. A row that reads zero, zero, zero, bar, five says zero equals five, so the system has no solution: the three planes share no point. A row of all zeros says one equation was a combination of the others. With no contradiction and fewer useful rows than unknowns, there are infinitely many solutions.

Your turn. A system in two unknowns has the matrix: one, two, bar, five. Three, four, bar, eleven. Which row operation clears the three, and what is the solution? Answer before going on.

Replace row two by row two minus three times row one. Three minus three is zero, four minus six is negative two, and eleven minus fifteen is negative four, so the new row two is zero, negative two, bar, negative four. It says negative two y equals negative four, so y is two. Then x plus four equals five, so x is one. Check: three plus eight is eleven.

You can now write a system as an augmented matrix, row reduce it to a staircase, back-substitute, and read off whether there is one solution, none, or infinitely many.

## Key ideas

- An augmented matrix records a system with one row per equation, the coefficients in order, a bar for the equals sign, and the constant.
- The three row operations, swapping rows, multiplying a row by a nonzero number and adding a multiple of one row to another, keep the solutions because each can be undone.
- Clearing each column below its leading entry gives row-echelon form, and back-substitution from the bottom row finds the unknowns.
- The system with rows one one one bar four, one two three bar nine, and one three six bar seventeen has solution two, negative one, three.
- A row of zeros followed by a nonzero constant means no solution, and fewer useful rows than unknowns with no contradiction means infinitely many solutions.

# Recursion

In 1960 John McCarthy, then at the Massachusetts Institute of Technology, published a paper titled Recursive Functions of Symbolic Expressions and Their Computation by Machine. It described the language that became Lisp, in which functions are routinely defined in terms of themselves. The same year, the report defining the language Algol 60 allowed its procedures to call themselves too. Yet a definition that uses the thing being defined sounds circular. How can a function call itself without going round in circles forever, and how does the machine keep its place?

A recursive function solves a problem by calling itself on a smaller version of the same problem and then using that smaller answer. Every recursive function needs two parts. The base case is an input small enough to answer directly, with no further call. The recursive case shrinks the problem, calls the function on the smaller version, and combines the result into an answer. The shrinking is essential: each call must move closer to the base case, just as each pass of a loop must move closer to its exit.

Here is the worked case: adding up the digits of a whole number. The rule has two parts. If the number is less than ten, its digit sum is the number itself; that is the base case. Otherwise, the digit sum is the last digit plus the digit sum of the number with its last digit removed. The last digit is the remainder after dividing by ten, and removing it leaves the whole-number part of the division.

Step one: call digit sum on four thousand seventy-five. It is not less than ten. Its last digit is five, and the rest is four hundred seven, so this call needs the digit sum of four hundred seven. It pauses and makes that call.

Step two: digit sum of four hundred seven. The last digit is seven, so this call needs the digit sum of forty, and pauses.

Step three: digit sum of forty. The last digit is zero, so this call needs the digit sum of four, and pauses.

Step four: digit sum of four. Four is less than ten, so this is the base case, and it returns four at once. At this moment four calls are open, three of them paused, each waiting for the one it made.

Step five: unwind. The call for forty resumes and returns four plus zero, which is four. The call for four hundred seven returns four plus seven, eleven. The first call returns eleven plus five, sixteen. Directly, four plus zero plus seven plus five is indeed sixteen.

How does the computer keep the paused calls apart? Each call gets its own frame, a small block of memory holding that call's parameters, its local variables and its return address, the place to resume when it finishes, which the lesson on functions traced back to Wheeler. Frames are kept on the call stack. Each new call puts a frame on top. When a call returns, its frame is removed, and the frame now on top resumes where it left off. The last call made is always the first to finish. Early subroutines that kept their return address in one fixed place could not do this: a second call to the same routine would overwrite the way back from the first.

Now a check. Run the same function on thirty thousand five hundred twelve. How many calls are open at the deepest point, and what is finally returned? Answer before going on.

Five calls are open, one for each of thirty thousand five hundred twelve, three thousand fifty-one, three hundred five, thirty, and the base case, three. On the way back the sums are three, then three plus zero, then plus five making eight, plus one making nine, and plus two making eleven. The answer is eleven, one call per digit.

The usual mistake is to imagine that the function has a single set of variables, so that the inner calls overwrite the outer ones. If that were true, the first call's last digit, five, would be lost by the time the answer came back. It is not lost, because each frame holds its own copy. The second common mistake is a base case that is missing or never reached. Remove the base case from the digit sum and the call for four asks for the digit sum of zero, which asks for the digit sum of zero again, forever. In practice it is not forever: every frame takes memory, and when the space set aside for the stack runs out, the program stops with an error called a stack overflow.

Any recursive function can be rewritten with a loop and a stack the programmer manages by hand, and a loop avoids the cost of a frame per call. Recursion earns its place when a problem naturally breaks into smaller copies of itself: a list split into halves, each sorted the same way, or a folder holding folders that hold more folders. In those cases the recursive version is often shorter and easier to check, because the argument for it is the same two parts as the code: the base case is right, and if the smaller calls are right, the combination is right.

You can now write a recursive rule with a base case and a shrinking recursive case, trace its calls down to the base and back up, and explain how frames on the call stack keep each call's values separate.

## Key ideas

- A recursive function solves a problem by calling itself on a smaller version of the same problem and combining the result.
- Every recursive function needs a base case answered directly, and each recursive call must move closer to it.
- The digit sum of four thousand seventy-five unwinds from the base case four through four, eleven and sixteen, with four calls open at the deepest point.
- Each call has its own frame holding its parameters, local variables and return address, and frames are added and removed on the call stack, last in, first out.
- Inner calls do not overwrite outer ones, because every frame keeps its own copy of the variables.
- A missing or unreachable base case makes calls pile up until the stack's memory runs out, an error called a stack overflow.

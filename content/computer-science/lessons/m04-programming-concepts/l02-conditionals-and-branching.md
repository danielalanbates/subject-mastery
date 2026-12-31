# Conditionals and Branching

In February 2014 Apple rushed out updates for its phones and its Mac computers. The flaw they fixed sat in code that checks, during a secure connection, that the server at the other end has a genuine digital signature. That code ran a series of tests, each written as a decision: if this step failed, jump to the exit and report the error. During some edit, the line saying jump to the exit had been duplicated. The first copy belonged to a decision. The second copy belonged to nothing, so it ran every time, and the final test of the signature was skipped. No error had been recorded yet, so the code reported success. So how does a program decide which instructions to run, and how do those decisions go wrong?

Start with the question a program asks. A condition is an expression whose value is true or false, the Boolean type from the last lesson, such as the password matches. A conditional statement runs a block of instructions only when its condition is true. In words: if the condition holds, then do these steps. Often there is a second block, called else: if the condition holds, do these steps, otherwise do those. Exactly one of the two blocks runs, and then the program carries on after both. Choosing between paths in this way is called branching. Underneath, a branch is the jump from the fetch-decode-execute lesson: a new address loaded into the program counter, or not.

Conditions can be combined with the same three operations you met as logic gates. A condition joined by and is true only when both parts are true. One joined by or is true when at least one part is true. Putting not in front turns true into false and false into true. Decisions can also be nested, meaning one decision sits inside a branch of another, so the inner question is asked only when the outer answer leads there. And they can be chained: if this, else if that, else if something further, otherwise a final default. A chain tests its conditions in order and runs the first branch whose condition is true.

The worked case is the leap-year rule of the calendar introduced under Pope Gregory the Thirteenth in 1582. The older Julian calendar added a leap day every fourth year, an average year of three hundred sixty-five and a quarter days, about eleven minutes longer than the year of the seasons. The new rule drops three leap days every four centuries. Years divisible by four are leap years, except years divisible by one hundred, which are leap years only if they are also divisible by four hundred.

Step one: write the rule as nested decisions. First ask whether the year is divisible by four. If not, it is a common year, and we are done. If so, ask inside that branch whether it is divisible by one hundred. If not, it is a leap year. If so, ask a third question, inside that branch: is it divisible by four hundred? If so, leap year; otherwise, common year.

Step two: run 2024. It is divisible by four but not by one hundred, so it is a leap year.

Step three: run 1900. It is divisible by four and by one hundred, but not by four hundred, so it is a common year.

Step four: run 2000. It passes all three tests, so it is a leap year.

Step five: write the same rule as one combined condition. A year is a leap year if it is divisible by four and not divisible by one hundred, or if it is divisible by four hundred. Try 1900 again. Divisible by four is true, but not divisible by one hundred is false, so the and part is false. Divisible by four hundred is also false, so the whole or is false: a common year, as before. Over four hundred years the rule gives ninety-seven leap years, an average of three hundred sixty-five point two four two five days.

Now a check. A programmer writes the rule as a chain. If the year is divisible by four, say leap year; else if it is divisible by one hundred, say common year; else if it is divisible by four hundred, say leap year; otherwise say common year. What does this chain say for 1900? Answer before going on.

It says leap year, which is wrong. The first condition is true, so the chain runs that branch and skips everything after it. The century tests never get a chance. In fact they can never run at all, because any year divisible by one hundred is also divisible by four and has already been caught. Testing four hundred first, then one hundred, then four, fixes it.

That is the usual mistake: imagining that the computer weighs every condition in a chain and picks the one that fits best. It does not weigh anything. It tests conditions in order and stops at the first one that is true, so when conditions overlap, the most specific must come first. Apple's duplicated line is a cousin of the same error: it was indented like its neighbor, but a branch contains exactly what the language's rules put in it, not what the layout suggests.

You can now turn a rule stated in words into nested decisions or a single combined condition, trace which branch runs for a given input, and order a chain so that overlapping conditions are tested correctly.

## Key ideas

- A condition is an expression whose value is true or false, and a conditional runs one block when it is true and, if there is an else block, the other block when it is false.
- Conditions combine with and, which needs both parts true, or, which needs at least one, and not, which reverses a value.
- The Gregorian rule makes a year a leap year if it is divisible by four and not by one hundred, or divisible by four hundred, so 1900 was common and 2000 was a leap year.
- A chain of else-if branches runs only the first branch whose condition is true and skips the rest.
- When conditions overlap, the most specific must be tested first, or later branches can never run.
- A branch contains what the language's rules say it contains, whatever the layout suggests, as Apple's duplicated jump in 2014 showed.

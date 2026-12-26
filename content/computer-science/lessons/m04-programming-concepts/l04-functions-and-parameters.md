# Functions and Parameters

On 6 May 1949 the Edsac, a computer built at the University of Cambridge, ran its first program. Its users soon built a library of small, tested programs for jobs that kept coming up, such as printing a number or finding a square root. In 1951 Maurice Wilkes, David Wheeler and Stanley Gill described that library in one of the first books on programming. They called the pieces subroutines. The hard part was not writing a subroutine but getting back from it. A square-root routine might be used from twenty places in one program, so how does it know where to return when it finishes? Wheeler's answer was that the calling program hands over its own position, and the subroutine stores it at the start so that its last instruction can jump back there. That arrangement is the ancestor of every function call. Why is it worth packaging steps this way, and what does a package need in order to be used from anywhere?

A function is a named block of steps that can be run, or called, from anywhere in a program. Older names for the same idea are subroutine and procedure. When a program calls a function, it pauses, the function's steps run, and the program resumes just after the call. Underneath, this is the return address Wheeler saved: the processor records where the program counter should go back to.

A function becomes useful from many places because of what passes in and out. A parameter is a name in the function's definition that stands for a value to be supplied later. The actual value supplied at a particular call is called an argument. The return value is the single result the function hands back, and the call can be used inside an expression like any other value. Names created inside the function are local variables. They exist only while the call runs and cannot be seen from outside, so two functions can each have a variable called total without disturbing each other.

Here is a worked case, made up for the purpose: a function named share that splits a restaurant bill. Its parameters are bill, people and tip percent. Its steps are: set tip to bill times tip percent, divided by one hundred; set whole to bill plus tip; return whole divided by people.

Step one: the program calls share with the arguments eighty-four, four and twenty-five. Inside the call, bill is eighty-four, people is four and tip percent is twenty-five.

Step two: tip becomes eighty-four times twenty-five, divided by one hundred, which is twenty-one. Whole becomes one hundred five.

Step three: the function returns one hundred five divided by four, which is twenty-six point two five. The local variables tip and whole disappear, and in the caller's expression the call is replaced by twenty-six dollars and twenty-five cents.

Step four: reuse it. Called with sixty, three and ten, the same steps give a tip of six, a whole of sixty-six, and a share of twenty-two. The steps were written once and serve every bill.

Now a check. Someone calls share with the right numbers in the wrong order: four, eighty-four and twenty-five. What comes back? Answer before going on.

Arguments are matched to parameters by position, so bill is four and people is eighty-four. The tip is one, the whole is five, and each person owes five divided by eighty-four, about six cents. The function did exactly what it was told. Its interface, the names, order and meaning of its parameters and what it returns, is a promise both sides must keep, which is why some languages also let a caller name each argument.

The usual mistake is to confuse showing a result with returning it. A version of share that displays twenty-six point two five on the screen looks as if it works when you try it. But the program that called it receives nothing it can compute with. It cannot add the shares, compare them or store them. Displaying is for people; returning is for the program. A function that is meant to be used inside larger calculations must return its result.

Functions are where decomposition, from the first module, becomes code. That lesson split a bus-texting program into five pieces, each with an interface saying exactly what goes in and what comes out. Each piece becomes a function, and its parameters and return value are that interface. Three benefits follow. A change stays in one place: if the restaurant's tipping rule changes, only share is edited, and every call picks up the new rule. Each piece can be tested alone, by calling it with arguments whose answer you already know. And the top of the program reads as a list of calls, each a single step that hides many. That is abstraction at work: someone calling share needs its name, its parameters and what it returns, and nothing about the steps inside.

You can now trace a function call from arguments to return value, say which variables exist only inside the call, and explain how splitting a program into functions gives each piece its own interface.

## Key ideas

- A function is a named block of steps that can be called from anywhere, after which the program resumes just after the call.
- Parameters are the names a function uses for its inputs, arguments are the values supplied at a call, and the return value is the single result handed back.
- Variables created inside a function are local, existing only during the call and invisible to the rest of the program.
- Called with eighty-four, four and twenty-five, the bill-splitting function returns twenty-six point two five, but with the first two arguments swapped it returns about six cents, because arguments match parameters by position.
- Displaying a result is not returning it, since only a returned value can be used by the calling program.
- Splitting a program into functions puts decomposition into practice, with each function's parameters and return value serving as its interface.

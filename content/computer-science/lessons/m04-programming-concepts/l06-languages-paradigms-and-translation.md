# Languages, Paradigms and Translation

In 1977 John Backus, who had led the team that built Fortran, received the Turing Award, and his lecture, published in 1978, carried a pointed title: Can Programming Be Liberated from the von Neumann Style? Backus argued that most languages still mirrored the machine described in the draft report of 1945, a processor that changes memory one word at a time through a narrow channel. He called that channel the von Neumann bottleneck, and he urged a different way of writing programs. His question joins the two halves of this lesson. How does a program written for people become instructions a processor can run? And why do languages encourage such different styles of thinking?

Start at the bottom. As the lesson on the fetch-decode-execute cycle showed, a processor runs machine code: instructions that are numbers, such as twenty-two meaning load from cell six on that lesson's made-up machine. Writing those numbers by hand is slow, easy to get wrong, and tied to one design of processor. Assembly language gives each instruction a short name, such as load, add and store, and a program called an assembler turns the names back into numbers, one instruction for one instruction. It is easier to read but still tied to one processor. A high-level language lets the programmer write in terms of the problem, such as set total to price times copies plus shipping, and one such statement may become many machine instructions. The same program can then run on very different processors.

Something must do that translation, and there are two basic ways. A compiler translates the whole program ahead of time, usually into machine code, and reports many errors before the program ever runs. The result runs on its own, without the compiler, and runs fast. An interpreter reads the program and carries out each statement as it reaches it. It can start at once and is convenient for trying things out, but a loop that runs a million times means a million rounds of working out what a statement says. Many modern systems combine the two. They compile a program into an intermediate form, often called bytecode, run that form in an interpreter, and compile the busiest parts into machine code while the program runs, a technique called just-in-time compilation.

That leads to the usual mistake: calling a language compiled or interpreted, as if translation were part of the language. It is a property of a particular implementation. The same language can have both a compiler and an interpreter.

Now the styles. A paradigm is a way of organizing a program, and the four best known are procedural, object-oriented, functional and declarative. Here is a worked case: one task, done four ways. A shop has a list of order amounts, fifteen, forty-two, eight and thirty dollars, and wants the total of the orders over twenty dollars.

Step one, procedural: give a sequence of steps that change variables. Set total to zero. For each amount, if it is more than twenty, add it to total. Fifteen is skipped, forty-two makes total forty-two, eight is skipped, and thirty makes it seventy-two.

Step two, object-oriented: organize around objects. An order book object holds the amounts and offers a method that returns the total of large orders. Inside the method the steps may be the same, but the rest of the program simply asks the order book.

Step three, functional: build the answer from functions that take values and return new values, changing nothing. One function keeps only the amounts over twenty, giving a new list of forty-two and thirty. Another adds up a list, giving seventy-two. The original list is untouched and no variable is ever updated. This is the style Backus was arguing for.

Step four, declarative: state what is wanted and let the system decide how. In words, the request is simply the sum of the amounts greater than twenty. Database query languages, covered in a later module, work this way.

All four give seventy-two. The differences lie in what the programmer must keep track of. Procedural code is close to the machine and easy to follow step by step. Object-oriented code keeps data beside its rules. Functional code avoids surprises, because a value that cannot change cannot be changed behind your back, and work on separate values can safely run on several cores at once. Declarative code leaves the most to the system, which helps when the system knows the best method.

Now a check. A program must double every price in a list. Version one walks through the list and replaces each price with twice its value. Version two produces a new list of doubled prices and leaves the original as it was. Which version is in the functional style, and what can the rest of the program still rely on afterward? Answer before going on.

Version two is functional. The original prices still exist, unchanged, so any other part of the program that was using them gets the values it expected. Version one is procedural, and after it runs the old prices are gone for everyone.

Most languages of the mid-2020s let programmers mix these styles. You can now describe how machine code, assembly and high-level languages differ, explain what compilers and interpreters do and why the choice belongs to an implementation, and recognize the four main styles in a short program.

## Key ideas

- Machine code is the numbered instructions a processor runs, assembly language names those instructions one for one, and a high-level language describes the problem so that one statement may become many instructions.
- A compiler translates a whole program before it runs, an interpreter carries out statements as it reaches them, and many systems combine both with bytecode and just-in-time compilation.
- Whether a program is compiled or interpreted is a property of the implementation, not of the language.
- Totaling the orders over twenty dollars from fifteen, forty-two, eight and thirty gives seventy-two whether written procedurally, with objects, functionally or declaratively.
- The functional style builds new values instead of changing old ones, and the declarative style states what result is wanted and leaves the method to the system.
- John Backus's Turing Award lecture, published in 1978, criticized languages that mirror the von Neumann machine and argued for a functional style.

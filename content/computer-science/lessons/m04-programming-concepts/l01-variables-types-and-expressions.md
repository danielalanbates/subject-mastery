# Variables, Data Types and Expressions

In 2020 the committee that names human genes renamed a number of genes for a reason that had nothing to do with biology. One gene's symbol was the first four letters of September followed by the digit one. Another was the word March followed by one. Typed into a spreadsheet, these symbols were quietly turned into dates, the first of September and the first of March, and the gene names vanished from the data. A survey published in 2016 found such errors in about a fifth of the papers it examined that came with gene lists in spreadsheet files, and the committee chose new symbols that no spreadsheet would read as dates. The software had decided what kind of value it was holding, and it decided wrongly. Every program makes that decision for every value it keeps. So how does a program store values, know what kind each one is, and combine them into new ones?

Start with storing. A variable is a name that a program gives to a place in memory holding one value. Memory, as an earlier module showed, is numbered cells; a variable lets the programmer write price instead of remembering cell six. Putting a value into a variable is called assignment, and we can say it in words as set score to ten. Later instructions can read the value or replace it.

Next, kinds of value. Memory holds only bits, and an earlier lesson showed that a byte has no meaning on its own. A data type tells the program how to read a value's bits and which operations make sense on it. Most languages offer at least four basic types. Integers are whole numbers. Floating-point numbers have a fractional part, stored in the form you met earlier. Strings are text, a sequence of characters. And the true-or-false type is called Boolean, after George Boole. The type matters because the same operation can mean different things. Adding the whole numbers three and four gives seven. Joining the text made of the digit three to the text made of the digit four gives a two-character string that merely looks like thirty-four. Languages differ when types clash. Some refuse before the program runs, some stop while it runs, and some quietly convert, as the spreadsheet did. Turning a value into another type on purpose, such as reading the text forty-two as the number forty-two, is called type conversion.

Finally, combining. An expression is any combination of values, variable names and operations that the computer can reduce to a single value, a process called evaluation. To evaluate, the computer looks up the current value of each name and applies the operations in a fixed order, called precedence: multiplication and division before addition and subtraction, and otherwise left to right. Parentheses override that order. A comparison, such as whether copies is greater than two, is also an expression, and its value is true or false.

Here is a worked case, made up for the purpose: pricing an order at a bookshop.

Step one: assign the values. Set price to twelve point five, a floating-point number meaning twelve dollars fifty. Set copies to three, an integer. Set shipping to four.

Step two: evaluate price times copies plus shipping. The computer looks up twelve point five, three and four. Multiplication comes first, giving thirty-seven point five. Then the addition gives forty-one point five, which is assigned to a new variable, total.

Step three: change the grouping. If the shop charges shipping on each copy, the programmer writes price plus shipping, in parentheses, times copies. Now the addition happens first, giving sixteen point five, and three copies make forty-nine point five. The same three values give a different answer because the grouping changed.

Step four: watch the types. Suppose copies arrives from a web form as the string three, not the integer three. In some languages, price times copies is refused as a type error. In others, adding the number four to the string three produces the string four three, not seven. The fix is to convert the string to an integer deliberately before doing arithmetic with it.

Now a check. After step two, total holds forty-one point five. The program then sets copies to five. What does total hold now? Answer before going on.

It still holds forty-one point five. The expression was evaluated once, at the moment total was assigned, and total kept the result, not the recipe. To get the new figure, the program must evaluate the expression again. A spreadsheet formula, by contrast, recalculates whenever its inputs change.

That is the usual mistake: reading an assignment as an equation that stays true forever, the way it would in algebra. Consider set count to count plus one. As an equation it is impossible, since no number equals itself plus one. As an instruction it is perfectly clear: read the current value of count, say five, add one, and store six back under the same name. An assignment happens at one moment, in order, and later lines see only what is stored.

You can now trace a short series of assignments, say what type each value has, evaluate an expression in the right order, and predict what a variable holds after later lines change its inputs.

## Key ideas

- A variable is a name for a place in memory holding one value, and assignment stores a value under that name.
- A data type says how a value's bits are read and which operations make sense, so adding the integers three and four gives seven while joining the strings three and four gives a string that looks like thirty-four.
- An expression is evaluated by looking up each variable's current value and applying operations by precedence, with multiplication before addition unless parentheses change the grouping.
- With price twelve point five, copies three and shipping four, price times copies plus shipping is forty-one point five, but price plus shipping in parentheses, times copies, is forty-nine point five.
- An assignment stores a result once, so changing copies afterwards leaves total unchanged until the expression is evaluated again.
- Software that silently converts types can corrupt data, as spreadsheets did by turning gene symbols into dates.

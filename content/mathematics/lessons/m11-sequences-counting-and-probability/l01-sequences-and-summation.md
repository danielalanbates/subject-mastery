# Sequences and Summation

What number comes after one, two, four? Most people say eight, because each number is double the one before. Seven is just as defensible. The gaps between one, two and four are one and then two, so if the gaps keep growing by one, the next gap is three and the next number is seven. Both answers fit every term given. A few opening terms never pin down a list of numbers. Only a rule does. This lesson is about the two kinds of rule, and the shorthand for adding up what a rule produces.

A sequence is an ordered list of numbers, one for each position: a first term, a second, a third, and so on. The term in position n is called the n-th term. So a sequence is a function, in the sense of the functions module, whose inputs are the positions one, two, three and onward.

The first kind of rule is an explicit formula, which computes a term straight from its position. Take the rule that the n-th term is n times the quantity n plus one. The first term is one times two, which is two. The second is two times three, which is six. Then come twelve, twenty and thirty. An explicit formula lets you jump anywhere. The hundredth term is one hundred times one hundred one, which is 10,100, and you never needed the ninety-nine terms before it.

The second kind is a recursive rule, which gives a starting term and then says how to build each term from the one before it. Take this one. The first term is two, and each later term is the previous term plus twice the new position. So the second term is two plus four, which is six. The third is six plus six, which is twelve. The fourth is twelve plus eight, which is twenty. The fifth is twenty plus ten, which is thirty. It is the same sequence, described a different way. A recursive rule needs both of its parts. Without the starting value, the instruction to add twice the new position would fit a sequence that starts at five just as well. A recursive rule is slow to jump, since the hundredth term needs all ninety-nine before it. Its strength is that many processes, like a monthly savings balance, really do happen step by step.

One recursive sequence is so common that it has its own notation. The number n factorial, written in print as n followed by an exclamation mark, is the product of every whole number from one up to n. Recursively, one factorial is one, and each later factorial is the new position times the previous factorial. Two factorial is two, and three factorial is three times two, which is six. Four factorial is four times six, which is twenty-four, and five factorial is five times twenty-four, which is one hundred twenty. Ten factorial is already 3,628,800. The recursion also explains a convention that looks odd at first, that zero factorial is one. The rule says that one factorial equals one times zero factorial. Since one factorial is one, zero factorial must be one for the rule to hold at its first step.

Often we want the total of a run of terms. Summation notation writes that compactly. In print it is a large capital sigma, the Greek letter S, standing for sum. Below it sits an index letter with its starting value, above it the stopping value, and beside it a formula in the index. Read aloud, one such expression says: the sum, as k runs from one to four, of k times the quantity k plus one. First, let k take each whole value from one to four in turn. Second, put each value into the formula, which gives two, six, twelve and twenty. Third, add the results. Two plus six is eight, plus twelve is twenty, plus twenty is forty. So the sum is forty. The index is only a counter, so writing j in place of k changes nothing. The sum of the terms of a sequence is called a series, and the next two lessons find shortcuts for adding two families of series.

The usual mistake is to lose track of what the index controls. Consider the sum, as k runs from one to five, of three. The formula has no k in it, so many students write three. But the instruction is to add one copy of the formula for each value of k, so there are five threes, and the sum is fifteen. A related slip: as k runs from three to seven there are five terms, not four. Subtract the ends and add one.

Your turn. Find the sum, as k runs from two to four, of k squared minus one. Answer before going on.

The index takes three values. When k is two, the term is four minus one, which is three. When k is three, it is nine minus one, which is eight. When k is four, it is sixteen minus one, which is fifteen. Three plus eight plus fifteen is twenty-six.

Back to the opening. "Start at one and double" is a recursive rule whose explicit formula is two to the power of the quantity n minus one, giving one, two, four, eight. "Let the gaps grow by one" gives one, two, four, seven, eleven. The rule is the sequence. You can now describe a sequence explicitly or recursively, check that two descriptions agree, evaluate factorials, and read summation notation aloud and carry it out.

## Key ideas

- A sequence assigns a number to each position one, two, three and onward, so it is a function whose inputs are positions.
- An explicit formula computes any term directly from its position, while a recursive rule gives a starting term and builds each term from the one before.
- The explicit formula n times the quantity n plus one and the recursive rule "start at two, then add twice the new position" give the same sequence: two, six, twelve, twenty, thirty.
- Zero factorial is one, so that the rule "n factorial equals n times the previous factorial" holds at n equals one.
- Summation notation means: substitute each value of the index into the formula and add the results, so the sum as k runs from one to five of three is fifteen.

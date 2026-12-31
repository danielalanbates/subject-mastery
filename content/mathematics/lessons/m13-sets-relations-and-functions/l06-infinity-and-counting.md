# Infinity and Counting

In his last major book, Two New Sciences, published in 1638, Galileo Galilei set a puzzle through his character Salviati. Most counting numbers are not perfect squares, so there seem to be fewer squares than numbers. Yet every number has exactly one square, and every square comes from exactly one number: one with one, two with four, three with nine. Galileo's character concluded, in paraphrase, that "equal", "greater" and "less" do not apply to infinite collections. Two and a half centuries later Georg Cantor drew the opposite conclusion. Pairing is the right test of size, as the lesson on functions in depth argued, and with that test, infinite sets come in different sizes.

A set is finite if it is empty or can be put in a bijection with the numbers from one to n for some natural number n. Otherwise it is infinite. A set is countably infinite if it can be put in a bijection with the natural numbers, which in this course begin at one. A set is countable if it is finite or countably infinite. In plain terms, a countable set can be listed, first, second, third and so on, with every element reaching some finite position. The squares are countably infinite: the number n is paired with n squared. So an infinite set can match part of itself in size, which no finite set can do.

The integers look twice as big as the natural numbers, since they run in both directions. List them as zero, one, negative one, two, negative two, three, negative three, and so on. Zero sits in position one. Each positive number k sits in position two k, and each negative number, negative k, sits in position two k plus one. Every integer gets a place, so the integers are countably infinite.

The positive fractions seem harder still, because between any two of them lies another. That property is called being dense. Group the fractions in lowest terms by the sum of numerator and denominator. Sum two gives only one over one. Sum three gives one half and two over one. Sum four gives one third and three over one, skipping two over two, which is not in lowest terms. Sum five gives one fourth, two thirds, three halves and four over one. Each group is finite, so every fraction is reached after finitely many steps. Interleave zero and the negative fractions as with the integers, and all the rational numbers are listed. Dense, yet countable.

Cantor proved in 1874 that the real numbers cannot be listed. In 1891 he published a shorter proof, the diagonal argument. It is enough to look at the real numbers between zero and one, written as infinite decimals. Suppose someone offers a complete list of them.

Here is the worked case, using the first four entries. Suppose the first number begins zero point one two three four, the second zero point five five five five, the third zero point nine zero eight seven, and the fourth zero point two four six five. Step one: read the diagonal. Take the first digit after the point of the first number, which is one, the second digit of the second, which is five, the third digit of the third, which is eight, and the fourth digit of the fourth, which is five. Step two: change every diagonal digit by a fixed rule. If the digit is five, write four. Otherwise, write five. That turns one, five, eight, five into five, four, five, four. Step three: form a new number from the changed digits, zero point five four five four, continuing the same way down the whole list. Step four: compare. The new number differs from the first entry in the first digit, from the second entry in the second digit, and from the n-th entry in the n-th digit. Step five: conclude. The new number is a real number between zero and one that is nowhere on the list, so the list was not complete. Since the list was arbitrary, no list works.

Why use only fours and fives? Some numbers have two decimal forms: zero point four nine nine nine forever equals zero point five. A number built from fours and fives has no such double, so it cannot sneak onto the list in disguise. The natural numbers fit inside the reals, and the diagonal argument shows that no bijection exists, so the real numbers are strictly bigger. They are uncountable.

The usual mistake is to answer, "Then add the new number to the list." The enlarged list is still a list, and the argument applies to it, producing another missing number. The argument defeats every list, not one in particular. A second slip is to think density alone makes a set bigger. The rational numbers are dense and countable.

Your turn. In the listing of positive fractions above, which position does two thirds occupy? Answer before going on.

One over one is first. One half and two over one are second and third. One third and three over one are fourth and fifth. In the group with sum five, one fourth is sixth, and two thirds is seventh.

The limits of listing reach beyond numbers. Every computer program is a finite string of characters from a finite alphabet, and finite strings can be listed, shortest first and alphabetically within each length. So programs are countable, and Alan Turing observed in 1936 that the numbers a machine can compute therefore form a countable set. The real numbers do not. Most real numbers can never be produced by any program.

## Key ideas

- A set is countably infinite when it can be put in a bijection with the natural numbers, which means it can be listed with every element at a finite position.
- The squares, the integers and the rational numbers are all countably infinite, so an infinite set can match a part of itself in size.
- Listing positive fractions by the sum of numerator and denominator reaches every fraction, so being dense does not make a set uncountable.
- Cantor's diagonal argument builds, from any list of real numbers between zero and one, a number that differs from the n-th entry in the n-th digit, so the real numbers are uncountable.
- Computer programs are countable while the real numbers are not, so most real numbers cannot be computed.

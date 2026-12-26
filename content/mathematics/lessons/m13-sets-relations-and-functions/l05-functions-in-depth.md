# Functions in Depth

How many functions are there from a set of three elements to a set of two? Eight. How many of them are one-to-one? None. How many are onto? Six. Those three numbers hold the main ideas of this lesson: what a function is when stated exactly, how its properties tie together the sizes of the sets it connects, and why mathematicians decide "same size" by pairing rather than by counting.

Stated exactly, a function from a set X to a set Y is a relation from X to Y, a set of ordered pairs, in which every element of X is the first entry of exactly one pair. The set X is the domain, Y is the codomain, and the range is the set of second entries actually used. The lesson on sets as a language called a function one-to-one when different inputs give different outputs, and onto when every element of the codomain is reached. The formal names are injective for one-to-one and surjective for onto. A function that is both is bijective, and it is called a bijection or a one-to-one correspondence.

Here is the worked case. Let X be the numbers one, two and three, and let Y be the two colors red and blue. Step one: count every function from X to Y. Each of the three inputs independently picks one of two colors, so there are two times two times two, or eight, functions. Step two: count the injective ones. Three inputs share two colors, so some two inputs must get the same color, and there are none. Step three: count the surjective ones. Only the all-red function and the all-blue function miss a color, so there are eight minus two, or six. Step four: reverse the direction. From the two colors to the three numbers, each color picks one of three numbers, giving three times three, or nine, functions. Of these, three times two, or six, are injective, since blue must avoid red's number. None is surjective, because two inputs reach at most two of the three numbers. Step five: map X to itself. There are three to the third, or twenty-seven, functions, and the bijections number three times two times one, or six, one for each ordering of the three numbers.

The pattern is a theorem about finite sets. If there is an injection from X to Y, then X has no more elements than Y, because distinct inputs claim distinct outputs. If there is a surjection from X to Y, then X has at least as many elements as Y, because every output claims at least one input, and no input is claimed twice, since each input has only one output. So a bijection forces the two sizes to be equal. A function from X to the two-element set "in" and "out" is just a subset of X, another route to the count of two to the n subsets.

Write "g after f" for the function that applies f first and then g. If f and g are both injective, so is g after f. Suppose g after f gives the same output for inputs u and v. Since g is injective, f of u equals f of v, and since f is injective, u equals v. A similar argument shows that composing two surjections gives a surjection. So composing bijections gives a bijection. Every bijection f has an inverse, f inverse, and composing the two in either order gives the identity function, which leaves every element where it was.

Undoing has an order. Let f add three and let g double. Then g after f sends four to seven, and seven to fourteen. To get back from fourteen, undo the last step first: halve, giving seven, then subtract three, giving four. So the inverse of g after f is f inverse after g inverse, the two inverses applied in the reverse order. The usual mistake is to undo in the original order. Subtract three from fourteen, giving eleven, then halve, and you reach five and a half, not four. It is the order you use when dressing and undressing: socks then shoes on the way in, shoes then socks on the way out.

Why is a bijection the gold standard for "same size"? Counting a finite set is itself a bijection. When you count five chairs, you pair the chairs with the numbers one to five, each chair with one number and each number with one chair. Saying two finite sets have the same number of elements is exactly saying that a bijection between them exists. The pairing definition has two strengths. You can know two sizes match without knowing what the size is, as when every seat in a hall is filled with no one standing. And it never mentions numbers, so it still makes sense for sets that are infinite, where counting to the end is impossible.

Your turn. How many injective functions are there from a set of two elements to a set of four elements? How many surjective ones? Answer before going on.

There are twelve injective functions. The first input has four choices and the second must take one of the other three, and four times three is twelve, out of sixteen functions in all. There are no surjective ones, because two inputs reach at most two of the four outputs.

You can now count functions of each kind, prove facts about compositions, undo a composition in the right order, and say why equal size means a bijection exists.

## Key ideas

- A function from X to Y is a set of ordered pairs in which every element of X is the first entry of exactly one pair.
- From a three-element set to a two-element set there are eight functions, six of them surjective and none injective.
- For finite sets, an injection needs a domain no larger than the codomain, a surjection needs one no smaller, and a bijection needs equal sizes.
- Composing injections gives an injection, and the inverse of g after f is f inverse after g inverse.
- Two sets have the same size exactly when a bijection between them exists, a definition that needs no counting and so applies to infinite sets.

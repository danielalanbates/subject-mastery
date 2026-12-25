# Inverse Functions

According to the Roman biographer Suetonius, Julius Caesar wrote confidential letters by replacing each letter with the one three places later in the alphabet. A reader who knew the rule could undo it by moving each letter three places back. The scheme could be undone because no two letters were sent to the same letter. If two had been, one letter in the message could have meant either, and no reader could decode it. That condition decides whether any function can be undone, and it is the subject of this lesson.

An inverse of a function f is a function that undoes it: if f sends an input to an output, the inverse sends that output back to the same input. It is called f inverse. For an inverse to exist, f must be one-to-one, which means different inputs always give different outputs. The reason is the decoding problem. If two inputs shared an output, the inverse would have to send that one output back to two places, and a function never gives two outputs.

There is a quick test in words. Picture any horizontal line crossing the graph. All its points share one height, which means one output. If some horizontal line meets the graph twice, two inputs share an output, and the function is not one-to-one. If no horizontal line ever meets it more than once, the function is one-to-one. This is the vertical line test from the first lesson of this module, turned on its side.

Here is a worked case. Let f of x equal three x minus four. Its graph is a line with slope three, so every horizontal line crosses it once, and f is one-to-one. Step one: write y for the output, so y equals three x minus four. Step two: swap the roles of input and output, writing x equals three y minus four. Step three: solve for y. Add four to both sides, so x plus four equals three y. Divide both sides by three, so y equals the quantity x plus four, over three. Step four: name the result. F inverse of x equals the quantity x plus four, over three.

Notice the pattern. F multiplies by three and then subtracts four. Its inverse adds four and then divides by three. The inverse undoes the steps in reverse order, each step replaced by its opposite, because the last thing done must be the first thing undone.

Step five: check by composition, from the previous lesson. F inverse of f of x means: take three x minus four, add four, and divide by three. That gives three x over three, which is x. F of f inverse of x means: take the quantity x plus four over three, multiply by three, and subtract four. That gives x plus four minus four, which is x. Each function undoes the other, in either order. With numbers: f of five is eleven, and f inverse of eleven is fifteen over three, which is five.

The graphs carry the same swap. The point five comma eleven lies on the graph of f, and the point eleven comma five lies on the graph of f inverse. Swapping the coordinates of a point reflects it across the line y equals x, the diagonal through the origin that rises one unit for each unit to the right. So the whole graph of an inverse is the mirror image of the original across that diagonal. The domain and range trade places too: the outputs of f are the inputs of f inverse.

Now the square root. Squaring is not one-to-one, since three and negative three both square to nine, and the horizontal line at height nine meets the U-shaped graph of x squared twice. So the square root cannot undo squaring for every input. The square root of the square of negative three is the square root of nine, which is three, not negative three. Mathematicians fix this by restricting the domain to inputs zero and above. That right half of the U is one-to-one, and its inverse is the square root. Mirror that half across the diagonal, and you get the square root's curve from the lesson on transforming graphs, starting at the origin and rising more and more gently.

The usual mistake comes from the written notation, a small raised negative one after the letter f. It looks like an exponent, so students read f inverse of x as one over f of x. The two are different. One over f of five is one over eleven, a small fraction. F inverse of eleven is five. The raised negative one on a function's name means undo, not reciprocal.

Your turn. Let g of x equal x cubed plus one. Is g one-to-one, and what is its inverse? Answer before going on.

Yes, g is one-to-one. Larger inputs always give larger cubes, even for negative numbers, so every horizontal line meets the graph once. G cubes and then adds one, so its inverse subtracts one and then takes the cube root. G inverse of x is the cube root of the quantity x minus one. Check: g of two is nine, and g inverse of nine is the cube root of eight, which is two.

You can now test whether a function can be undone, find its inverse by swapping input and output, confirm it by composition, and picture its graph as a mirror image across the diagonal.

## Key ideas

- A function has an inverse exactly when it is one-to-one, so that no horizontal line meets its graph more than once.
- To find an inverse, write y for the output, swap x and y, and solve for y, so three x minus four has inverse the quantity x plus four, over three.
- An inverse undoes the original steps in reverse order, and composing a function with its inverse in either order gives back x.
- The graph of an inverse is the reflection of the original graph across the line y equals x, and the domain and range trade places.
- F inverse of x means the function that undoes f, not one over f of x.

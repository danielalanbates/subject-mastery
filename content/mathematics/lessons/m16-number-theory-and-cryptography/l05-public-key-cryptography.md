# Public-Key Cryptography

For most of history, two people who wanted to exchange secret messages first had to share a secret key, carried by hand or by trusted courier. In 1976 Whitfield Diffie and Martin Hellman published a paper showing that two strangers could agree on a secret while every word they exchanged was overheard. A year later, at the Massachusetts Institute of Technology, Ron Rivest, Adi Shamir and Leonard Adleman found a system now called RSA, after their initials. Both rest on the modular arithmetic of this module, and on one assumption about how hard certain problems are.

The key-exchange idea uses an operation that is easy to do and hard to undo. Raising a number to a power modulo a large prime is fast, even with exponents hundreds of digits long. Going backwards, from the result to the exponent, has no known fast method when the prime is large.

Here is a tiny version. Nora and Omar agree in public on the prime eleven and the base two. Nora secretly picks the exponent three, computes two cubed, which is eight, and sends eight. Omar secretly picks four, computes two to the fourth, sixteen, which leaves five modulo eleven, and sends five. Nora raises Omar's five to her secret three: one hundred twenty-five, which is eleven times eleven plus four, so she gets four. Omar raises Nora's eight to his secret four. They now share a number that was never sent.

Your turn. Work out Omar's result: eight to the fourth, modulo eleven. Answer before going on.

Eight squared is sixty-four, which is fifty-five plus nine, so it leaves nine. Nine squared is eighty-one, which is seventy-seven plus four, so eight to the fourth leaves four. Omar gets four, the same as Nora. The match is no coincidence. Both computed two to the twelfth power, since three times four is twelve, only in different orders. An eavesdropper saw eleven, two, eight and five, and would have to recover a secret exponent. Here that takes seconds; with a prime hundreds of digits long, nobody knows how to do it in any useful time.

RSA goes further. It lets anyone send a message that only one person can read, like handing out open padlocks while keeping the only key. Here is the worked case, with numbers far too small to be safe. Step one: Nora picks two primes, three and seventeen, and multiplies them to get fifty-one, the public modulus. Step two: she computes phi of fifty-one, from the last lesson, as two times sixteen, which is thirty-two. Step three: she picks a public exponent that shares no factor with thirty-two, here three. Step four: she finds a private exponent whose product with three is one more than a multiple of thirty-two. Three times eleven is thirty-three, so the private exponent is eleven. For large numbers, the backward pass of Euclid's algorithm finds it. Step five: she publishes fifty-one and three and keeps eleven, and the two primes, to herself.

Step six: Omar wants to send the message four. He cubes it, sixty-four, which leaves thirteen modulo fifty-one, and sends thirteen. Step seven: Nora raises thirteen to the eleventh power, modulo fifty-one, by repeated squaring. Thirteen squared is 169, which leaves sixteen. Sixteen squared is 256, which is five fifty-ones plus one, so thirteen to the fourth leaves one. Eleven is eight plus three, so thirteen to the eleventh leaves the same as thirteen cubed. That is thirteen times sixteen, which is 208, and 208 is four fifty-ones plus four. Nora reads four, the original message.

Why does decryption undo encryption? The two exponents multiply to thirty-three, which is one plus thirty-two. So decrypting gives the message to the power thirty-three, which is the message times the message to the thirty-second. By Euler's theorem the second factor is congruent to one, so what remains is the message itself. A short extra argument covers messages that share a factor with the modulus.

Now see why factoring is the whole foundation. An attacker knows fifty-one and three. If they can split fifty-one into three times seventeen, they can compute thirty-two and then the private exponent eleven, exactly as Nora did. Real keys use a modulus hundreds of digits long, commonly about six hundred decimal digits. Multiplying two primes of three hundred digits takes a computer a tiny fraction of a second. Splitting their product back apart is far beyond any known method on ordinary computers. In 2020 a research team factored a challenge number of two hundred fifty digits, after a computation that would have taken one computer core thousands of years.

The usual mistake is to think the security has been proved. It has not. Nobody has proved that factoring large numbers is hard; the belief rests on decades of failed attempts by strong mathematicians. In 1994 Peter Shor showed that a large enough quantum computer could factor quickly. None capable of that exists yet, and in 2024 the United States National Institute of Standards and Technology published new standards based on different problems, in case one is built.

The history has a twist. In 1973 Clifford Cocks, a mathematician at the British intelligence agency GCHQ, found a system essentially the same as RSA. It stayed classified until 1997.

You can now carry out a key exchange and an RSA encryption and decryption with small numbers, explain why Euler's theorem makes decryption work, and say exactly what an attacker would need to break the system.

## Key ideas

- In a key exchange, each side raises a public base to a secret exponent, and both arrive at the base to the product of the two secrets.
- With prime eleven, base two and secrets three and four, both sides reach four, while an eavesdropper sees only eight and five.
- RSA multiplies two secret primes, such as three and seventeen to make fifty-one, and picks exponents whose product is one more than a multiple of phi, such as three and eleven with phi thirty-two.
- Encrypting four gives thirteen, and decrypting thirteen gives four again, because Euler's theorem turns the message to the thirty-third power back into the message.
- Anyone who factors the modulus can compute the private exponent, and RSA's safety rests on the unproved belief that factoring numbers hundreds of digits long is infeasible.

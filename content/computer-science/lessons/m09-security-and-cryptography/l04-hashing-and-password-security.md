# Hashing and Password Security

In June 2012 about six and a half million password records from the professional networking site LinkedIn were posted on a Russian online forum. They were not the passwords themselves but hashes of them, made with a fast standard function and stored without salt. Within days, outsiders had recovered many of the original passwords. In 2016 it emerged that the same breach had exposed about one hundred seventeen million email addresses with password hashes. If the site never stored the passwords, how did attackers get them back, and how should passwords be stored and chosen?

The hash tables lesson promised that the word hash would return with stricter demands. A cryptographic hash function takes an input of any size and produces a fixed-size output, for many standard functions two hundred fifty-six bits. Like a table's hash, it is quick and always gives the same output for the same input. It must also be one-way: given an output, nobody can feasibly find an input that produces it. It must be collision resistant: nobody can feasibly find two different inputs with the same output. And changing a single bit of the input should change about half the output bits, so similar inputs give unrelated outputs. These fingerprints check that downloaded files are intact, and they are what the digital signatures of the last lesson actually sign.

A site that handles passwords properly stores only their hashes. When you sign in, it hashes what you typed and compares the result with the stored hash. A stolen database then holds no passwords. But one-way does not mean safe from guessing. An attacker can hash a guess and look for a match, again and again, and nothing stops them from doing it on their own machines at full speed.

Two defenses slow that guessing. The first is salt: a random value, different for every account, stored beside the hash and mixed with the password before hashing. Without salt, two people with the same password have the same hash, and one hashed guess can be compared against every record at once. Tables of hashes for common passwords, computed in advance, can be reused on any unsalted site. With salt, every account must be attacked separately. The salt is not secret; its job is to make each account a separate target. The second defense is slowness. Standard hash functions are built to be fast, which suits file checking but helps the guesser. Password-hashing functions such as bcrypt and Argon two are deliberately slow and memory hungry, tuned so one sign-in takes a fraction of a second. You notice nothing; an attacker making billions of guesses notices a great deal.

Here is the worked case, with assumed attack speeds. Suppose an attacker tests ten billion guesses a second against a fast, unsalted hash, and ten thousand a second against one account protected by a slow, salted hash.

Step one: eight random lowercase letters. There are twenty-six to the eighth possibilities, about two hundred nine billion. At ten billion a second, trying them all takes about twenty-one seconds.

Step two: eight random characters from the whole keyboard, ninety-four possibilities each. That gives about six thousand trillion passwords, which takes about seven days at the fast rate.

Step three: the same eight characters behind the slow, salted hash. At ten thousand a second, trying all of them takes about nineteen thousand years, for that one account.

Step four: five words chosen at random, by dice or by a program, from a list of seven thousand seven hundred seventy-six words, the size of a well-known list made for dice. That gives about twenty-eight billion billion possibilities: about ninety years even at the fast rate, and about ninety million years at the slow one.

Step five: a password a person invented, such as a dictionary word with a capital letter and a year, falls in moments whatever the hashing. Attackers try common passwords and familiar patterns first, so such a password sits near the front of the queue.

Now a check. Which gives an attacker more possibilities: four words picked at random from that list, or eight random characters from the whole keyboard? Answer before going on.

The eight characters, narrowly. Four words give seven thousand seven hundred seventy-six to the fourth, about three thousand seven hundred trillion, against about six thousand trillion. Add a fifth word, though, and the words win by a factor of about four thousand seven hundred. Strength is the number of equally likely possibilities an attacker must face, and every random addition multiplies it.

The usual mistake is to think that swapping letters for look-alike symbols, a zero for an o or an at sign for an a, makes a password strong. Cracking programs apply exactly these substitutions to every word they try, so a decorated word adds almost nothing. Strength comes from randomness and length, not from looking complicated. Uniqueness matters as much: a password reused on several sites falls everywhere once one site leaks, because attackers try leaked passwords on other services. A password manager makes long, random, different passwords practical. Guidance from the United States National Institute of Standards and Technology has said since 2017 that sites should favor length, check new passwords against lists of breached ones, and stop forcing routine changes and symbol rules.

You can now say what makes a hash cryptographic, explain how salt and slow hashing defeat mass guessing, and estimate a password's strength by counting its possibilities.

## Key ideas

- A cryptographic hash gives a fixed-size output that is quick to compute but one-way and collision resistant, with small input changes scrambling the output.
- Sites should store salted, deliberately slow password hashes, because salt forces each account to be attacked separately and slowness cuts the guessing rate.
- At ten billion guesses a second, eight random lowercase letters fall in about twenty-one seconds, while five random words from a list of seven thousand seven hundred seventy-six take about ninety years.
- Strength is the number of equally likely possibilities, so randomness and length matter and symbol substitutions add almost nothing.
- Reused passwords fall everywhere after one leak, which is why a password manager with unique random passwords is the practical answer.

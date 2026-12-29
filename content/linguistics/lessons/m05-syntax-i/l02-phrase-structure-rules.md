# Phrase Structure Rules

In 1957 Noam Chomsky, then at the Massachusetts Institute of Technology, published a short book called Syntactic Structures. Near its start he wrote a grammar for a scrap of English in a handful of lines. The first line said, in effect, that a sentence consists of a noun phrase followed by a verb phrase. The next lines said what a noun phrase and a verb phrase consist of. Chomsky's claim was that a grammar is a finite set of rules that generates an unlimited set of sentences. How can a few lines of rules cover sentences that no one has yet said?

The answer rests on one idea, the head. Every phrase is built around a single word, its head, and the head decides what kind of phrase it is. A phrase built on a noun is a noun phrase, on a verb a verb phrase, on a preposition a prepositional phrase. The categories of the previous lesson are therefore not just labels for words. They are the cores around which larger units grow.

The head also decides what else the phrase needs. A complement is a phrase that the head requires, or at least selects, to complete it. An adjunct is an optional addition that adds detail such as time, place or manner. The difference is easiest to see in one sentence.

Take "Kofi put the kettle on the stove after breakfast." Work through it in five steps.

Step one, find the head of the verb phrase. The verb is "put". Everything from "put" to "breakfast" is the verb phrase, the part of the sentence that says what Kofi did.

Step two, remove pieces and listen. "Kofi put the kettle on the stove" is complete. "Kofi put the kettle" is not; English speakers reject it as a finished sentence. "Kofi put" is worse. The verb "put" requires two complements, a thing that is moved and a place it goes to.

Step three, test the leftover phrase. "After breakfast" can go without loss: "Kofi put the kettle on the stove." It can also be joined by more of its kind: "after breakfast, without a word, in a hurry." Complements are fixed in number by the head. Adjuncts are optional and can pile up. So "the kettle" and "on the stove" are complements, and "after breakfast" is an adjunct.

Step four, compare other heads. "Sleep" takes no complement, as in "The baby slept". "Devour" takes exactly one, so speakers reject "The dog devoured" and accept "The dog devoured the toast". "Rely" demands a phrase beginning with "on", as in "We rely on the bus". Each verb carries its own requirements, stored with the word in the mental dictionary.

Step five, state the general rules in words. A verb phrase consists of a verb, then the complements that verb selects, with optional adjuncts after them. A noun phrase consists of an optional determiner, such as "the", and a noun, with optional prepositional phrases after the noun. A prepositional phrase consists of a preposition and a noun phrase. Linguists write such rules in a compact notation, but every rule says the same thing: this kind of phrase consists of these parts, in this order.

Look at what the last two rules do together. A noun phrase may contain a prepositional phrase, and a prepositional phrase must contain a noun phrase. So a noun phrase can hold a noun phrase inside it, which can hold another. "The kettle on the stove in the kitchen of the flat above the shop" is one noun phrase with four more inside it. This property is recursion, a rule whose output can feed the same rule again. No longest noun phrase exists, because one more prepositional phrase can always be added. Recursion is how finitely many rules yield unlimited sentences, and it answers Chomsky's question.

From 1970 onward, generative linguists proposed that every category builds its phrase on one plan, head plus complements plus adjuncts. Computer scientists define programming languages with rules of the same form, and the computer science lesson Context-Free Grammars and Pushdown Automata treats their mathematics. Whether rewriting rules are the right model of a speaker's knowledge is disputed, and some frameworks state the same facts as constraints instead. The head and its requirements appear in nearly every framework.

Here is the usual mistake. Learners assume a phrase must be several words long. It need not be. "Kofi" alone is a noun phrase, and "slept" alone can be a whole verb phrase. The proof is distribution: "Kofi" fills exactly the slot that "the tall man from Accra" fills, in "blank put the kettle on the stove". A phrase is defined by the job it does and the head it is built on, not by how many words it contains.

Now a check. In "a lover of jazz from Chicago", which phrase is the complement of "lover", and which is an adjunct? Answer before going on.

"Of jazz" is the complement. It matches the object of the verb "love", as in "loves jazz", and it must stand right next to the head: speakers reject "a lover from Chicago of jazz". "From Chicago" is an adjunct. It can be dropped, it can be joined by others, as in "a lover of jazz from Chicago with a red hat", and it must come after the complement. Complements sit closest to their heads.

You can now find the head of any phrase, separate its complements from its adjuncts, and state the rule that builds it. Constituency Tests shows how to prove that the groups these rules describe really exist.

## Key ideas

- Every phrase is built around a head, a single word whose category gives the phrase its name, such as the noun of a noun phrase.
- A complement is required or selected by the head, while an adjunct is optional, adds detail and can be repeated.
- "Put" requires two complements, a thing and a place, so speakers reject "Kofi put the kettle" but accept the sentence without "after breakfast".
- Phrase structure rules state what each kind of phrase consists of, and because a noun phrase can contain a prepositional phrase that contains a noun phrase, the rules are recursive.
- Recursion lets a finite set of rules generate an unlimited number of sentences, which was Chomsky's central claim in 1957.

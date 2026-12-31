# Hash Tables

In January 1953 Hans Peter Luhn, an engineer at IBM, wrote an internal memorandum with an idea for finding records fast. Instead of keeping records in order and searching them, a machine would do a quick calculation on each record's key, such as a part number, and use the result to pick one of many numbered bins. To find a record later, it would repeat the calculation and look in that one bin. Records that landed in the same bin would be chained together. Luhn's memo is often credited as the first description of hashing. Binary search needs about twenty guesses for a million sorted items. How can a lookup take about the same small number of steps whether there are ten items or ten million, and what happens when two keys land in the same place?

Some terms first. A key is what you look things up by, such as a word, a name or an address, and the value is what you want to find, such as a definition or a phone number. A hash table is an array of slots, often called buckets. A hash function turns a key into a whole number, and the remainder after dividing that number by the count of slots picks the slot. Because the array lesson showed that reaching a slot by its index takes constant time, the whole lookup costs one calculation and one short look. A good hash function has three properties: the same key always gives the same slot, keys spread evenly across the slots, and the calculation is quick.

Here is the worked case, with a deliberately simple hash function. The table has ten slots, numbered zero to nine. To hash a word, give each letter its place in the alphabet, from one for a to twenty-six for z, add them up, and keep the remainder after dividing by ten.

Step one: store three words. Fig is six plus nine plus seven, twenty-two, so it goes in slot two. Lime is twelve plus nine plus thirteen plus five, thirty-nine, so slot nine. Pear is sixteen plus five plus one plus eighteen, forty, so slot zero.

Step two: store kiwi. Eleven plus nine plus twenty-three plus nine is fifty-two, which also points to slot two, where fig already sits. Two keys sharing a slot is called a collision. Luhn's answer, still common, is chaining: each slot holds a short list, and kiwi joins slot two's list after fig.

Step three: look up kiwi. The hash is fifty-two, so go to slot two, compare with fig, no, then with kiwi, yes. Two comparisons, and the other nine slots were never touched.

Step four: look up plum. Sixteen plus twelve plus twenty-one plus thirteen is sixty-two, so slot two again. Fig, no; kiwi, no; end of the list. Plum is not in the table, and two comparisons proved it.

Now a check. Where would the word mile go, and why is that a warning about this hash function? Answer before going on.

Mile is thirteen plus nine plus twelve plus five, thirty-nine, so slot nine, colliding with lime. It has the same letters in a different order, and adding letters ignores order, so every pair of words made of the same letters, such as lemon and melon, collides. Real hash functions mix in each character's position as well as its value, so that small changes to a key scatter it to an unrelated slot.

Collisions cannot be avoided altogether, since there are far more possible keys than slots. What keeps a table fast is the load factor, the number of stored items divided by the number of slots. With a good hash function the average chain is about as long as the load factor, so programs keep it below about one. When the table fills past that point, it creates a larger array, often twice the size, and puts every key into its new slot, a step called rehashing. Rehashing is slow, but rare, so lookups and insertions take constant time on average. Another way to handle collisions, called open addressing, skips the lists and simply tries the next slot along until it finds a free one.

The usual mistake is to believe that a hash table guarantees a lookup in one step. The guarantee is only on average, and it depends on the hash function spreading the keys. If every key lands in the same slot, through a poor function or an attacker choosing keys on purpose, the table becomes one long list and a lookup takes linear time. A second misunderstanding is expecting order. A hash table scatters keys deliberately, so listing them alphabetically means sorting them first; structures that keep keys in order come in the next lesson.

Hash tables sit behind the dictionary types built into many languages, which map keys to values, and behind caches. A cache keeps the results of slow work, such as a web page fetched across the network, under a key, such as the page's address. Before doing the slow work again, the program looks up the key. If it is there, the stored result is used at once. The word hash also appears in the security module, for functions with much stricter demands.

You can now hash a key to a slot, trace insertions and lookups with chaining, explain how the load factor keeps lookups fast on average, and say when a hash table is the wrong choice.

## Key ideas

- A hash table stores values in an array of slots, and a hash function turns each key into a number whose remainder after division by the slot count picks the slot.
- With letter positions added and the remainder taken after dividing by ten, fig goes to slot two, lime to slot nine and pear to slot zero, and kiwi collides with fig in slot two.
- Chaining handles collisions by keeping a short list in each slot, so finding kiwi or proving plum absent takes two comparisons in slot two.
- Keeping the load factor, items divided by slots, below about one by growing the table and rehashing makes lookups take constant time on average.
- Lookups degrade to linear time if many keys share one slot, so a good hash function must spread keys and treat anagrams like mile and lime differently.
- Hash tables power dictionaries and caches but keep no order among their keys.

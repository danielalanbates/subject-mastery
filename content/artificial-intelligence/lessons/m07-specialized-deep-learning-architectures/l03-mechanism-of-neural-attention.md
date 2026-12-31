# The Mechanism of Neural Attention

By 2014, translation networks worked in two halves. A recurrent encoder read the source sentence word by word and ended with one hidden state, a fixed-length list of numbers, and a recurrent decoder wrote the translation from that list alone. On short sentences the results were promising. On long ones quality fell steeply, as an analysis that year showed. The previous lesson explains why: a state of fixed size cannot hold everything. Later in 2014 Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio proposed a way around the bottleneck. Keep the encoder's state at every word, and let the decoder, each time it writes a word, look back over all of them and choose what to use. How can a network decide where to look, and learn that decision?

The mechanism is called attention. Each time the network needs information, it does three things. First, it scores every stored item for relevance to the current need. Second, it turns the scores into weights that are positive and add up to one. Third, it takes the weighted average of the items. The result is a blend dominated by the items with the highest scores.

The modern description gives the parts three names. The query is a list of numbers describing what the network is looking for right now. Each stored item offers a key, a list describing what it contains, and a value, the information it hands over. An item's score is how well its key matches the query, usually measured by the dot product: multiply the two lists number by number and add. The weights come from softmax, met in the module on neural networks: raise the constant e, about two point seven two, to the power of each score, then divide each result by their sum. Queries, keys and values are all made from the network's internal states by multiplying them by learned weights.

Here is the worked case, made up and shrunk to lists of two numbers. A network translating the English words my black cat into French is about to write the French word for cat. Its query is one and one. The key for the word cat is one and one, for the word black one and zero, and for the word my one and minus one. Real values are long lists; follow just one number from each, thirty for cat, twelve for black and six for my.

Step one: score each key against the query. Cat gives one times one plus one times one, which is two. Black gives one. The word my gives one minus one, which is zero.

Step two: raise e to each score. That gives about seven point three nine, two point seven two and one, which add to about eleven point one.

Step three: divide by the sum. The weights are about sixty-seven hundredths for cat, twenty-four hundredths for black and nine hundredths for my. They add to one.

Step four: blend the values. Sixty-seven hundredths of thirty, plus twenty-four hundredths of twelve, plus nine hundredths of six, gives about twenty-three point four. The output leans heavily on what cat offered, with a little of black mixed in.

Now a check. Suppose the query doubles, to two and two, while the keys stay the same. Does the weight on cat rise or fall, and roughly to what? Answer before going on.

It rises, to about eighty-seven hundredths. The scores double to four, two and zero, and because softmax works through powers of e, widening the gaps between scores lets the largest dominate more. Scaling a query up sharpens attention; scaling it down spreads it out. The next lesson shows why transformer designs deliberately shrink their scores.

Two properties make the mechanism powerful. First, every step is smooth. The weights change gradually as the scores change, so backpropagation can adjust the matrices that produce queries and keys, and the network learns where to look from nothing but the translation loss. Nobody labels which English word goes with which French word. Second, distance stops mattering. The decoder reaches the first word of a fifty-word sentence as directly as the last, with no chain of fifty multiplications in between, so the fading of the previous lesson no longer applies to anything the encoder stored at each position. When Bahdanau's team laid out the learned weights for each pair of words, they found sensible alignments, including the swapped order of adjective and noun between English and French.

The price is that every query is compared with every key. Translating a forty-word sentence into a forty-word sentence takes one thousand six hundred scores. Whether that price is worth paying everywhere, not just between encoder and decoder, is the question the next lesson answers.

The usual mistake is to treat attention weights as an explanation of a network's decision. They show which stored items were blended, and that is often suggestive, as the alignments were. But in 2019 researchers showed that, for some trained text classifiers, quite different attention weights could be substituted without changing the prediction, and a reply the same year argued that this does not make the weights meaningless. The weights are one piece of evidence about what a model used, not a full account of why it decided. The module on ethics and society returns to explaining models.

You can now compute attention weights from a query and keys, blend values with them, predict how scaling a query changes the focus, and say what attention weights do and do not reveal.

## Key ideas

- Attention scores every stored item against a query, turns the scores into weights that add to one with softmax, and returns the weighted average of the items' values.
- With query one and one and keys one and one, one and zero, and one and minus one, the scores two, one and zero become weights of about sixty-seven, twenty-four and nine hundredths.
- Doubling the query doubles the scores and raises the top weight to about eighty-seven hundredths, so the size of scores controls how sharp attention is.
- Because attention is smooth, where to look is learned by backpropagation from the task's loss, and any stored position is reached directly, without fading over distance.
- Attention weights show what was blended, not a complete explanation of why a model decided.

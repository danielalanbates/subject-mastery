# The Transformer Architecture Explained

In June 2017 a team of eight researchers, most of them at Google, posted a paper whose title was also a claim: Attention Is All You Need. Their translation network, which they called the transformer, contained no recurrence at all. It read every word of a sentence at once and used attention alone to pass information between positions. It set new records for English-to-German and English-to-French translation, and its smaller version trained in about twelve hours on eight graphics processors. As of the mid-2020s nearly every large language model is built on the same design. What does a transformer do in place of recurrence, and why does that make training so much faster?

The central step is self-attention. In the previous lesson, the decoder's queries looked at the encoder's words. In self-attention, every position in a sequence produces its own query, key and value, and every position attends to every position of the same sequence, itself included. In the sentence the old dog chased the ball, the position holding dog can draw on old and chased to build a new list of numbers that represents this dog in this sentence. Every position does this at the same time, because no position's calculation waits for another's result.

A transformer layer, usually called a block, has two parts. The first is self-attention run as several heads side by side, eight in the original model. Each head has its own learned weights for making queries, keys and values, so one head can come to link verbs with their subjects while another links pronouns to nouns, and their outputs are joined. The second part is a small fully connected network applied to each position separately, which works on what attention gathered. Around both parts sit the residual connections and normalization from the lesson on training deep networks, which let blocks be stacked; the original stacked six.

One problem remains. Attention is a weighted average, and an average ignores order. Shuffle the words of a sentence and each word attends to the same set of others, so dog bites man and man bites dog would look alike. The fix is a position signal: before the first block, a pattern of numbers unique to each position is added to that position's list. The original used waves of different frequencies; many later models learn their position signals or build position into the attention scores.

Here is the worked case, which counts the work and shows where the speed comes from. Take a passage of one thousand tokens, the pieces of text a model reads.

Step one: a recurrent network reads the passage in one thousand steps, each waiting for the step before. No number of extra processors can shorten that chain of waiting.

Step two: one attention head compares every position's query with every position's key, one thousand times one thousand, which is a million scores. Eight heads make eight million.

Step three: none of those scores depends on any other. They can be arranged as one large multiplication of tables of numbers, exactly the operation graphics processors are built for, and computed together. The transformer does more arithmetic than the recurrent network, but with far fewer waits.

Step four: double the passage to two thousand tokens. The recurrent chain doubles to two thousand steps. The scores per head quadruple, to four million, because both the number of queries and the number of keys double.

Now a check. A model built for passages of four thousand tokens is extended to sixteen thousand. By what factor does the number of attention scores per head grow? Answer before going on.

By sixteen. Four times the length means four times the queries, each compared with four times the keys. This square-law growth is the design's main cost, and much research as of the mid-2020s goes into cheaper approximations for very long inputs.

One detail ties back to the check in the previous lesson. The original heads used keys of sixty-four numbers. A dot product of two such lists, filled with random values that each have a spread of one, has a spread of about eight, the square root of sixty-four, so raw scores can easily differ by sixteen. Softmax would then put almost all the weight on one position, and the training signal for the others would nearly vanish. So every score is divided by eight before softmax, which keeps attention soft enough to learn.

For language, the original design had an encoder stack that reads the source and a decoder stack that writes the output. Most large language models as of the mid-2020s keep only a decoder stack, with a rule called a causal mask: each position may attend only to itself and earlier positions. With the mask, a model shown one sentence in training learns to predict every next token in it at once, without any position seeing the answer it is predicting.

The usual mistake is to conclude that because a transformer reads a whole sequence at once, it also writes a whole reply at once. Training is parallel, and so is reading a prompt. Writing is not. Each new token depends on the ones before it, so the model produces one token, appends it, and runs again. That loop is where the next module begins.

You can now explain self-attention and multiple heads, say why position signals are needed, count attention scores and predict how they grow with length, and separate parallel training from step-by-step writing.

## Key ideas

- In self-attention every position of a sequence attends to every position of the same sequence, and all positions are computed at the same time.
- A transformer block combines several attention heads with a per-position fully connected network, wrapped in residual connections and normalization, and blocks are stacked.
- Attention ignores order, so a position signal is added to each token's numbers before the first block.
- One head on a thousand tokens computes a million independent scores, so training runs in parallel, but the scores grow with the square of the length, sixteen times for four times the length.
- Scores are divided by the square root of the key length, eight for keys of sixty-four numbers, and generation still proceeds one token at a time.

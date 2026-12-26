# Predicting the Next Token

In 1951 Claude Shannon, the founder of information theory, published a study in which a person guessed a passage of English one letter at a time. A wrong guess was followed by another, and Shannon counted the guesses each letter needed. Many letters fell at the first attempt. From such counts Shannon estimated that, with long stretches of context, English carries only about one bit of information per letter, far below the nearly five bits needed to pick blindly among twenty-seven symbols. Most of a text, in other words, can be predicted from what came before it. A large language model is a machine for playing Shannon's guessing game. What exactly does it compute, how is it trained, and how does guessing become writing?

A language model works on tokens, the pieces of text in a fixed vocabulary. Many systems build that vocabulary with byte-pair encoding, a data-compression method adapted for translation networks in 2016. It starts from single characters or bytes and repeatedly merges the most frequent neighbouring pair into a new token, until the vocabulary reaches a chosen size, typically tens of thousands to a few hundred thousand tokens as of the mid-2020s. Common words become single tokens, rare words split into several pieces, and when the start is bytes, any text at all can be spelled out.

Given the tokens so far, the model outputs a probability for every token in the vocabulary: the probability that it comes next. Its final layer produces one total per vocabulary entry, and softmax turns the totals into probabilities. This is the probability for each next word that the module on reasoning promised. The probability of a whole passage then follows from a rule of that module: the chance of two things both happening is the chance of the first, times the chance of the second given the first. Applied token by token, a passage's probability is the product of its next-token probabilities.

Training uses log loss, one token at a time, as the lesson on loss functions said it would. Here is the worked case, with made-up probabilities for the training text the kettle is boiling.

Step one: after the token the, the model gives kettle a probability of one hundredth. The log loss, the negative natural logarithm of that probability, is about four point six.

Step two: after the kettle, it gives is a probability of one half, a loss of about seven tenths.

Step three: after the kettle is, it gives boiling one quarter, a loss of about one point three nine.

Step four: the total loss is about six point seven, an average of about two point two three per token. Multiply the three probabilities, one hundredth times one half times one quarter, and the model rates this continuation at one chance in eight hundred. Lowering the summed log loss is the same as raising that product, the maximum likelihood principle in action.

Step five: backpropagation adjusts every weight to raise all three probabilities, pushing hardest on kettle, where the loss was largest.

With the causal mask of the previous module, all three predictions come from one pass over the sentence, so a document of a thousand tokens supplies nearly a thousand training examples at once.

Now a check. Suppose training raises the probability of boiling from one quarter to one half, leaving the others alone. What happens to the probability of the continuation, and to the loss on that token? Answer before going on.

The probability doubles, to one chance in four hundred, and the loss on boiling falls from about one point three nine to about seven tenths. Each halving of a token's probability adds the same amount, about seven tenths, to its loss.

Writing is the same model run in a loop. Given a prompt, it computes probabilities for the next token, one token is chosen, it is appended to the text, and the model runs again on the longer text, until it chooses a token that marks the end. Always choosing the single most probable token tends to give flat, repetitive text, so most systems sample: they pick at random in proportion to the probabilities. A chat reply is produced the same way. The conversation is laid out as one text, with markers for who is speaking, and the model continues it. That is how the systems mentioned in the first module produce their replies; the lessons on fine-tuning explain why the continuation reads like a helpful answer.

Why should guessing the next token teach anything beyond grammar? Because good guesses need whatever makes text predictable. To give high probability to the right number after water at sea level boils at, a model must in effect store a fact. Researchers disagree about whether this amounts to understanding, as the first module warned, but the objective rewards any internal structure that improves the guess.

The usual mistake is to think the model sees words or letters. It sees token numbers. A word may arrive as one token or as two or three pieces, and the model never directly sees the letters inside a token. That is why models as of the mid-2020s have sometimes miscounted the letters in a word they use correctly, and why long numbers, split into chunks of digits, can trip up their arithmetic.

You can now say what a language model outputs, compute a passage's probability and its log loss from next-token probabilities, describe the loop that turns prediction into writing, and explain failures that come from tokens.

## Key ideas

- A language model outputs a probability for every token in its vocabulary, the probability that it comes next given the text so far.
- Byte-pair encoding builds the vocabulary by merging frequent neighbouring pieces, so common words are single tokens and rare words split into several.
- A passage's probability is the product of its next-token probabilities, and training minimizes the summed log loss, which is the same as maximizing that product.
- With probabilities one hundredth, one half and one quarter, the continuation is rated one in eight hundred, and doubling the last probability doubles the product to one in four hundred.
- Text is written one token at a time by choosing or sampling a token, appending it and running the model again.

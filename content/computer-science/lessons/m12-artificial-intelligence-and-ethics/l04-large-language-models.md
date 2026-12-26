# Large Language Models

In 1913 the Russian mathematician Andrey Markov sat down with the first twenty thousand letters of Alexander Pushkin's verse novel Eugene Onegin and counted. He sorted each letter as a vowel or a consonant and tallied what followed what. The chance that the next letter was a vowel depended strongly on whether the current one was. It was an early study of language as a chain of chances. A century later, programs built on the same question, what comes next, write essays and answer questions. How does predicting the next piece of text produce that, and where does it fall short?

A large language model is a neural network trained to predict the next token in a stretch of text. A token is a short piece of text: a common word, part of a longer word, or a punctuation mark. Given a sequence of tokens, the model outputs a probability for every token in its vocabulary, which often has tens of thousands of entries. To write, it picks one token, adds it to the text and predicts again, one token at a time.

Here is the worked case, with made-up counts to show the idea before the network.

Step one: count. Suppose that in some collection of text the word the is followed by river six times, by boat three times and by bridge once. Dividing by the ten cases gives probabilities of sixty percent for river, thirty for boat and ten for bridge. This is Markov's idea applied to words.

Step two: choose. A program that always took the most likely word would write river every time, and its text would be dull and repetitive. So systems usually sample, picking at random in proportion to the probabilities. Many offer a setting called temperature that sharpens or flattens the choice. At a temperature of one half, the probabilities are squared and rescaled: thirty-six, nine and one, out of forty-six, so river rises to about seventy-eight percent, boat falls to about twenty and bridge to about two.

Step three: notice what is missing. Looking back one word cannot tell that after we rowed across the, boat is unlikely and river or lake much likelier. Good prediction needs long context, often many sentences back.

Step four: see why a table cannot supply it. With a vocabulary of fifty thousand tokens, a table for one word of context needs fifty thousand times fifty thousand entries, two and a half billion. Two words of context need a hundred twenty-five trillion, and nearly all those combinations never occur in any text ever written, so their counts would be zero. Instead, a neural network, like those in the previous lesson, learns to compress patterns into weights and to handle contexts it has never seen. Since 2017 most such models use a design called the transformer, whose attention mechanism lets each position draw on any earlier token in the context. As of the mid-2020s, contexts of over a hundred thousand tokens are common.

Training happens in stages. In pretraining, the network reads trillions of tokens of text gathered largely from the web, books and code. At each position it predicts the next token, and its weights are nudged, by backpropagation, to make the actual next token more probable. Nobody labels this data, since the text supplies its own answers. Then comes fine-tuning: further training on example conversations written to show helpful answers, and on people's ratings of which of two answers is better, a method called reinforcement learning from human feedback. The largest models described publicly as of the mid-2020s have hundreds of billions of weights.

What can they do? As of the mid-2020s they write fluent prose, summarize and translate, draft and explain computer code and answer many factual questions well. Their limits follow from how they work. They produce plausible text, and plausible is not the same as true, so they sometimes state falsehoods confidently, an error usually called a hallucination. They know nothing after their training data was gathered unless connected to tools such as web search. They can slip on long arithmetic and on reasoning across many steps. Researchers disagree about what goes on inside. Some argue that predicting text this well requires internal models of the world described in it. Others argue that the models complete patterns in symbols without the grounding in experience that understanding requires. The evidence is still being argued over.

The usual mistake is to think of the model as a database that looks up stored sentences. A query of the kind in the databases module returns rows that exist, exactly. A language model has no table of documents to consult, though it can repeat passages it saw many times in training. It generates each answer fresh from its weights, which is why it can produce a fact that exists nowhere.

Now a check. A model writes a confident citation to a court case, with names, a year and a page number, but no such case exists. Using how the model generates text, explain how this happens. Answer before going on.

Legal writing is full of citations with exactly that shape, so after a sentence that calls for one, tokens forming a name, a year and a page number are highly probable. The model produces the likeliest-looking continuation. Nothing in that process checks the result against real cases, unless the system adds a search step.

You can now explain next-token prediction from counts to networks, describe pretraining and fine-tuning, and predict where a language model is likely to be strong or unreliable.

## Key ideas

- A large language model is a neural network that outputs a probability for every possible next token and writes by choosing one token at a time.
- With made-up counts of six, three and one, the next word is river sixty percent of the time, and a temperature of one half raises that to about seventy-eight percent.
- Counting tables cannot scale, since two words of context with a fifty-thousand-token vocabulary need a hundred twenty-five trillion entries, so networks compress patterns into weights.
- Models are pretrained to predict the next token on trillions of tokens of text and then fine-tuned on example answers and human preference ratings.
- Because they generate plausible text rather than look up stored facts, they can state falsehoods confidently, as with an invented court citation.

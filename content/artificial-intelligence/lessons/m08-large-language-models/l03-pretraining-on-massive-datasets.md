# Pretraining on Massive Datasets

Since 2008 a nonprofit organization called Common Crawl has copied large parts of the public web and given the archive away, adding crawls of billions of pages at a time. Much of what it collects is useless for learning: menus, cookie notices, spam, endless duplicates, text in scrambled encodings. Yet filtered versions of web archives like this one supply a large share of the text on which language models learn. How does guessing the next token of such text give a model broad knowledge, and how much model and how much text does it take?

Pretraining is the first and by far the largest stage of building a language model: training on an enormous collection of unlabeled text with the next-token objective of the lesson before last, before any training for particular tasks. It is self-supervised, the route the module on machine learning described, in which a model learns by predicting hidden parts of text, so the text supplies its own answers. Some influential models of 2018 hid about fifteen percent of the tokens in a passage and predicted them from both sides. Models built to write, the kind this module is about, hide only what comes next.

Why does this produce knowledge? A model lowers its log loss only by assigning higher probability to what actually follows, and across trillions of tokens what follows depends on everything: spelling, grammar, facts, arguments, the habits of programming languages, the style of a legal contract. Nothing tells the model to learn the boiling point of water. Learning it simply lowers the loss on every passage that mentions it. The same pressure has limits. Facts that appear rarely are learned weakly or not at all. Errors repeated often enough in the text are learned as readily as truths. And the model knows nothing written after its data were collected, a date often called its knowledge cutoff.

The data take work. Developers gather web text, books, encyclopedias, scientific papers and program code. They extract the text, identify its language, and remove near-duplicates, because repeated passages waste computation and encourage memorizing. They filter for quality with rules or with small classifiers, remove personal details and unwanted content, and choose how much of each source to mix in. They also try to remove the questions of tests that will later be used to evaluate the model, since a model that has read the answer key scores well without being capable, a problem the module on evaluation returns to. As of the mid-2020s, openly described models of the largest kind have been trained on trillions of tokens, some on more than ten trillion.

How should a fixed budget of computation be split between a bigger model and more text? In 2022 a team at DeepMind trained more than four hundred models of different sizes. They concluded that, for the best result from a given budget, the number of parameters and the number of training tokens should grow together, roughly twenty tokens for every parameter. Their model of seventy billion parameters, trained on one point four trillion tokens, outperformed their own earlier model four times its size that had seen far less text. A widely used rule of thumb puts the cost of training at about six arithmetic operations per parameter per token: two for the forward pass and four for the backward pass.

Here is the worked case, a made-up model of one billion parameters.

Step one: at twenty tokens per parameter, it should see twenty billion tokens.

Step two: the cost is six, times one billion parameters, times twenty billion tokens, which is one hundred twenty billion billion operations.

Step three: suppose a cluster of processors sustains a million billion operations every second. One hundred twenty billion billion divided by a million billion is one hundred twenty thousand seconds, about thirty-three hours.

Step four: scale the model up tenfold, to ten billion parameters, with twenty tokens each. Both the parameters and the tokens grow tenfold, so the cost grows a hundredfold, to about one hundred thirty-nine days on the same cluster.

Now a check. Instead, double the model to two billion parameters, keeping twenty tokens per parameter. How long does training take on the same cluster? Answer before going on.

About one hundred thirty-three hours, four times the original. Doubling the parameters doubles the tokens too, and the cost multiplies both. Compute-optimal training makes cost grow with the square of model size, which is why the largest models cost so much. Since the 2022 study, many developers have deliberately trained smaller models on far more than twenty tokens per parameter, accepting a costlier training run in exchange for a model that is cheaper to run once millions of people use it.

The usual mistake is to think that pretraining produces an assistant. It produces a base model, which continues text in the way text on the web tends to continue. Ask a base model what the capital of Peru is and it may answer, or it may carry on with three more quiz questions, because lists of quiz questions are what such lines are often followed by. The knowledge is there; the habit of answering is not. Turning one into the other is the work of the next lesson.

You can now say why next-token prediction on huge text yields broad knowledge and its limits, describe how training data are prepared, and estimate training cost from parameters and tokens.

## Key ideas

- Pretraining trains a model on enormous amounts of unlabeled text with the next-token objective, so the text supplies its own answers.
- Knowledge arises because whatever makes text predictable, from grammar to facts, lowers the loss, but rare facts are learned weakly, repeated errors are learned too, and nothing after the data's collection is known.
- Training data are gathered from many sources and then deduplicated, filtered for quality, cleaned of personal details and checked for leaked test questions.
- A 2022 study found that parameters and tokens should grow together, roughly twenty tokens per parameter, and training costs about six operations per parameter per token.
- A one-billion-parameter model on twenty billion tokens needs about one hundred twenty billion billion operations, about thirty-three hours at a million billion operations per second.

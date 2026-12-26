# Word Embeddings and Semantic Space

Sofa and couch share no letters, yet either can replace the other in almost any sentence. Banana can replace neither. In 1954 the linguist Zellig Harris argued that patterns like this are evidence about meaning: words that occur in similar surroundings tend to have similar meanings. The idea is now called the distributional hypothesis. A language model, as the previous lesson showed, receives only token numbers, and the number for sofa is no closer to the number for couch than to the number for banana. How does a model come to treat sofa and couch as neighbours, and what does near mean for a list of numbers?

Start with the plainest way to feed a token to a network. Give each token in a vocabulary of a hundred thousand its own list of a hundred thousand numbers, all zero except a single one in that token's place. Such lists are called one-hot. They make every pair of tokens exactly as different as every other pair, so nothing learned about sofa carries over to couch.

An embedding replaces each one-hot list with a short list of real numbers, called a vector, typically a few hundred to a few thousand numbers long. The vectors are stored as a table with one row per token, and this table is the first layer of a language model. Its rows start random and are learned by backpropagation along with every other weight. Here is why the learned rows come to reflect meaning. Training pushes each row in whatever direction improves the model's next-token guesses. Sofa and couch appear in similar surroundings, after sat on the, before cushions, so the same predictions are demanded around both, and their rows receive similar pushes. Over billions of examples, tokens used alike drift together. Harris's idea becomes a mechanical consequence of training.

Nearness between vectors is usually measured by cosine similarity. Take the dot product of the two vectors, multiplying them number by number and adding, and divide by the product of their lengths. A vector's length is the square root of the sum of its squared numbers. The result runs from minus one, for opposite directions, through zero, for unrelated ones, to one, for vectors pointing the same way.

Here is the worked case, with made-up vectors of three numbers. Sofa is three, four, zero. Couch is four, three, zero. Banana is zero, zero, five.

Step one: the dot product of sofa and couch is three times four, plus four times three, plus zero times zero, which is twenty-four.

Step two: each length is five, since nine plus sixteen is twenty-five, and twenty-five is the square of five. Banana's length is also five.

Step three: the cosine similarity of sofa and couch is twenty-four divided by five times five, which is ninety-six hundredths. They point almost the same way.

Step four: the dot product of sofa and banana is zero, because wherever one has a number the other has zero. Their similarity is zero.

Now a check. Add pillow, with the vector zero, four, three. Is pillow closer to sofa or to banana? Answer before going on.

Slightly closer to sofa. Pillow's length is five. Its dot product with sofa is sixteen, giving sixty-four hundredths, and with banana fifteen, giving sixty hundredths. Real vectors have hundreds of numbers, so a word can be close to several different neighbours at once in different directions.

Directions can carry relations too. In 2013 Tomas Mikolov and colleagues at Google trained small networks only to produce embeddings, from billions of words of text, and found that the step from a country's vector to its capital's vector was roughly the same for many pairs. Such regularities hold only approximately, but they show that the geometry encodes more than similarity.

Those early embeddings were static: one fixed vector per word. Pitch got the same vector in a sales pitch, a waterlogged football pitch and the pitch of a note. In a transformer, the table row is only the starting point. Each block rewrites a token's vector using attention to its neighbours, so by the later blocks the three pitches sit in different regions. These are called contextual embeddings, and they are what the layers of a modern language model actually work on.

The usual mistake is to think each number in an embedding stands for a nameable property, one for furniture, another for softness. Usually none does. Rotate every vector in the table by the same amount and all the dot products, and so all the similarities, stay exactly the same, so training has no reason to line meanings up with particular positions. Meaning is spread across directions, and researchers who want nameable features must search for them, a problem the lesson on transparency in the module on ethics returns to.

Because embeddings record how words are used, they also record the slants of the text they learn from. A 2016 study found that word vectors trained on news articles placed many occupations along a direction separating male from female words. The module on evaluation takes up how such bias is measured.

You can now explain why one-hot lists carry no similarity, describe how training draws embeddings of similar words together, compute a cosine similarity, and say why static and contextual embeddings differ.

## Key ideas

- An embedding gives each token a learned vector of a few hundred to a few thousand numbers, stored as the first layer of a language model.
- Tokens used in similar surroundings receive similar training pushes, so their vectors drift together, putting Harris's distributional hypothesis into practice.
- Cosine similarity divides the dot product of two vectors by the product of their lengths, so three, four, zero and four, three, zero score ninety-six hundredths, and either against zero, zero, five scores zero.
- Static embeddings give a word one vector, while transformers rewrite each token's vector in context, so different senses of a word end up in different regions.
- Individual numbers in an embedding rarely mean anything nameable, because rotating all vectors together leaves every similarity unchanged.

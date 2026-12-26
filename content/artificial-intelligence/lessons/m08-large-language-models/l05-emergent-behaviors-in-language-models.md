# Emergent Behaviors in Language Models

Give a language model the lines dog, chien; house, maison; apple, and a large enough model writes pomme. Nobody trained it on lists of English and French words; the pattern sits only in its input, and its weights do not change. In 2020 a team at OpenAI described a model of one hundred seventy-five billion parameters that could pick up many tasks from a handful of examples placed in its input this way. It did so far better than smaller models of the same family. The ability is called in-context learning. Smaller versions barely showed it, and nobody had designed it in. When abilities appear as models grow, are they arriving suddenly and unpredictably, or does it only look that way?

Start with what grows smoothly. Also in 2020, researchers reported that a language model's pretraining loss falls in a regular way as parameters, training tokens and computation increase. On a plot with both axes stretched logarithmically, so that each step along an axis multiplies the quantity tenfold, the loss falls close to a straight line. That pattern is called a power law, and it held across a very wide range of sizes. Such scaling laws let developers predict the loss of a large model from small ones before paying to train it. They are among the best-established findings about language models.

Task performance looked different. In 2022 a group of researchers catalogued tasks on which small and medium models scored no better than chance and then, past some size, accuracy rose sharply. They defined an emergent ability as one absent in smaller models and present in larger ones, which therefore could not be predicted by extending the trend of the small models. Their examples included arithmetic with several digits, unscrambling words, and the benefit of prompting a model to write out intermediate steps before an answer, which helped large models and did little for small ones. Translation belongs in the same story: models trained mostly on text in single languages learn to translate from the scattered pairs of languages the web happens to contain, and the skill improves markedly with scale.

In 2023 Rylan Schaeffer, Brando Miranda and Sanmi Koyejo at Stanford argued that many of these jumps come from how the tasks were scored. A test that gives credit only for a completely correct answer can turn steady progress into an apparent leap. Here is the worked case, made up to show the mechanism. Suppose a task's answers are ten tokens long and are marked right only if every token is right, and suppose, as a simplification, that the model's errors on different tokens are independent.

Step one: four models of increasing size get each token right with probability one half, eight tenths, nine tenths and ninety-nine hundredths. Each step looks like ordinary, gradual improvement.

Step two: the chance of a fully correct answer is the per-token chance multiplied by itself ten times. For the smallest model that is about one in a thousand.

Step three: for the second model it is about eleven in a hundred, and for the third about thirty-five in a hundred.

Step four: for the largest it is about ninety in a hundred. On a chart of exact-match accuracy, the first models sit near zero and then the line shoots up. Nothing sudden happened inside the models; the scoring multiplied small gains together.

Now a check. A fifth model gets each token right with probability ninety-five hundredths. About what fraction of its ten-token answers are fully correct? Answer before going on.

About six in ten. Ninety-five hundredths multiplied by itself ten times is about sixty hundredths. A model wrong on one token in twenty still fails four answers in ten, which shows how harshly all-or-nothing scoring treats near misses.

The Stanford group found that when the same outputs were scored with measures giving partial credit, many supposed jumps became smooth curves. That does not settle everything. Some researchers reply that the abilities people care about are often all-or-nothing in use: a program with one wrong character does not run, so a jump in exact-match accuracy is a real jump in usefulness. Others point to cases that stayed abrupt under several measures. As of the mid-2020s the established part is that loss improves predictably with scale and that many task scores rise steeply over some range of sizes. What remains contested is how many abilities appear abruptly under any reasonable measure, and how well anyone can forecast which ability will appear at which size.

The usual mistake is to read a sharp rise on a chart of task accuracy as proof that something switched on inside the model at that size. Before concluding that, check how the task was scored. An all-or-nothing measure applied to gradual improvement produces exactly that shape, as the worked case showed. The opposite mistake is just as common: treating the smoothness of the loss as a guarantee that any particular skill will arrive on schedule. The modules on evaluation and on the future of the field return to what benchmarks can show and to what scaling may or may not deliver.

You can now describe scaling laws for loss, define an emergent ability, show how exact-match scoring turns gradual gains into an apparent leap, and state what is settled and what is disputed about emergence.

## Key ideas

- Pretraining loss falls smoothly and predictably, roughly as a power law, as parameters, data and computation grow.
- An emergent ability is one absent in smaller models and present in larger ones, not predictable by extending the small models' trend, and examples have included in-context learning and multi-digit arithmetic.
- If each of ten tokens must be right, per-token accuracies of one half, eight tenths, nine tenths and ninety-nine hundredths give fully correct rates of about one in a thousand, eleven, thirty-five and ninety in a hundred.
- A 2023 analysis found that many apparent jumps become smooth when outputs are scored with partial credit, though some researchers hold that certain abrupt changes are real or matter in practice.
- A steep rise in all-or-nothing accuracy does not by itself show a sudden internal change, and smooth loss does not guarantee when a particular skill will appear.

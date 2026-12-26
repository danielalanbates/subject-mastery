# Learning from Labeled Data

In 1989 a group at Bell Laboratories that included Yann LeCun trained a program to read handwritten ZIP code digits. The digits had been cut from envelopes passing through the post office in Buffalo, New York, and each image came paired with the digit a person had recognized in it. Nobody wrote down what makes a seven a seven: how long the stroke, how sharp the corner, whether it has a bar across the middle. The program worked that out from the examples. How can a program learn a task that nobody can describe, and what decides its answer for a case it has never seen?

The method is supervised learning. Each training example is a pair: an input, and the correct output for it, called the label. The input is usually a list of numbers called features. For a scanned digit, the features are the brightness of each dot in the image; for a loan application they might be income, debt and years in a job. The label is the answer that a person, a measurement or a later event supplied. The word supervised refers to those answers, as if a teacher had marked every example. It does not mean that someone watches the program while it trains.

Supervised tasks come in two kinds. When the label is one of a fixed set of categories, such as the ten digits, or spam versus ordinary mail, the task is classification. When the label is a quantity, such as tomorrow's rainfall in millimetres or a flight's delay in minutes, the task is regression. The machinery is the same in both.

That machinery has three parts. First, a family of candidate functions, each turning features into a prediction, fixed before training: for example, all straight lines, or all networks of a certain shape. Second, a loss, a number that scores how badly a candidate's predictions miss the labels. Third, a search that hunts through the family for the candidate with the lowest loss on the training examples. The winner is the model, used afterwards on new inputs. Later modules treat the loss and the search; this lesson is about the family.

Here is the worked case, a made-up garden. A gardener labels three mornings with how long the sprinklers should run, judged by that morning's soil moisture reading.

Step one: the labeled examples. A moisture reading of ten gets thirty minutes of watering, a reading of twenty gets twenty minutes, and a reading of thirty gets ten minutes.

Step two: choose the family of straight lines. Exactly one line passes through all three examples: minutes equal forty minus the reading. Its loss on the training examples is zero.

Step three: predict a new case. For a reading of twenty-five, which no example covered, the line says fifteen minutes.

Step four: now choose a looser family, smooth curves of any shape. A curve that weaves above the line between ten and twenty and below it between twenty and thirty also passes through all three points exactly, and one such curve predicts ten minutes for a reading of twenty-five. Its training loss is also zero.

Step five: compare. Both models fit every label perfectly, yet they disagree about the new case by five minutes. The examples alone could not settle the answer. What settled it was the family each learner was allowed to choose from.

That is the central fact about learning from examples. Finitely many labeled pairs are consistent with endlessly many functions, so every learner must bring assumptions that prefer some functions over others. Those assumptions are called its inductive bias. The straight-line family assumes that the effect of moisture is steady. The image networks of a later module assume that a pattern means the same thing wherever it appears in a picture. Good inductive bias matches how the world works; bad inductive bias spoils predictions however much data arrives.

The labels set a second limit. A model learns whatever the labels say, including their mistakes and their blind spots. If the gardener overwatered on hot days, the model learns to overwater. If no example had a reading above thirty, the model's answer for a reading of fifty rests on its assumptions alone: the line would say minus ten minutes, which is impossible. Labels are also costly to collect, which motivates the next two lessons: learning with no labels, and learning from a score.

Now a check. Classify each task as classification or regression: predicting the number of passengers on tomorrow's first train; deciding whether a photo of a mole calls for a doctor's attention; estimating a child's age from an X-ray of the hand. Answer before going on.

The passenger count is regression, since the label is a quantity. The mole photo is classification, with two categories. The age estimate is regression, even though ages are often recorded in whole years, because the label is a quantity on a scale where nearby answers are nearly right.

The usual mistake is to believe that a model which fits its training examples perfectly has learned the task. The curve in step four fitted perfectly and still disagreed with the line. Perfect fit shows that the family was flexible enough, nothing more. Whether a model has learned depends on how it does on examples it never saw, which is why the lesson on data splits sets some aside.

You can now name the parts of a supervised learning problem, tell classification from regression, and explain why the choice of model family, not the labels alone, decides the answer for a new input.

## Key ideas

- Supervised learning fits a model to training examples that pair inputs, called features, with correct outputs, called labels.
- Classification predicts one of a fixed set of categories, while regression predicts a quantity.
- A supervised learner needs a family of candidate functions, a loss that scores misses against the labels, and a search for the candidate with the lowest loss.
- Finitely many examples fit endlessly many functions, so the learner's inductive bias decides its answer for new inputs; in the garden case two perfect fits predicted fifteen and ten minutes.
- A model inherits the errors and gaps of its labels, and a perfect fit to the training examples does not show that it will predict new cases well.

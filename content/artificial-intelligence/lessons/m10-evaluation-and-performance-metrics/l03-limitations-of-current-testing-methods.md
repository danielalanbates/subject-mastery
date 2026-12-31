# Limitations of Current Testing Methods

What happens when you build a second copy of a famous test? In 2019 Benjamin Recht and three colleagues did exactly that for the most famous image benchmark of the 2010s, the collection of photographs sorted into a thousand categories. They gathered new photographs from the same kind of source, labeled them by the same procedure, and tested dozens of published classifiers on the new set. Every model tested did worse, with accuracies falling by roughly eleven to fourteen percentage points. Yet the models stayed in nearly the same order, and the authors traced most of the drop to subtle differences in the new images rather than to years of tuning on the old test. A high score had been real, and still it had not carried over to fresh pictures of the same things. Why do benchmark scores so often promise more competence than they deliver?

There are three main gaps between a score and a skill, and each needs a different remedy.

The first gap is contamination: the test items, or close copies of them, were in the training data. The lesson on pretraining noted that builders of language models try to remove benchmark questions from their training text, because a model that has read the answer key scores well without being capable. Removal is hard. Web text is vast, questions get copied onto forums and study sites, and a reworded copy slips past a search for exact matches. Here is a worked case, made up for clarity.

Step one: the setup. A benchmark has one thousand questions. Unknown to its users, three hundred of them, with answers, appeared in a model's training text.

Step two: the two parts. On the three hundred it has seen, the model is right ninety-five percent of the time, largely by recall. On the seven hundred it has not seen, it is right sixty percent of the time.

Step three: combine. Ninety-five percent of three hundred is two hundred eighty-five. Sixty percent of seven hundred is four hundred twenty. Together that is seven hundred five correct, a reported score of about seventy point five percent.

Step four: compare. The model's ability on genuinely new questions is sixty percent. The leak added more than ten points, and nothing in the single reported number reveals it. The gap between the seen and unseen parts is itself the signature, which is why researchers look for it. One test compares scores on items published before a model's training data was gathered with items published after. Studies of coding benchmarks in the mid-2020s found some models doing markedly better on contest problems from before that date than on problems from after it.

Now a check. Suppose half of the thousand questions had leaked, with the same ninety-five and sixty percent rates. What score would be reported? Answer before going on.

Seventy-seven and a half percent. Five hundred seen questions give four hundred seventy-five correct, five hundred unseen give three hundred, and seven hundred seventy-five out of a thousand is seventy-seven and a half. The more of the test that leaks, the more the score measures memory rather than skill.

The second gap is shortcuts inside the benchmark itself. People who write test items leave patterns, and a learner rewarded only for the right answer will use any pattern that works. In 2018 Suchin Gururangan and colleagues studied a large dataset of sentence pairs in which a model must say whether the second sentence follows from the first, contradicts it, or neither. A classifier shown only the second sentence, never the first, was right about two thirds of the time, against one third by guessing. Writers asked to produce contradictions had often reached for words such as not and nobody, and models learned the words instead of the logic. Their high scores were partly earned by a trick that would fail on any sentence written differently.

The third gap is the format. Most benchmarks pose a single, self-contained question with all the information supplied and one correct answer. Real work rarely looks like that. A useful assistant must ask for missing facts, carry a task across many steps, notice and repair its own mistakes, and decide when to stop. A model can top a leaderboard of short questions and still stumble through a task that takes an afternoon. Add the pressure of the leaderboard itself, the drift that Goodhart's principle from the lesson on rewards predicts once a measure becomes a target, and scores can rise faster than the skill they stand for.

Researchers respond by keeping test sets private, refreshing items so that no fixed answer key exists to leak, building tests from long, realistic tasks, and checking how models perform for real users after deployment.

The usual mistake runs in two directions. One is to take a high score as proof of competence, ignoring all three gaps. The other is to assume that any drop on a fresh test proves memorization or tuning on the old test. The image study shows why that is too quick. Its models had not simply been fitted to their old test, as their nearly unchanged ranking suggests; the new photographs were a little different. Telling the explanations apart takes the kind of evidence used in the worked case: scores on carefully matched items that the model could and could not have seen.

You can now name the three gaps between a benchmark score and real competence, estimate how much a leak inflates a score, and explain why a falling score on a new test needs diagnosis before blame.

## Key ideas

- Benchmark scores can overstate competence through contamination, shortcuts in the test items, and a format narrower than real tasks.
- When three hundred of a thousand questions leak and the model is right on ninety-five percent of them but sixty percent of the rest, it reports seventy point five percent against a true sixty.
- Comparing scores on items the model could and could not have seen, for example items published before and after its training data was gathered, exposes contamination.
- In 2018 a classifier shown only the second sentence of each pair scored about two thirds on a three-way inference dataset, because item writers had left telltale words.
- When new photographs were collected for a famous image benchmark in 2019, accuracies fell by about eleven to fourteen points but rankings held, showing that a drop can come from a shift in the data rather than memorization.

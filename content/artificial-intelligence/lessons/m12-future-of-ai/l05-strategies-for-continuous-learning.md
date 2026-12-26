# Strategies for Continuous Learning

In 2016, speaking at a conference in Toronto, Geoffrey Hinton, one of the researchers behind backpropagation, said in substance that people should stop training radiologists, because within about five years deep learning would do better than them. Networks did go on to match specialists on a number of narrow image-reading tasks. Yet years later radiologists were in short supply in many countries, and AI had entered their work mostly as a helper, as in the screening trial of the previous lesson. One of the most knowledgeable people in the field had folded two different claims into one: a claim about what a model could do on a test, and a claim about how hospitals, regulators and patients would use it. If an expert can blur those, how can anyone keep learning about AI after a course like this one ends, without being carried away by every announcement or dismissing real change?

The first strategy is to take claims apart. Almost every statement about AI mixes four kinds of claim. A capability claim says what a system can do. An evidence claim says how that was measured. A deployment claim says who will use it, for what, at what cost and under what rules. A timeline claim says when. Each has its own evidence, and strength in one says little about the others. The radiology prediction was a strong capability claim carrying a weak deployment claim and a weak timeline claim.

The second strategy is to read evidence with the tools you now have. Here is a worked case, made up for practice. A company announces that its new model scores ninety-two percent on a benchmark of medical exam questions, beating a rival's eighty-nine, and says it now performs at the level of a doctor.

Step one: separate the claims. Ninety-two percent is an evidence claim about a test. Performing at the level of a doctor is a capability claim about the world, and the lesson on testing limits showed that exam questions, with every fact supplied and one right answer, are a narrow slice of a doctor's work.

Step two: check the comparison. Were both scores produced under the same conditions, with the same prompts and the same number of attempts? On a test of five hundred questions, a three-point lead is fifteen questions, and the lesson on benchmarks showed that whether that means anything depends on how many questions the two models disagree on.

Step three: check for leakage. Medical exam questions circulate widely in study guides and forums. Were these questions published before the model's training data was gathered? If so, part of the score may be recall.

Step four: think about use. A tool tested on a question set rich in disease will show lower precision in a general clinic, as the lesson on precision and recall showed, and a change of hospital can bring the distribution shift of the lesson on robustness.

Step five: state what follows. The model probably answers this kind of exam question about as well as its rival, perhaps a little better. Whether it helps patients is a different question, answered by trials in real clinics.

Now a check. A made-up startup says its AI agent completed ninety percent of tasks in its own test of handling customer emails. Name two questions you would ask before believing that it will handle your company's email. Answer before going on.

Good first questions include who chose the tasks and whether they resemble your emails, since a test built by the seller may favor easy cases. Ask what counted as completed, and who judged it. And ask what a simple baseline, such as a set of template replies, would have scored on the same test. Each comes straight from the module on evaluation.

The third strategy is a routine you can sustain. Go to primary sources when a claim matters: the research paper, the developer's technical report, or an independent evaluation, rather than coverage of them. Learn to read a paper in passes, as the computer scientist Srinivasan Keshav suggested in 2007. First read the title, abstract, figures and conclusions to see whether it matters to you, then the main argument, and only for papers that deserve it, every detail. Try small experiments yourself, because running a model on your own examples teaches its strengths and failures faster than reading about them. And keep a forecast log. Write down predictions about AI with a probability attached, then score them when the date arrives. This is calibration, from the lesson on robustness, applied to yourself.

The usual mistake is to believe that keeping up means following everything. New models, products and papers appear every week, and following them all produces a heap of facts with no structure, most of them obsolete within a year. The ideas of this course change far more slowly: loss and optimization, generalization and overfitting, attention and scale, rewards and their hacking, evaluation and its limits. Each new development can be read as a new answer to one of those old questions. Ask what objective it optimizes, what data it learned from, how it was evaluated, and where it would fail. Those four questions sort most announcements in minutes.

You can now split an AI claim into capability, evidence, deployment and timeline, and check a reported result for fair comparison, leakage, base rates and shift. A routine of primary sources, small experiments and scored forecasts will keep that understanding current long after this course.

## Key ideas

- A 2016 prediction that radiologists would soon be unnecessary combined a strong claim about test performance with weak claims about deployment and timing.
- Claims about AI mix capability, evidence, deployment and timeline, and each needs its own evidence.
- Evaluating an announced score means checking that comparisons used the same conditions, that test items did not leak into training, and that base rates and data shift in real use are considered.
- A sustainable routine relies on primary sources, reading papers in passes, small personal experiments and a scored log of one's own forecasts.
- New developments are best understood as new answers to durable questions about objectives, data, evaluation and failure.

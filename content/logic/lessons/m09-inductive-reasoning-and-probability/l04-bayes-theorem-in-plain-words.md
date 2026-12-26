# Bayes Theorem in Plain Words

During the Second World War, at Bletchley Park, Alan Turing and his colleagues needed a way to add up many small clues about the settings of German cipher machines. Turing measured evidence in a unit he called the ban, and a tenth of it, the deciban, became the working unit. A clue worth one ban multiplied the odds on a hypothesis by ten. The name came from Banbury, the town where the long sheets of paper used in the method were printed. Why measure evidence by how much it multiplies the odds, and why would anyone prefer to add clues rather than multiply them?

The answer is Bayes' theorem, named for Thomas Bayes, an eighteenth-century English minister whose essay on the subject was published after his death. The previous lesson used it without naming it, by counting. This lesson states it as a rule for updating a belief when evidence arrives. Its cleanest form uses odds rather than probabilities. The odds on a hypothesis compare the chance that it is true with the chance that it is false: a probability of one quarter is odds of one to three.

Here is the rule in plain words. New odds equal old odds times the likelihood ratio. The old odds, called the prior, express what you believed before the evidence. The likelihood ratio measures the evidence: how many times more likely you would be to see this evidence if the hypothesis were true than if it were false. The new odds, called the posterior, express what you should believe after.

Why multiply? Counting shows it. Odds of one to three mean picturing one case where the hypothesis is true for every three where it is false. Evidence that turns up eight times as often in the true cases as in the false ones keeps the true cases eight times as well as the false ones. Whatever survives has the old ratio scaled up by eight. Multiplying is just the bookkeeping for that thinning out.

Here is a made-up case, worked in steps.

Step one: the prior. An auction house is offered a landscape attributed to Hendrik Vos, a painter invented for this example. From experience, it judges that about one in four such works offered to it is genuine. The prior odds are one to three.

Step two: the first evidence. A conservator finds that the canvas weave matches the supplier Vos is known to have used. That match turns up in eighty percent of genuine Vos paintings and in ten percent of other paintings from the period. The likelihood ratio is eighty percent divided by ten percent, which is eight.

Step three: update. One to three, times eight, gives eight to three. As a probability, that is eight out of eleven, about seventy-three percent.

Step four: check by counting. Picture four hundred offered paintings, one hundred genuine and three hundred not. The weave matches in eighty of the genuine ones and thirty of the others. Among the one hundred ten matches, eighty are genuine and thirty are not, eight to three, exactly as the rule said.

Step five: a second, independent piece of evidence. A specialist judges the brushwork typical of Vos. Specialists say this of ninety percent of genuine works and thirty percent of others, a likelihood ratio of three. The posterior from step three now serves as the prior. Eight to three, times three, gives twenty-four to three, which is eight to one, a probability of about eighty-nine percent.

Turing's units turn the same calculation into addition. A likelihood ratio of eight is worth about nine decibans, a ratio of three about five, and the prior odds of one to three about minus five. Adding gives about nine decibans, which is odds of about eight to one. Logarithms turn multiplying into adding, and adding is far easier when there are dozens of clues on a worksheet.

The usual mistake is to multiply by evidence that is not independent. Suppose two newspapers report that the painting is genuine, but both got the story from the same dealer. That is one piece of evidence, not two, and multiplying by its ratio twice inflates the posterior. Each new clue must be assessed given everything already counted. A second mistake is to start from a prior of zero. Zero times any likelihood ratio is still zero, so no evidence can ever move a belief that something is impossible. A sensible reasoner leaves at least a little room for being wrong.

Your turn. A claim starts at odds of one to four. Evidence arrives that is six times as likely if the claim is true as if it is false. What are the new odds, and what is the new probability? Answer before going on.

One to four, times six, gives six to four, which simplifies to three to two. Three to two means three chances for every two against, a probability of three fifths, or sixty percent. A belief that began at twenty percent now leans in favor, but not by much.

You can now state Bayes' theorem in odds form, compute a likelihood ratio from two rates, update a belief step by step as evidence arrives, and explain why dependent evidence and a prior of zero break the rule.

## Key ideas
- In odds form, Bayes' theorem says that new odds equal old odds times the likelihood ratio.
- The likelihood ratio is how many times more likely the evidence is if the hypothesis is true than if it is false.
- Prior odds of one to three and evidence with a likelihood ratio of eight give posterior odds of eight to three, about seventy-three percent.
- With independent evidence, each posterior becomes the next prior, so likelihood ratios multiply, and Turing's decibans let them be added instead.
- Counting the same evidence twice, or starting from a prior of zero, breaks the updating rule.

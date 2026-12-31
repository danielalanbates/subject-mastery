# Conditional Probability and Two-Way Tables

In Britain and the United States, two statements about smoking and lung cancer are both true. Most people who develop lung cancer have smoked. Yet most smokers never develop lung cancer. They sound as if they contradict each other, and they do not, because they divide by different groups. The first is about people with lung cancer and asks what share of them smoked. The second is about smokers and asks what share of them get the disease. Neither statement weakens the other, and smoking still raises the risk many times over. Which group you divide by is the whole subject of conditional probability.

The conditional probability of an event F given an event E is the probability that F happens when we already know that E has happened. Knowing E shrinks the sample space. Every outcome outside E is ruled out, and the question becomes what share of the outcomes still in play also belong to F. Written as a rule, the probability of F given E is the probability of E and F together, divided by the probability of E. The top of that fraction is the part of E that is also in F, and the bottom is all of E, the new, smaller world. The word "given" always names the group you divide by.

Counts make this concrete. A two-way table records how many individuals fall into each combination of two categorical variables. With two categories each, it has four cells, plus totals for each row and each column, called the margins, and a grand total.

A worked case with made-up counts. A mail service sorts 500 messages two ways: spam or not spam, and whether or not the message contains the word "free". Here are the four cells. Spam that contains "free": sixty. Spam without it: forty. Ordinary mail that contains "free": twenty. Ordinary mail without it: three hundred eighty. So there are one hundred spam messages and four hundred ordinary ones, and eighty messages contain "free" while four hundred twenty do not.

Step one: a marginal probability, which uses one variable and ignores the other. The probability that a message is spam is one hundred out of five hundred, point two.

Step two: a joint probability, the chance of two things at once, out of everything. The probability that a message is spam and contains "free" is sixty out of five hundred, point one two.

Step three: a conditional probability. What is the probability that a message contains "free", given that it is spam? Shrink the world to the one hundred spam messages. Sixty of them contain the word, so the answer is sixty out of one hundred, point six.

Step four: turn the question around. What is the probability that a message is spam, given that it contains "free"? Now the world is the eighty messages with the word. Sixty of them are spam, so the answer is sixty out of eighty, point seven five.

Step five: check with the rule. The joint probability, point one two, divided by the probability of containing "free", eighty out of five hundred or point one six, gives point seven five, the same answer as counting.

Read the result in context. A message chosen at random is spam with probability point two. Once you see the word "free", that rises to point seven five, so the word is real evidence. Notice too that conditional probabilities with the same condition add to one: given spam, the chance of "free" is point six and the chance of no "free" is point four.

The usual mistake is to swap the condition and the event. The probability that spam contains "free" is point six. The probability that a message containing "free" is spam is point seven five. Different questions, different groups, different answers. In the smoking example the swap is larger still: the share of lung cancer patients who smoked is high, while the share of smokers who get lung cancer is far lower. When a court treats the chance of the evidence given innocence as if it were the chance of innocence given the evidence, the error has its own name, the prosecutor's fallacy, and it returns in the next two lessons. A second slip is to divide by the grand total when a condition has been given. Once you know the message is spam, the other four hundred messages no longer count.

Your turn. Among messages that do not contain "free", what is the probability that a message is spam? Answer before going on.

The condition is "does not contain free", so the world is those four hundred twenty messages. Forty of them are spam. Forty out of four hundred twenty is about point zero nine five, roughly one in ten. Seeing the word lifts the chance of spam from point two to point seven five, and its absence lowers it to about point one.

You can now read the four cells of a two-way table described in words, find marginal, joint and conditional probabilities from it, and say which group a conditional probability divides by. Comparing a conditional probability with the plain one, as point seven five was compared with point two, is how the next lesson decides whether two events are independent.

## Key ideas

- The conditional probability of F given E is the probability of F when E is known to have happened, found by dividing the probability of both by the probability of E.
- In a two-way table, a conditional probability divides a cell count by the total of the row or column named by the condition, not by the grand total.
- With sixty spam messages containing "free" out of one hundred spam and eighty containing "free" in all, the chance of "free" given spam is point six and of spam given "free" is point seven five.
- The probability of F given E is usually different from the probability of E given F, and confusing the two is the transposed conditional, or prosecutor's fallacy.
- Most lung cancer patients have smoked and most smokers never get lung cancer, because the two statements condition on different groups.

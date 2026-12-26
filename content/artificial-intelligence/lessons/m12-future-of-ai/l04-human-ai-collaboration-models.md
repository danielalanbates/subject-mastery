# Human AI Collaboration Models

In 2023 a team led by Fabrizio Dell'Acqua ran an experiment with seven hundred fifty-eight consultants at the Boston Consulting Group. On eighteen realistic tasks, such as developing and marketing a new product, consultants given a language model finished about twelve percent more tasks, worked about a quarter faster, and produced work judged more than forty percent better. On one more task, chosen because the model would get it wrong, consultants with the model were nineteen percentage points less likely to reach the right answer than those without it. The authors called the boundary between those two kinds of task a jagged frontier: AI is strong on some tasks and weak on others nearby, and the line is hard to see from the inside. When does a person working with AI do better than either alone, and how should the work be divided?

Look first at how work is divided in practice. In one arrangement the AI is an assistant: it drafts, suggests and summarizes, and a person decides what to keep. In another it triages: it sorts incoming cases and routes them, handling routine ones and sending hard ones to people. In a third it is a second reader, checking work a person has already done. The consultants used the first. A large Swedish trial of breast cancer screening tested the second. In the trial, reported in 2023 by Kristina Lång and colleagues, about eighty thousand women were divided between standard screening, in which two radiologists read every exam, and AI-supported screening. There the AI scored each exam for risk; most exams were read by one radiologist, and the highest-risk ones by two. The AI group had two hundred forty-four cancers detected against two hundred three in the standard group, with about forty-four percent less reading work for radiologists.

Why did that division work? Because each case went to whoever handled it better. Whether a team beats both of its members depends on exactly that, and a made-up case shows how to check.

Step one: the machine alone. An insurance office reviews one thousand claims. Its AI is confident on seven hundred and right on ninety-eight percent of them, six hundred eighty-six claims. On the other three hundred it is right only seventy-five percent of the time, two hundred twenty-five claims. Alone, it gets nine hundred eleven right, about ninety-one percent.

Step two: the people alone. The office's human reviewers are right on ninety percent of claims overall.

Step three: divide the work. The AI decides its seven hundred confident cases, and people decide the three hundred others. Those are hard cases for people too, so suppose reviewers get eighty-five percent of them right, two hundred fifty-five claims. The team gets six hundred eighty-six plus two hundred fifty-five, nine hundred forty-one right, about ninety-four percent. That beats both the machine and the people.

Step four: the catch. The gain exists only if the reviewers actually judge the hard cases. If they mostly accept whatever the AI suggests, the team does no better than the AI alone.

Now a check. Suppose reviewers were right on only seventy percent of the three hundred hard cases. How does the team compare with the AI alone and with the people alone? Answer before going on.

The team gets six hundred eighty-six plus two hundred ten, eight hundred ninety-six right, about ninety percent: worse than the AI alone at ninety-one, and slightly worse than the people alone. Sending cases to people helps only where people beat the machine on exactly those cases.

The hardest part of collaboration is calibrating trust. Over-reliance, often called automation bias, is accepting machine output without enough scrutiny; it is what hurt the consultants on the task outside the frontier. Under-reliance is the reverse. In 2015 Berkeley Dietvorst and colleagues found that people who watched a forecasting algorithm make mistakes abandoned it in favor of their own judgment, even when the algorithm made smaller errors than they did. Both waste the team's potential.

The engineering psychologist Lisanne Bainbridge identified a deeper problem in 1983, in a paper called Ironies of Automation. The more of a job a machine does, the more the person's remaining role is to take over in the rare, difficult cases the machine cannot handle. Yet people who rarely practice a skill lose it, and people watching a reliable machine stop paying attention. Automation can leave people the hardest work with the least preparation for it.

Designers respond in several ways. Systems can show their uncertainty, so people know which outputs deserve checking. People can be asked to form their own judgment before seeing the AI's, so the suggestion does not anchor them. Some cases can be kept fully manual to preserve skill. And teams can measure combined performance directly, as the trial did, rather than assume it.

The usual mistake is to believe that keeping a human in the loop guarantees good results. A person who rubber-stamps a machine adds delay without adding judgment, and a person routed the wrong cases makes the team worse, as the check showed. Collaboration works when the division of labor follows the jagged frontier, and when the people involved know where it runs.

You can now describe three ways of dividing work between people and AI, calculate whether a team beats each member alone, explain automation bias and algorithm aversion, and state Bainbridge's irony.

## Key ideas

- In a 2023 experiment, consultants using a language model did more, faster and better work on tasks within its abilities, but were nineteen points less likely to be right on a task outside them.
- AI can serve as an assistant, a triage step or a second reader, and a large 2023 screening trial found AI triage detected more cancers while cutting radiologists' reading work by about forty-four percent.
- A team beats both members only when each case goes to whichever handles it better; deferring hard cases to people who are worse on them lowers accuracy.
- Over-reliance on AI is automation bias, and abandoning an algorithm after seeing it err, even when it beats human judgment, is algorithm aversion.
- Bainbridge's irony of automation is that the more a machine does, the more people are left the hardest cases with the least practice.

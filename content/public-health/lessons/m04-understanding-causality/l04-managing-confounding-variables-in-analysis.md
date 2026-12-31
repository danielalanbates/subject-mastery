# Managing Confounding Variables in Analysis

Twenty years after a health survey in Whickham, a district near Newcastle in northeast England, researchers checked which of the women surveyed in the early 1970s were still alive. Among one thousand three hundred fourteen women who had either smoked at the time or never smoked, about twenty-four percent of the smokers had died, against about thirty-one percent of the women who had never smoked. Read at face value, smoking had protected them. The explanation, published in 1996, lay in their ages. Many of the never-smokers were older women from a generation in which fewer women had smoked, and older people are more likely to die in any twenty years. Compared age group by age group, the smokers' death rates were generally as high as the never-smokers' or higher.

Age here is a confounder. A confounder is a third factor that distorts the link between an exposure and an outcome because it is tied to both. Three conditions define it. First, it is associated with the exposure: in Whickham, age was linked to whether a woman smoked. Second, it affects the outcome on its own, apart from the exposure: age raises the risk of death whatever a person's habits. Third, it is not a step on the path from exposure to outcome. Age is not something smoking produces. When all three hold, a crude comparison mixes the effect of the exposure with the effect of the confounder, and the mixture can exaggerate an effect, hide it or, as in Whickham, reverse it.

Here is the worked case, a made-up cohort in the spirit of Whickham, handled in five steps.

Step one, the crude comparison. A town follows five hundred smokers and seven hundred never-smokers for twenty years. Ninety-two smokers die, which is about eighteen percent. Two hundred fifteen never-smokers die, about thirty-one percent. Smoking looks protective.

Step two, check the confounder. Of the five hundred smokers, four hundred were younger and one hundred older at the start. Of the seven hundred never-smokers, three hundred were younger and four hundred older. The never-smokers are mostly old, so age is linked to the exposure, and age certainly affects death.

Step three, stratify, meaning analyze each level of the confounder separately. Among the younger people, thirty-two of four hundred smokers died, eight percent, against fifteen of three hundred never-smokers, five percent. Among the older people, sixty of one hundred smokers died, sixty percent, against two hundred of four hundred never-smokers, fifty percent. Within each age group, smokers die more often.

Step four, standardize, the method module three used for comparing death rates across countries. Apply both groups' age-specific risks to one shared population, here the town's combined seven hundred younger and five hundred older people. Smokers' risks give fifty-six deaths among the young and three hundred among the old, three hundred fifty-six in all, about thirty percent. Never-smokers' risks give thirty-five and two hundred fifty, two hundred eighty-five in all, about twenty-four percent. The age-adjusted risk ratio is about one point two five, a raised risk for smokers.

Step five, read the result. The crude numbers and the adjusted numbers answer different questions. The crude numbers describe who died in this town. The adjusted numbers compare smokers with never-smokers of the same age, which is the comparison a causal question needs.

Stratifying and standardizing are two of several tools. Others act at the design stage. Restriction limits a study to one level of the confounder, for example only women aged fifty to sixty. Matching picks comparison people who resemble each exposed person in age, sex or other factors. Randomization, assigning exposure by chance, balances confounders between groups, including ones nobody has thought of, which is why it is so powerful where it is possible. When many confounders must be handled at once, analysts use multivariable regression, a statistical model that estimates the exposure's effect while holding the other measured factors constant.

Here is a check. A study finds that people who drink alcohol have more lung cancer than people who do not. Could smoking be a confounder? Test it against the three conditions. Answer before going on.

Yes, on all three. Smoking is more common among drinkers, so it is associated with the exposure. Smoking causes lung cancer whether or not a person drinks, so it affects the outcome on its own. And smoking is not a step by which drinking would produce lung cancer; it is a separate habit that travels with it. Before reading the alcohol link as causal, the analyst must compare drinkers and non-drinkers who smoke the same amount.

Here is the usual mistake: believing that once a study has adjusted for confounders, whatever association remains must be causal. Adjustment can only handle what was measured, and measured well. A factor nobody recorded, such as general health consciousness, stays in the comparison. A factor recorded crudely, such as smoking as a simple yes or no when amount matters, is only partly removed, leaving what is called residual confounding. This is why a study that reports "adjusted for age, income and smoking" has narrowed the doubt, not ended it.

Confounding is the rival explanation most often raised against observational findings, and the most often underestimated. You can now test a third factor against the three conditions, use stratification and standardization to remove a confounder's effect, and explain why adjustment narrows but cannot close the gap between association and cause.

## Key ideas

- A confounder is a third factor associated with the exposure, affecting the outcome on its own, and not a step on the path between them.
- In the Whickham follow-up, smokers appeared to die less often than never-smokers only because the never-smokers were older.
- In the made-up cohort, crude death risks of about eighteen versus thirty-one percent became about thirty versus twenty-four percent after age standardization, a risk ratio of about one point two five.
- Confounding can be handled by design, through restriction, matching or randomization, or by analysis, through stratification, standardization or multivariable regression.
- Adjustment removes only confounders that were measured, and measured well, so residual confounding can remain after any adjustment.

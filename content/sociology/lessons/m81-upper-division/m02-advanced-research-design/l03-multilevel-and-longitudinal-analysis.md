# Multilevel and Longitudinal Analysis

Imagine two students with the same test scores, the same family income, and the same ambitions. One attends a school where most classmates plan to go to college. The other attends a school where almost no one does. Five years later, their paths may differ. Was that because of who they were, or because of where they were? That question sits at the center of this lesson.

Last time we looked at natural experiments, which borrow chance events to approximate random assignment. Today we turn to a different problem. Social life is layered, and it unfolds over time. Good design has to respect both facts.

Start with layers. Data are nested when individuals sit inside larger groups, such as pupils inside classrooms, classrooms inside schools, and residents inside neighborhoods. People in the same group tend to resemble one another. They share teachers, rules, prices, and peers. Statisticians call this clustering. Ignoring it is risky, because the analysis treats every person as fully independent. That makes results look more precise than they really are, and ordinary effects can appear significant by accident.

Multilevel modeling, also called hierarchical modeling, answers this problem directly. It estimates effects at the individual level and at the group level in the same analysis. It also asks how much of the total variation lies between groups rather than within them. A common first step is a model with no predictors at all. It simply splits the variation in an outcome into those two parts. The share that lies between groups is called the intraclass correlation, and it tells you whether context matters enough to model.

Now the worked example. Suppose we study adolescent reading scores across two hundred schools. At the individual level, we include family income. At the school level, we include the average income of all students in the school. Both can matter. A poor student may do worse than a wealthy one anywhere. Yet the school's overall composition may add its own push, perhaps through resources, expectations, or peer norms. Multilevel models can separate these contributions, and they can test whether the income gap itself is larger in some schools than others.

That last idea is a cross-level interaction. It means a group feature changes how an individual feature works. Perhaps tracking students into ability groups widens the income gap in some schools but not in others. This is a richer claim than saying schools matter. It shows context shaping the very relationships we study. It also echoes an old sociological concern, that structure is not merely background but acts on people differently depending on their position.

Caution is needed, though. Finding a school effect does not prove that the school caused it. Families choose where to live, and students are sorted into schools by forces we may not measure. Scholars of neighborhood effects have argued about exactly this problem, and the evidence is contested. Multilevel models describe layered patterns well. They do not by themselves solve selection. That is why researchers pair them with strong designs, like those from the previous lesson.

Next, time. Cross-sectional data capture one moment, and they cannot show change. Longitudinal data follow the same people, or the same units, across repeated observations. Panel studies interview the same individuals again and again. Cohort studies follow people born or starting something in the same period. These designs let us see sequence, so we can ask whether unemployment came before depression, or the other way around.

Longitudinal data also allow a powerful move. With repeated measures on each person, we can compare a person with their own earlier self. Fixed effects models do this. They remove every stable trait of the individual, including traits we never measured, such as temperament or early family climate. Suppose we study how marriage relates to earnings. A fixed effects model asks what happens to the same person's earnings after marrying. It cannot rule out changes that happen at the same time, but it removes a major source of bias.

The two ideas combine naturally. Growth curve models treat repeated observations as nested within persons, and persons as nested within groups. We can then estimate each child's learning trajectory and ask which schools produce steeper growth. Longitudinal work faces its own problems, though. People drop out of panels, often for reasons tied to the outcome. Measures change over the years. And age, period, and cohort effects are tangled together, so separating them takes careful argument.

So multilevel and longitudinal designs let us see people in context and in motion. Yet numbers alone rarely explain why a school or a life course unfolds as it does. For that, researchers often turn to words, observation, and interpretation, which brings us to mixed methods and triangulation.

## Key ideas

- Nested data, such as students within schools, violate the assumption of independence, so ignoring clustering can make results look falsely precise.
- Multilevel models separate individual-level and group-level effects and can test whether context changes how individual traits matter.
- Finding a contextual effect does not prove causation, because selection into groups remains a serious and debated problem.
- Longitudinal data show temporal order and allow fixed effects models that compare people with their own earlier selves.
- Panel attrition, changing measures, and the entanglement of age, period, and cohort remain open challenges in longitudinal research.

# Influential Points, Extrapolation, and Lurking Variables

In 2004 the journal Nature published a short paper by Andrew Tatem and colleagues at the University of Oxford with a startling forecast. They fitted straight lines to the winning times in the Olympic one hundred meters over the twentieth century, one line for men and one for women. The women's times had been falling faster, so the lines crossed. At the 2156 Games, the lines predicted, the fastest woman would beat the fastest man, both running a little over eight seconds. Followed further, the same lines eventually reach zero seconds and then negative times. Nothing was wrong with the arithmetic. A correctly computed least-squares line can still mislead in three ways: one point can control it, it can be used where there are no data, and it can be read as cause. This lesson takes each in turn.

Start with single points. An outlier in regression is a point with a large residual, far above or below the line. A point has high leverage when its explanatory value lies far from the mean of the explanatory values, out at either end of the horizontal axis. A point is influential when removing it changes the slope or intercept substantially. Why should horizontal position matter so much? The least-squares line always passes through the point of the two means, so it behaves like a seesaw on that pivot. A point near the middle pushes close to the pivot and barely tilts it. A point far out along the axis has a long lever arm.

Here is a worked case with made-up data. A courier times five city delivery routes of two, three, four, five and six kilometers, taking twelve, sixteen, fifteen, nineteen and twenty-one minutes.

Step one: the base line. The least-squares slope is two point one minutes per kilometer, the intercept eight point two minutes, and the correlation about point nine five.

Step two: add an outlier in the middle. A four-kilometer route through roadworks takes thirty minutes. Its residual is about eleven minutes, by far the largest in the data. Yet the slope stays at two point one, because four kilometers is the mean route length. The whole line rises by about two minutes, and the correlation falls to about point four seven, but the rate per kilometer is untouched.

Step three: instead, add a high-leverage point. A fifteen-kilometer route, mostly on a highway, takes twenty minutes. Refit, and the slope collapses from two point one to about point four seven minutes per kilometer. One route out of six has changed the answer by a factor of four. That point is influential.

Step four: look at the highway route's own residual in the new fit. It is only about negative one and a half minutes, smaller than the residuals of three of the city routes. The point dragged the line so close to itself that its residual looks ordinary.

That is the usual mistake: hunting for trouble only among large residuals. Influential points often have small residuals, precisely because they pull the line toward themselves. Look instead at points that stand apart horizontally, and refit with and without them. Do not simply delete an awkward point. Report both fits and find out why it differs. Here the highway route is a different kind of trip and deserves its own model.

The highway route also exposes the second danger. Extrapolation means using a line to predict outside the range of explanatory values it was fitted on. The city line, built on two to six kilometers, predicts that fifteen kilometers will take about forty minutes; the actual trip took twenty. A fitted line describes the relationship only where data exist, and beyond that range the relationship can bend or break. Sprint times cannot fall forever, and a century of steady decline says nothing reliable about the year 2156.

The third danger is cause. In 2012 the physician Franz Messerli reported in the New England Journal of Medicine that, across twenty-three countries, chocolate eaten per person and Nobel laureates per ten million people had a correlation of about point seven nine. Does chocolate make Nobel laureates? A lurking variable is one not included in the analysis that affects both variables, and so can create or hide an association. National wealth is an obvious candidate here: richer countries buy more chocolate and spend more on universities and research. This is the confounding of the first module's hormone therapy story, seen in a scatterplot. A strong correlation in observational data cannot by itself show cause; a randomized experiment is what best supports a causal claim.

Your turn. Go back to the five city routes and add, instead, a fifteen-kilometer route that took about forty minutes, right where the city line predicts. Does this point have high leverage? Is it influential? Answer before going on.

It has high leverage, because fifteen kilometers is far from the mean route length. But it is not influential: it sits on the existing line, so the slope stays at two point one. It does change one number. The correlation rises from about point nine five to about point nine nine, because a far point that agrees with the trend makes the pattern look tighter. A correlation can be inflated by one well-placed point as easily as wrecked by one badly placed point.

You can now spot outliers, high-leverage points and influential points, explain why extrapolation is unsafe, and name lurking variables behind a strong association.

## Key ideas

- An outlier has a large residual, a high-leverage point has an extreme explanatory value, and an influential point changes the fitted line noticeably when removed.
- Adding one made-up fifteen-kilometer route to five city routes cut the slope from two point one to about point four seven minutes per kilometer, while its own residual stayed small.
- Influential points often have small residuals because they pull the line toward themselves, so refit with and without them rather than deleting them.
- Extrapolation beyond the observed explanatory values is unreliable, as Tatem's 2004 forecast of a women's sprint win at the 2156 Olympics illustrates.
- A lurking variable can produce a strong correlation, such as national wealth behind chocolate consumption and Nobel prizes, so observational associations do not show cause.

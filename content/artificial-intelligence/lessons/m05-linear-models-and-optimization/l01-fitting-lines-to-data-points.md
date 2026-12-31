# Fitting Lines to Data Points

Since the 1970s the United States National Weather Service has passed its computer forecasts through a step called model output statistics, described by Harry Glahn and Dale Lowry in 1972. A simulation of the atmosphere produces raw predictions, and equations fitted to years of past records correct them for each place: if the simulation runs warm in one valley, the equation learns by how much. Those equations are linear regressions, the oldest and simplest predictive models in this course. What exactly does a linear model assume, and what makes one line the best?

A linear model predicts an output by multiplying each input feature by a number called its weight, adding the results, and adding one more number called the bias. With a single input the prediction is a straight line. The weight is its slope, saying how much the prediction rises for each unit of input, and the bias shifts the whole line up or down. With several inputs the idea is the same, a weighted sum plus a bias, and the weights and bias together are called the model's parameters. Linear regression is supervised learning, in the sense of the previous module, with this family of functions and labels that are quantities.

To pick parameters we need a score. For each training example, the residual is the label minus the prediction: positive when the line runs below the point, negative when it runs above. Residuals of opposite sign would cancel if simply added, so the standard score squares each residual and adds the squares, giving the sum of squared residuals. The best line, in the sense called least squares, is the one with the smallest such sum. The next lesson examines that choice of score; for now, take it as given.

Here is the worked case, a made-up weather station in the spirit of the opening. On four days the simulation forecast highs of ten, fourteen, eighteen and twenty-two degrees Celsius. The highs actually observed were twelve, sixteen, nineteen and twenty-one degrees.

Step one: try trusting the forecast as it stands, a weight of one and a bias of zero. The residuals are two, two, one and minus one, and their squares add to ten.

Step two: try adding a degree to every forecast, a weight of one and a bias of one. The residuals become one, one, zero and minus two, and their squares add to six. Better.

Step three: try a weight of three quarters and a bias of five. The forecast of ten becomes twelve and a half, fourteen becomes fifteen and a half, eighteen becomes eighteen and a half, and twenty-two becomes twenty-one and a half. Every residual is a half, plus or minus, and the squares add to one.

Step four: no line does better. For a single input there is an exact formula for the least squares line, and for these four days it gives a weight of three quarters and a bias of five.

Step five: read the parameters. A weight below one means the simulation exaggerates. On cold days the truth is warmer than forecast, on hot days cooler, and the fitted line pulls each forecast toward the middle. That is the kind of correction model output statistics makes.

Now a check. Tomorrow the simulation forecasts sixteen degrees. What does the fitted line predict, and what would it predict for a forecast of thirty degrees? Answer before going on.

Three quarters of sixteen is twelve, plus five makes seventeen degrees. Three quarters of thirty is twenty-two and a half, plus five makes twenty-seven and a half. The first is safe, inside the range the line was fitted on. The second is an extrapolation, eight degrees beyond the hottest forecast in the data, and nothing in four days of records shows that the line keeps its shape out there.

Why use something so plain? First, it is cheap: there is an exact formula, and the next lessons show how to fit it without one. Second, it is easy to read, since each weight says how the prediction responds to its input. Third, linear does not mean straight in the raw input. The model must be linear in its parameters, but the features can be anything computed from the raw inputs, such as the square of a forecast or the day of the year, so linear regression can follow curves. Fourth, the weighted sum plus a bias is the very unit from which neural networks are built, as the module on neural networks shows.

The usual mistake is to read a large weight as a sign of an important input. A weight is measured per unit of its input, so its size depends on the units chosen. Had the forecasts been given in tenths of a degree, the inputs would have been a hundred, a hundred forty and so on, and the best weight would have been seventy-five thousandths, a tenth of its size, with exactly the same predictions. Inputs can be compared by their weights only after they are put on a common scale, a step that returns in the lesson on adjusting parameters.

You can now state the linear model, compute residuals and the sum of their squares, check that one line beats another, and read a weight and a bias for what they say about the data.

## Key ideas

- A linear model predicts with a weighted sum of input features plus a bias, which for one input is a straight line with the weight as its slope.
- A residual is the label minus the prediction, and the least squares line minimizes the sum of squared residuals.
- For forecasts of ten, fourteen, eighteen and twenty-two degrees against observed highs of twelve, sixteen, nineteen and twenty-one, the least squares line has weight three quarters and bias five, with squared residuals summing to one.
- Linear models must be linear in their parameters, not in the raw inputs, so features such as squares let them follow curves.
- The size of a weight depends on the units of its input, so weights cannot be compared until inputs share a scale.

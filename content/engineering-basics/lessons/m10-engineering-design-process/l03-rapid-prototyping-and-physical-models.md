# Rapid Prototyping and Physical Models

In a hydraulics laboratory, a model of a dam spillway built at one twenty-fifth of full size is tested with water flowing down it at one fifth of the speed the real flood will reach. That is not an error. It is the speed that makes the model tell the truth. Why should a model twenty-five times smaller run only five times slower?

A prototype is any early, physical version of a design built to answer a question before the real thing is committed. Some prototypes answer whether a part fits or a handle feels right, and a quick foam block or a printed plastic part does that in a day. Others answer how a system behaves, and those are often scale models. The rule that governs every prototype is the same: decide the one question it must answer, and build only what that question needs. A prototype that tries to answer everything takes as long as the product and teaches less.

Scale models need special care, because physics does not shrink evenly. In the early 1870s, William Froude built a long towing tank at Torquay, in England, and showed that small ship models could predict the wave resistance of full-size hulls if they were towed at the right speed. The right speed is the one that keeps the balance between the water's inertia and gravity the same in model and full size. That balance is captured by a ratio now called the Froude number, the speed divided by the square root of gravity times a length. Gravity is the same in the laboratory as at the dam, so keeping the Froude number equal means speed must scale with the square root of length.

Here is the worked case, a made-up spillway that must pass a design flood of six hundred twenty-five cubic meters per second, tested in a model at a scale of one to twenty-five.

Step one, the velocity scale. The square root of twenty-five is five, so every velocity in the model is one fifth of the real one. Water expected to rush down the chute at fifteen meters per second should move at three meters per second in the model.

Step two, the flow scale. Flow is velocity times area. Area scales with length squared, six hundred twenty-five, and velocity with the square root of length, five. Together, flow scales with length to the power two and a half, which for twenty-five is three thousand one hundred twenty-five. Six hundred twenty-five cubic meters per second divided by three thousand one hundred twenty-five gives two tenths of a cubic meter per second, or two hundred liters per second. That tells the laboratory how big a pump it needs.

Step three, the time scale. Time is length divided by velocity, so it scales with the square root of length too. An hour of flood at full size passes in twelve minutes in the model, which makes a long flood practical to study in an afternoon.

Step four, what the model can and cannot show. It shows where the water jumps, where it overtops the walls, and where it scours the riverbed downstream. It does not scale viscosity or surface tension, so the model must stay large enough that the water depths are several centimeters at least, or sticky, small-scale effects distort the flow. It cannot test strength at all. Weight grows with the cube of size while the area of a cross section grows only with the square, so a small model is relatively much stronger than the real structure. Printed plastic parts are also weaker across their layers than along them. Real spillways are designed by qualified dam engineers against the governing dam safety rules, and models support that work without replacing it.

Here is the usual mistake. People shrink everything by the same factor, running the model at one twenty-fifth of the real speed, or scaling flow by area alone. Flow scaled by area alone would be one cubic meter per second, five times too much, and the water would leap past features it should strike. A wrong scaling law produces a beautifully detailed model of the wrong flood.

Now a check. A smaller laboratory can only build the same spillway at one to fifty. What pump flow and what chute velocity should it use? Answer before going on. Fifty to the power two and a half is about seventeen thousand seven hundred, so the flow is about thirty-five liters per second. The square root of fifty is about seven point one, so fifteen meters per second becomes about two point one. The smaller model is cheaper to run but closer to the size where viscosity starts to distort results.

Prototypes also follow the design stages. A concept chosen in Conceptual Design and Solution Generation is first tested with crude models that answer whether it works at all, then with finer ones that answer how well. Each step ties back to a requirement, so a prototype result can be traced to what it was meant to prove. The dimensional reasoning here is the same habit taught in Detecting Errors Through Dimensional Analysis.

You can now set a single question for a prototype, scale a water model by the Froude rule, and name what a small model cannot reveal.

## Key ideas
- A prototype should be built to answer one stated question, using only what that question needs.
- Water models keep the Froude number equal, so velocity and time scale with the square root of length.
- Flow in a Froude model scales with length to the power two and a half, so a one to twenty-five model needs about one in three thousand of the real flow.
- Scale models do not reproduce viscosity, surface tension or strength, so they must stay large enough and cannot prove a structure is strong.
- Scaling every quantity by the same factor gives a detailed model of the wrong behavior.

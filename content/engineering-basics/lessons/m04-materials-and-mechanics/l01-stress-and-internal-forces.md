# Stress and Internal Forces

Hang a load from a steel rod until it breaks, then repeat with a rod twice as long. The longer rod breaks at the same load. Now try a rod twice as thick. It holds about four times as much. Length makes no difference to the breaking load in tension, and thickness counts as the square. Why? Because what breaks a material is not the force on it but how concentrated that force is inside it, and that concentration is called stress.

Start with internal force. A rod carrying a load at its lower end is pulled down there and held up at its top. Imagine slicing it anywhere across its length. The lower piece is still in equilibrium, so the upper piece must be pulling up on it, through the cut, with a force equal to the load. That pull, passed through every cross-section of the rod, is the internal force. In this rod it is the same at every section, which is why length does not matter.

Stress is that internal force divided by the area of the cross-section it passes through. It is a force per area, measured in pascals, and for engineering materials usually in megapascals, where one megapascal is one newton per square millimeter. A rod twice as thick has four times the area, so the same load gives a quarter of the stress, and it can carry four times the load before reaching the stress at which the material fails. Materials fail at a characteristic stress, not at a characteristic force, which is why one table of strengths serves every size of part.

When the internal force acts straight through the cross-section, at right angles to it, the stress is called normal stress. Pulling gives tension and pushing gives compression. When the force acts along the face of the section, as in a bolt that two plates try to slide across, the stress is called shear stress. It is still a force divided by an area, but the area is the one the force tries to slide.

Here is the engineering consequence. The stress in a member is set by its smallest cross-section, because the same internal force passes through every section and the narrowest one concentrates it most. Holes, notches and threads are where parts fail.

Here is the worked case. A steel hanger rod twenty-four millimeters across carries a load of fifty kilonewtons. Its ends are threaded so that nuts can hold it. The rod is made of a common low-strength steel with a yield strength of about two hundred fifty megapascals, the stress at which it starts to stretch permanently.

Step one, find the internal force. Slice the rod anywhere between its ends. The piece below the cut carries the fifty-kilonewton load, so the internal force is fifty thousand newtons at every section.

Step two, find the stress in the plain part of the rod. Its area is pi times the radius squared, pi times twelve millimeters squared, about four hundred fifty-two square millimeters. Fifty thousand newtons over four hundred fifty-two square millimeters is about one hundred eleven megapascals.

Step three, find the stress at the threads. Cutting threads removes metal. Standard tables give the effective area through the threads of a rod this size as about three hundred fifty-three square millimeters. Fifty thousand over three hundred fifty-three is about one hundred forty-two megapascals.

Step four, compare with the material. Two hundred fifty divided by one hundred forty-two is about one point seven seven. Through the plain part, the same ratio would be about two point two six. The threads, not the rod, set the margin.

Step five, read the decision. A designer who checked only the plain rod would believe the margin was about twenty-eight percent larger than it really is, because the plain area is that much bigger than the threaded area. Real hanger rods are designed by a qualified engineer to the governing code, which sets the margin, but every such check begins with this division.

Here is the usual mistake. People divide by the area they can see, the full size of the part, instead of the smallest area the force must pass through. A plate with a bolt hole carries its force through the metal beside the hole. A threaded rod carries it through the core of the threads. Check every section where the area shrinks, and the smallest one governs.

A second confusion is between stress and force. A thicker rod carries more force but feels less stress for the same load. Stress is intensity, not total.

Now a check. To save money, someone proposes a rod twenty millimeters across for the same fifty-kilonewton load. Tables give its effective area through the threads as about two hundred forty-five square millimeters. What is the stress at the threads, and what is the margin against two hundred fifty megapascals? Answer before going on. Fifty thousand divided by two hundred forty-five is about two hundred four megapascals. Two hundred fifty divided by two hundred four is about one point two two. The rod has not yet yielded on paper, but the margin is thin, and a code-based design would almost certainly reject it or require a stronger steel. Saving four millimeters of diameter cut the margin by nearly a third.

You can now find the internal force by slicing a member, compute normal and shear stress as force over area, and identify the smallest section that governs a part's strength.

## Key ideas
- Slicing a member shows the internal force passed through each cross-section, which in a hanging rod equals the load at every section.
- Stress is internal force divided by cross-sectional area, measured in megapascals, where one megapascal is one newton per square millimeter.
- Normal stress acts at right angles to a section as tension or compression, and shear stress acts along the face of a section.
- Materials fail at a characteristic stress, so doubling a rod's diameter quadruples its area and the load it can carry, while its length does not matter.
- The smallest section governs, so fifty kilonewtons in a rod twenty-four millimeters across gives about one hundred eleven megapascals in the plain rod but about one hundred forty-two at the threads.

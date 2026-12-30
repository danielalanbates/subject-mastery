# Cross-Sectional Geometry and Inertia

Why is nearly every steel beam in a building shaped like a capital I, with most of its steel in a top and bottom flange and only a thin plate between them? The answer is geometry. Make a rectangular beam twice as wide and it becomes twice as strong in bending. Make it twice as deep instead, which takes the same extra material, and it becomes four times as strong and eight times as stiff. Where does that extra strength come from, and how far can an engineer push it?

Start with what bending does inside a beam. When a beam sags, its top edge shortens and its bottom edge lengthens. Somewhere between them is a layer that does neither, called the neutral axis, through the middle of a rectangle. Flat sections stay flat, so the strain grows in proportion to the distance from the neutral axis. By Hooke's law, from the lesson Hooke's Law and Elasticity, the stress grows in the same proportion: zero at the axis, largest at the top and bottom edges.

Now count what each bit of material contributes. A small patch of area far from the axis carries a large stress, so it supplies a large force. That force also acts through a long lever arm about the axis. Distance enters twice, once through the stress and once through the lever arm. So each patch's contribution to resisting the bending moment grows with its area times the square of its distance from the axis.

Adding those contributions over the whole cross-section gives the second moment of area, often called the area moment of inertia. It depends only on shape, and despite the name it has nothing to do with resistance to spinning. For a rectangle it is the width times the depth cubed, over twelve. The depth is cubed because a deeper section both has more area far out and puts it farther out.

Two results follow. Stiffness, how much a beam deflects under a given load, depends on the modulus times the second moment of area. Strength depends on the largest stress, which is found from the section modulus: the second moment of area divided by the distance to the outer edge. For a rectangle that is the width times the depth squared, over six. The bending stress at the edge is then simply the bending moment divided by the section modulus.

Here is the worked case. A made-up steel flat bar, ten millimeters thick and one hundred millimeters wide, spans two meters as a small lintel and carries two kilonewtons at its middle. Common structural steel yields at about two hundred fifty megapascals.

Step one, find the moment. From Bending Moments and Shear Forces, a central point load gives the load times the span over four: two times two over four, one kilonewton meter, which is a million newton millimeters.

Step two, stand the bar on its edge, so the depth is one hundred millimeters and the width ten. The section modulus is ten times one hundred squared, over six, about sixteen thousand seven hundred cubic millimeters.

Step three, find the stress. A million divided by about sixteen thousand seven hundred is sixty megapascals, under a quarter of the yield strength.

Step four, lay the same bar flat, so the depth is ten and the width one hundred. The section modulus is one hundred times ten squared, over six, about one thousand six hundred seventy cubic millimeters, a tenth as much. The stress is six hundred megapascals, more than twice the yield strength. Laid flat, the bar bends permanently.

Step five, compare stiffness. The second moment of area on edge is ten times one hundred cubed, over twelve. Flat it is one hundred times ten cubed, over twelve. The ratio is one hundred, so laid flat it would also sag a hundred times as much, as long as it stayed elastic.

This is the reasoning behind the steel I-beam. Most of its steel sits in two flanges at the top and bottom, as far from the neutral axis as the depth allows, where it works hardest. A thin web holds them apart and carries the shear, which needs much less material. Material near the axis contributes little to bending, so leaving it out saves weight at small cost.

Depth cannot grow forever. A very deep, thin section has a compressed top edge that tends to buckle sideways and twist the whole beam, and a thin web can crumple. That is why deep beams need bracing along their compression edge and why codes check stability as well as stress. Real members are sized by a qualified engineer to the governing code.

Here is the usual mistake. People judge bending strength by area or weight, as they would for a rod in tension. In tension that is right, because every bit of a rod carries the same stress. In bending it is wrong, because material near the axis barely works.

Now a check. A steel bar is twenty millimeters by sixty millimeters. How much stronger and how much stiffer is it with the sixty-millimeter side vertical rather than flat? Answer before going on. Strength follows width times depth squared: twenty times sixty squared against sixty times twenty squared, a ratio of three. Stiffness follows width times depth cubed: a ratio of nine.

You can now compute a rectangle's section modulus and second moment of area, turn a bending moment into a stress, and explain why deep sections and I-shapes carry so much for their weight.

## Key ideas
- In bending, strain and stress grow in proportion to distance from the neutral axis, so each bit of area contributes in proportion to the square of its distance.
- The second moment of area of a rectangle is width times depth cubed over twelve and governs stiffness, together with the modulus.
- Bending stress at the outer edge is the moment divided by the section modulus, which for a rectangle is width times depth squared over six.
- A ten by one hundred millimeter steel bar under a one kilonewton meter moment reaches sixty megapascals on edge but six hundred megapascals laid flat, beyond yield.
- I-beams put most of their material in flanges far from the axis and use a thin web for shear, while bracing guards deep sections against sideways buckling.

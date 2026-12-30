# Strain and Material Deformation

When engineers load-test a new bridge or an aircraft wing, they glue hundreds of small sensors to it called strain gauges, a technology dating from the late 1930s. Each is a thin zigzag of metal foil on a backing film. As the part beneath it stretches, the foil stretches too, and its electrical resistance rises in proportion. The gauge does not measure force, and it does not measure how far the part has moved. It measures something else, a pure number with no units at all. What is it, and why is it the quantity engineers trust most?

It is strain: the change in length of a piece of material divided by its original length. A bar one meter long that stretches by one millimeter has a strain of one thousandth. A bar two meters long that stretches by two millimeters has the same strain, one thousandth. Strain describes how hard the material itself is being worked, independent of the size of the part, and that is why it has no units. A length divided by a length is a pure number.

Strains in structures are small, so engineers usually quote them in millionths, called microstrain. A strain of one thousandth is one thousand microstrain. Stretching is tensile strain and is counted as positive. Shortening is compressive strain and is counted as negative.

There is a second kind of deformation. Push sideways on the top of a block while its bottom is held, and the block leans without getting longer or shorter. Its square corners become slanted. Shear strain measures that distortion as the sideways movement of the top divided by the height of the block. For small distortions, that ratio equals the change in the corner angle, in radians.

A third effect comes free. A bar that stretches also gets slightly thinner, and a bar squeezed short gets slightly fatter. For most metals, the sideways strain is roughly three tenths of the lengthwise strain, and of the opposite sign. This ratio is called Poisson's ratio, after the French mathematician Siméon Denis Poisson.

Here is the worked case, from an imagined load test on a small building.

Step one, a steel hanger in tension. Gauge marks are set two meters apart on the hanger. Under load, the distance between them grows by one millimeter. The strain is one millimeter divided by two thousand millimeters, five ten-thousandths, or five hundred microstrain.

Step two, a concrete column in compression. Marks three meters apart on a column move closer by nine tenths of a millimeter. The strain is nine tenths divided by three thousand, three ten-thousandths, which is minus three hundred microstrain because the column shortened.

Step three, compare. The hanger moved one millimeter and the column nine tenths of a millimeter, nearly the same, yet the hanger's material is strained about two thirds more than the column's. Strain, not movement, is what the material feels.

Step four, shear in a bridge bearing. Many bridge beams rest on pads of reinforced rubber that let the beam move as it expands and contracts. Suppose a pad is fifty millimeters thick and the beam above it shifts twenty millimeters sideways on a hot day. The pad's shear strain is twenty divided by fifty, four tenths. That is very large for steel or concrete but normal for rubber, which is chosen exactly because it tolerates large shear strains and springs back.

Step five, make a design decision. If the designer wants a lower shear strain for the same twenty millimeters of movement, the answer is a thicker pad. A pad one hundred millimeters thick gives twenty divided by one hundred, two tenths. Real bearing pads are sized by a qualified engineer to limits set in the governing bridge code.

Strain matters to engineers for two reasons. First, it is what instruments actually measure, so it is how a model is checked against the real structure. Second, as the next lesson shows, within a material's elastic range, strain leads straight to stress, and stress decides whether a part is safe.

Here is the usual mistake. People compare deformations in millimeters instead of strains. A long member can stretch many millimeters at a small strain, while a short one can be badly overstrained after moving very little. Always divide by the original length before judging. A related slip is mixing the ways strain is written. Five hundred microstrain is five ten-thousandths, which is five hundredths of one percent. Confusing a percent with a fraction is an error of a factor of one hundred.

Now a check. A steel bridge girder is forty meters long. During a load test, the gauges along its bottom flange read an average of six hundred microstrain in tension. How much has that flange lengthened? Answer before going on. Six hundred microstrain is six ten-thousandths. Forty meters is forty thousand millimeters, and six ten-thousandths of forty thousand is twenty-four millimeters. A strain far too small to see in any piece of the steel adds up to a lengthening of more than two centimeters over the whole girder.

You can now compute tensile, compressive and shear strain, express strain in microstrain, and explain why engineers compare strains rather than deformations.

## Key ideas
- Normal strain is a change in length divided by the original length, a pure number with no units, usually quoted in millionths called microstrain.
- Stretching gives positive tensile strain, shortening gives negative compressive strain, and a bar that stretches also thins by roughly three tenths of its lengthwise strain for most metals.
- Shear strain is the sideways movement of a block's top divided by its height, which for small distortions equals the change in its corner angle in radians.
- A hanger that stretches one millimeter over two meters has five hundred microstrain, while a column that shortens nine tenths of a millimeter over three meters has minus three hundred.
- A rubber bearing pad fifty millimeters thick shifted twenty millimeters has a shear strain of four tenths, and doubling its thickness halves that strain.

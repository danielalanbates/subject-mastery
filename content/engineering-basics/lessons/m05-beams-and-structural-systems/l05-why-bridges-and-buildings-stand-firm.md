# Why Bridges and Buildings Stand Firm

The bell tower of Pisa began to lean while it was still being built, in the twelfth century. Its marble was sound and its walls were not cracking under their own weight. The trouble was underneath: the ground on one side was softer than on the other, so that side sank more. The tower was closed to visitors in 1990, and it reopened in 2001 after engineers drew soil out from beneath the high side, letting it settle back toward vertical. A structure can be perfectly built and still fail at its last link. What are the links, and why is the last one so often the weakest?

Every load on a structure must travel along a continuous chain of members to the ground. That chain is called the load path. If any link is missing or too weak, the load has nowhere to go, and something moves until it finds a new path or the structure fails.

For gravity loads in a typical framed building, the path runs like this. The floor slab spans between beams and bends, as in Bending Moments and Shear Forces. The beams carry their load to girders, the girders to columns. Columns carry mostly axial compression, and each column collects the load of every floor above it, so the lowest stories carry the most. At the bottom the columns stand on foundations, and the foundations pass the load into the soil. A bridge follows the same logic: deck, girders or trusses, bearings, piers, foundations. In a suspension bridge the deck hangs from cables in tension, which pass their pull to towers in compression and to anchorages in the ground.

Sideways loads, wind and earthquake, need a path of their own. A frame of beams and columns with simple pinned joints is like four sticks pinned into a square: it carries vertical load but folds sideways at a touch. So every building has a lateral system as well. It may be diagonal bracing, which uses triangles as a truss does; stiff walls, called shear walls; or rigid joints that turn the frame into a moment frame. The floors act as horizontal diaphragms that collect wind from the walls and deliver it to that lateral system.

The last link is the soil, and it is by far the weakest material in the chain. Concrete in a column takes tens of megapascals. Ordinary soils safely take a few hundred kilopascals at most, and the presumptive values quoted in Order-of-Magnitude Estimation Techniques were roughly seventy to one hundred fifty kilopascals. A foundation's main job is not to be strong but to be wide, spreading the column's load until the soil can bear it without sinking too much.

Here is the worked case, an interior column in a made-up four-story building.

Step one, find the column's share of each floor. The columns stand on a grid five meters apart each way, so an interior column collects a tributary area of five by five, twenty-five square meters, per floor.

Step two, find the load per floor. Soil is usually checked against service loads, the actual expected loads without factors. Suppose the dead and live load together come to eight kilopascals. Twenty-five square meters times eight kilopascals is two hundred kilonewtons per floor.

Step three, accumulate down the building. Four floors give eight hundred kilonewtons at the base of the column, ignoring the column's own weight.

Step four, check the column. A concrete column four hundred millimeters square has an area of sixteen hundredths of a square meter. Eight hundred kilonewtons over that area is five megapascals, comfortably below concrete's typical twenty to forty.

Step five, size the footing. Suppose a site investigation shows the soil can safely take two hundred kilopascals. Eight hundred divided by two hundred is four square meters, a pad two meters on a side. The column presses at five megapascals and the soil at two tenths of one, so the footing has reduced the pressure twenty-five times.

Pisa shows the other half of the problem. The tower's foundation spread its weight, but onto ground that was softer on one side, so that side settled more. Engineers worry less about a whole building settling a little than about one footing settling more than its neighbor, called differential settlement, because that bends the frame and tilts what it carries.

Here is the usual mistake. People design the gravity path carefully and forget the sideways one, as if a structure that holds up its weight must be stable. A frame without bracing, shear walls or rigid joints can carry every vertical load and still rack over in a modest wind. Partly built frames are especially at risk, which is why steel erectors install temporary bracing before the permanent system is complete.

Now a check. Suppose the same column stood instead on a soft clay that can take only one hundred kilopascals. What footing would it need? Answer before going on. Eight hundred divided by one hundred is eight square meters, about two point eight meters on a side, twice the area. If neighboring footings rested on firmer ground, this one might settle differently, and the engineer would look at deeper foundations or a single mat under the whole building. Real foundations are designed by a qualified engineer from a site investigation and the governing code.

You can now trace a load path from slab to soil, name the lateral systems that keep a frame square, and size a simple footing from a column load and an allowable soil pressure.

## Key ideas
- Every load needs a continuous load path to the ground, from slab to beams, girders, columns, foundations and soil.
- Each column collects the load of every floor above it, so a column with twenty-five square meters per floor at eight kilopascals carries eight hundred kilonewtons after four floors.
- Lateral loads need their own path through bracing, shear walls or rigid frames, with floors acting as diaphragms.
- Soil is the weakest link, so footings spread load: eight hundred kilonewtons on soil allowing two hundred kilopascals needs four square meters, a pad two meters square.
- Uneven settlement between footings distorts a structure more than uniform settlement, which is how the tower at Pisa came to lean.

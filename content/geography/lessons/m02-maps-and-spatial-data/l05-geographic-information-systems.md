# Geographic Information Systems

In his 1969 book Design with Nature, the landscape architect Ian McHarg showed planners how to choose a route for a highway by laying transparent maps on top of one another over a light table. Each sheet shaded one reason not to build: steep slopes, flood-prone land, valuable farmland, historic sites. Where the stacked shading was darkest, the road would do the most harm. Where light shone through, it would do the least. McHarg was doing by hand what computers would soon do for the whole world. What exactly is that operation, and why does it need a computer?

A geographic information system is a computer system for storing, combining and analyzing data tied to locations on the Earth. Its first large example was the Canada Geographic Information System, developed in the 1960s under Roger Tomlinson to handle the national land inventory, too many maps to overlay by hand. The core idea is the one on McHarg's light table: each kind of information is kept as a separate layer, and every layer is tied to the same coordinates, so that layers can be stacked and compared point by point.

Layers come in two data models. The vector model stores features as geometry: points for things like wells, lines for roads and rivers, and polygons, closed shapes, for areas like parcels and lakes. Each feature has a row in an attribute table, with columns for its properties, such as a road's name and speed limit. The raster model divides the ground into a grid of equal cells and stores one value in each, such as elevation or rainfall. Vectors suit things with sharp edges. Rasters suit quantities that vary smoothly across space, like the satellite bands of the last lesson.

Before layers can be stacked, they must line up. Georeferencing ties each layer to a coordinate system and a map projection, the subjects of two earlier lessons in this module. Two layers in different projections will not match, so the system converts them to a common one.

Here is the worked case, with made-up numbers. A county wants a site for a new school. Its planners divide the study area into one hundred grid cells, each one hectare, and set three rules: within one kilometer of a main road, outside the flood zone, and on gentle ground with slopes under five percent.

Step one, a buffer. A buffer is the zone within a set distance of a feature. Drawing a one-kilometer buffer around the main roads marks forty-five of the hundred cells.

Step two, an overlay with the flood zone. The flood zone is a polygon layer. Removing every buffered cell that falls inside it leaves thirty cells. Fifteen were lost, a third of them, because roads tend to follow valleys and valleys flood.

Step three, a slope layer. From an elevation raster, the system computes the slope of each cell from the height differences with its neighbors. Keeping only cells under five percent leaves twelve.

Step four, an attribute query. The parcel layer's table records owner and size. Asking for publicly owned parcels of at least four hectares that touch the twelve cells leaves three candidate sites.

Step five, judgment. The system has not chosen the site. It has reduced one hundred possibilities to three, each meeting every rule, and has shown exactly why the others failed. The planners can now weigh the three on cost, travel time for students and the views of neighbors. They can also change a rule, say a two-kilometer buffer, and rerun the whole chain in seconds, which no stack of transparent sheets could do.

Here is the usual mistake. Trusting a result to be as precise as the screen makes it look. A screen lets you zoom until a line seems sharp to the centimeter, but a layer is only as accurate as its source. Under the old United States map accuracy standard, nine in ten tested points on a map at one to twenty-four thousand had to lie within one fiftieth of an inch of their true position. On the ground that is about twelve meters, or forty feet. A flood zone traced from such a map cannot decide whether a building twelve meters from its edge is safe. Combining layers can also stack their errors. Good practice reports the scale and date of every source, the same discipline a map legend demands.

Now a check. Would you store a county's elevation as a raster or as vectors, and its property parcels as a raster or as vectors? Answer before going on.

Elevation varies continuously, so it suits a raster, one height per cell, from which slope can be computed. Parcels have sharp legal boundaries and owners, so they suit vector polygons with attribute tables. Most real analyses, like the school case, combine both.

The Public Health course returns to these tools in its upper-division lesson Geographic Information Systems in Equity Mapping. In this course they reappear wherever a problem has layers.

You can now describe what a geographic information system stores, distinguish vector from raster data, follow a buffer, an overlay and a query through a siting problem, and judge a result by the accuracy of its sources.

## Key ideas

- A geographic information system stores data in layers tied to the same coordinates, so they can be stacked and analyzed together, as McHarg did by hand with transparent maps in 1969.
- The vector model stores points, lines and polygons with attribute tables, while the raster model stores one value per grid cell for quantities like elevation.
- Buffers, overlays and attribute queries let planners narrow a siting problem, as in the made-up county where one hundred cells shrink to three candidate sites.
- Such a system sorts options against stated rules and shows why others fail, but the final choice remains a human judgment.
- A layer is only as accurate as its source, so a flood line traced from a one to twenty-four thousand map is uncertain by about twelve meters on the ground.

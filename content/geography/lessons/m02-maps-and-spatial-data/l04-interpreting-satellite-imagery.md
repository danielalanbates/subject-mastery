# Interpreting Satellite Imagery

On 23 July 1972 the United States launched a satellite called the Earth Resources Technology Satellite, soon renamed Landsat 1. It was the first civilian satellite built mainly to watch the land, rather than the weather. Its successors have imaged the whole planet ever since, and since 2008 the full archive has been free to anyone. A forester can now compare a valley with how it looked fifty years ago. But a satellite records no forests, crops or cities. It records numbers. How do numbers become knowledge about the ground?

Remote sensing is the measurement of the Earth's surface from a distance, by recording electromagnetic energy that the surface reflects or gives off. Sunlight is a mix of wavelengths. The eye sees only the visible part, from violet to red. Just beyond red lies the near-infrared, invisible to us but easy for a sensor to measure. Farther out lies thermal infrared, the heat that every surface radiates.

The key fact is that different surfaces reflect different wavelengths in different proportions. That pattern is a surface's spectral signature. Clear water absorbs nearly all near-infrared and looks almost black there. Bare soil reflects a moderate, fairly even share across the bands. Healthy green leaves do something striking: the chlorophyll in them absorbs most red light, to power photosynthesis, while the spongy inner tissue of the leaf reflects near-infrared strongly. A living leaf is dark in red and bright in near-infrared.

A sensor divides the light into bands, ranges of wavelength, and records the brightness of each small square of ground, called a pixel, in each band. An image is therefore a stack of grids of numbers. Its quality is described by four kinds of resolution. Spatial resolution is the size of a pixel on the ground: thirty meters for most Landsat bands, so one pixel covers nine hundred square meters, and a hectare is about eleven pixels. Spectral resolution is how many bands there are and how narrow. Temporal resolution is how often the same place is imaged: every sixteen days for one Landsat satellite. Radiometric resolution is how finely brightness is measured.

Here is the worked case: turning two bands into a measure of plant health. The normalized difference vegetation index, usually called the vegetation index, takes the near-infrared reflectance minus the red reflectance and divides by their sum. It runs from minus one to plus one. Consider four pixels, with reflectance given as the fraction of light returned.

Step one, a pixel of dense forest reflects half the near-infrared and only five hundredths of the red. The difference is forty-five hundredths and the sum is fifty-five hundredths. The index is about point eight two, the mark of thick, healthy leaves.

Step two, a pixel of drought-stressed wheat reflects three tenths of the near-infrared and one tenth of the red. Stressed leaves hold less chlorophyll and less water in their tissue, so red rises and near-infrared falls. The index is two tenths over four tenths, exactly one half.

Step three, a pixel of bare plowed soil reflects a quarter of the near-infrared and a fifth of the red. The index is five hundredths over forty-five hundredths, about point one one, close to zero.

Step four, a pixel of open water reflects two hundredths of the near-infrared and four hundredths of the red. The difference is negative, and the index is about minus point three three. Negative values usually mean water, snow or cloud.

Step five, compare dates. The same wheat field imaged a month earlier at point seven and now at point five has lost vigor, and a farm agency can see that across a whole region before any harvest is weighed. The index is a single number per pixel, and mapped over thousands of fields it shows where drought is biting.

Sensors that use sunlight are passive, and they are blind at night and under cloud. Active sensors send out their own energy and time its return. Radar uses microwaves, which pass through cloud, so it can map floods during the storm that causes them. Lidar uses laser pulses to measure height precisely, even the ground beneath a forest canopy.

Here is the usual mistake. Reading a false-color image as if its colors meant what they mean in a photograph. Because the eye cannot see near-infrared, a common display assigns the near-infrared band to the color red on the screen. In that standard false-color image, healthy vegetation shows up bright red, cities look blue-gray and water looks black. Red there means plants, not heat or fire. Every satellite image comes with a choice of which band goes to which screen color, and reading it begins with finding out that choice, just as reading a map begins with its legend.

Now a check. A pixel reflects forty hundredths of the near-infrared and eight hundredths of the red. Compute its vegetation index and say what is probably on the ground. Answer before going on.

The difference is thirty-two hundredths and the sum is forty-eight hundredths, so the index is two thirds, about point six seven. That is well above bare soil and below dense forest: most likely a growing crop or grassland in good condition.

You can now explain how a sensor turns reflected light into a grid of numbers, describe four kinds of resolution, compute a vegetation index from two bands, and read a false-color image without being fooled by its colors.

## Key ideas

- Remote sensing measures the energy a surface reflects or emits, and each kind of surface has its own spectral signature across wavelengths.
- Healthy leaves absorb red light for photosynthesis and strongly reflect near-infrared, which makes vegetation easy to detect from space.
- Spatial, spectral, temporal and radiometric resolution describe pixel size, number of bands, revisit time and brightness precision, such as Landsat's thirty-meter pixels and sixteen-day revisit.
- The vegetation index is near-infrared minus red over their sum, about point eight two for dense forest, one half for stressed wheat and negative for water.
- In a standard false-color image the near-infrared band is shown as red, so bright red means healthy plants, not heat.

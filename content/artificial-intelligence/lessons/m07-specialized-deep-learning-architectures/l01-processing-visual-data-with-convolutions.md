# Processing Visual Data with Convolutions

A small grayscale photograph two hundred pixels on a side holds forty thousand brightness values. A fully connected layer of one thousand units reading them needs one weight for every pairing of pixel and unit: forty million weights. Worse, a unit that learns to spot an eye in the top left corner knows nothing about an eye in the bottom right. The lesson on layers promised that specialized architectures would address this cost. How can a layer find a pattern anywhere in an image with only a handful of weights?

The answer starts from two facts about pictures. First, the pixels that matter for a small feature, an edge, a corner, a patch of fur, lie close together. Second, a pattern means the same thing wherever it appears, the assumption that the module on machine learning credited to image networks. Biology had hinted at the same design. In 1959 David Hubel and Torsten Wiesel reported that single cells in a cat's visual cortex respond to an edge at a particular angle within one small region of the visual field, with neighbouring cells covering neighbouring regions.

A convolutional layer builds both facts into its structure. It uses a filter, also called a kernel: a small grid of weights, often three pixels by three. The filter is laid over one patch of the image, each weight is multiplied by the pixel beneath it, and the products are added to give one number. Then the filter slides one pixel along and repeats, until it has visited every position. The grid of results is called a feature map. It records how strongly the filter's pattern appears at each place.

Here is the worked case, a tiny image three pixels tall and six wide. In every row the first three pixels have brightness zero and the last three have brightness nine, so the image is dark on the left and bright on the right, with a vertical edge down the middle. The filter is three by three, with minus one in every cell of its left column, zero in the middle column, and plus one in the right column.

Step one: place the filter over the first three columns. Every pixel there is zero, so the result is zero.

Step two: slide one column right, to columns two to four. In each row the filter subtracts the left pixel, zero, and adds the right pixel, nine, giving nine per row. Three rows give twenty-seven.

Step three: slide again, to columns three to five. Each row again gives nine minus zero, and the result is twenty-seven.

Step four: slide to the last three columns, which are all bright. Each row gives nine minus nine, and the result is zero.

Step five: read the feature map: zero, twenty-seven, twenty-seven, zero. The large values sit exactly where the edge is. There are four positions because six minus three plus one is four.

The filter asked the same question at every position, whether the right side is brighter than the left just here, using the same nine weights. That reuse is called weight sharing, and it is where the saving comes from. A layer of thirty-two such filters on a grayscale image needs thirty-two times nine weights plus thirty-two biases, three hundred twenty parameters, whatever the size of the image. Weight sharing also gives the property the opening asked for. Shift the edge two columns right and the same values appear in the feature map two positions later.

Now a check. Flip the image, so that it is bright on the left and dark on the right, and run the same filter. What feature map comes out? Answer before going on.

Zero, minus twenty-seven, minus twenty-seven, zero. The filter responds to the opposite edge with the opposite sign. If a rectifier follows, as it usually does, those negative values become zero, so a network that needs both kinds of edge learns a second filter.

In a real network nobody chooses a filter's numbers. They start random and are learned by backpropagation, as in the ZIP code reader of 1989 from the module on machine learning, an early network of this kind. Trained first layers typically end up with edge detectors much like this one. A color image has three numbers per pixel, so each first-layer filter holds three by three by three weights. Later layers read the stack of feature maps below them, combining edges into corners and textures, and those into parts of objects. Each layer also widens what a unit can see: a unit in a second three-by-three layer depends on a five-by-five patch of the original image. Many designs add pooling, which shrinks a feature map by keeping, for example, the largest value in each two-by-two block.

The usual mistake is to think that convolution makes a network recognize an object however it appears. It handles shifts by design, because the same filter is applied at every position. It does nothing built in for rotation or size. A filter for vertical edges does not fire on horizontal ones, and a cat twice as large spreads its features over different positions. Networks cope with rotated and resized objects only by learning extra filters from varied examples, which is why training images are often deliberately flipped, cropped and rescaled.

You can now compute a feature map by hand, explain why weight sharing cuts parameters from millions to hundreds, and say which changes in an image a convolutional layer handles by design and which it must learn.

## Key ideas

- A convolutional layer slides a small grid of weights, the filter, across an image and records the weighted sum at every position as a feature map.
- A filter with a left column of minus ones and a right column of plus ones turned an image of zeros then nines into the feature map zero, twenty-seven, twenty-seven, zero, marking the edge.
- Because one filter's weights are reused everywhere, thirty-two three-by-three filters need three hundred twenty parameters, against forty million weights for a fully connected layer of a thousand units on forty thousand pixels.
- Shifting a pattern shifts its response in the feature map by the same amount, but rotation and change of size are handled only by what the network learns.
- Stacked convolutional layers combine simple features into complex ones and widen the patch each unit sees.

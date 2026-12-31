# Modern Computer Vision Applications

Thirty images, each five hundred twelve pixels square, made up the main training set of a network described in 2015 by Olaf Ronneberger, Philipp Fischer and Thomas Brox at the University of Freiburg. The task was to outline cells and their boundaries in electron microscope images, and the network beat the best earlier method. Thirty is fewer than it sounds. The network had to give an answer for every pixel, so each image supplied more than a quarter of a million labelled examples, and the authors multiplied them further by bending and stretching the images. Their design, called U-Net, became one of the most used in medical imaging. What changes when a vision network must say not only what is in a picture but exactly where?

The convolutional networks of the first lesson in this module answer one question per image: which category does it show? That is classification. Most practical tasks ask for more, and each kind of answer needs its own output and its own test of being right.

Object detection asks for a list: every object of interest, each with a label, a confidence score and a bounding box, the smallest upright rectangle around it, given by four numbers. Two families of detectors grew up in the 2010s. Two-stage detectors first propose many candidate regions likely to hold something, then classify and adjust each. One-stage detectors predict boxes directly from a grid of positions across the image in a single pass, which is fast enough for live video.

Segmentation asks for a label at every pixel. Semantic segmentation gives each pixel a category, road, sky, person, without separating one person from another. Instance segmentation also says which object each pixel belongs to, so three parked cars become three separate outlines. Segmentation networks face a tension. To recognize what something is, a network shrinks its feature maps layer by layer, collecting wider context but blurring position. To outline it, the answer must be as detailed as the input. U-Net's solution was to follow the shrinking path with an expanding one that rebuilds full resolution, and to copy fine detail across from each shrinking stage to the matching expanding stage.

How is a detection judged? The standard measure is intersection over union: the area where the predicted box and the true box overlap, divided by the area that either one covers. A common rule counts a detection as correct when this is at least one half, and stricter tests average over thresholds up to ninety-five hundredths.

Here is the worked case, with made-up boxes. The true box around a pedestrian is ten pixels by ten, an area of one hundred.

Step one: a predicted box of the same size sits two pixels to the right. The overlap is eight pixels wide and ten tall, an area of eighty.

Step two: the union is both areas added, minus the overlap counted twice: one hundred plus one hundred minus eighty, which is one hundred twenty.

Step three: eighty divided by one hundred twenty is two thirds. That clears one half, so the detection counts.

Step four: intersection over union also cleans up duplicates. Detectors often fire several boxes on one object. If two boxes overlap by more than a set amount, a step called non-maximum suppression keeps the one with the higher confidence and drops the other.

Now a check. Another predicted box of the same size sits two pixels right and two pixels down from the true box. It looks almost as good. Does it count as correct under the one-half rule? Answer before going on.

It does not. The overlap is eight by eight, sixty-four. The union is two hundred minus sixty-four, one hundred thirty-six. Sixty-four divided by one hundred thirty-six is about forty-seven hundredths, just short of one half. Small errors in two directions compound, which is why the measure is strict for small objects.

As of the mid-2020s the field has moved in three directions. First, transformers from the previous lesson now handle images too: since 2020, vision transformers have cut an image into patches, often sixteen pixels square, and treated each patch as a token. Convolutional and transformer designs are both in wide use, often combined. Second, models are pretrained on very large collections of images paired with captions, so they can find or outline objects named in plain words, not only those in a fixed list of categories. Third, some segmentation models outline whatever object a user points to, including kinds they were never trained on by name. Applications include tracing tumors and organs in scans, counting crops and wildlife from the air, inspecting products on factory lines and warning drivers of hazards.

The usual mistake is to read a detector's confidence score as the probability that it is right. The score is a number the network was trained to make large for correct answers, and nothing forces it to match real frequencies. A widely cited 2017 study found that modern deep image classifiers tend to be overconfident: answers given with ninety percent confidence are right less often than that. Matching scores to real frequencies takes a separate step, called calibration, checked on held-out data. The module on evaluation returns to how such systems fail in the field.

You can now name what classification, detection and segmentation each output, compute intersection over union for two boxes, explain how a segmentation network restores detail, and say why a confidence score is not a probability.

## Key ideas

- Classification gives one label per image, detection gives a label, confidence and bounding box for each object, and segmentation gives a label for every pixel.
- Intersection over union divides the overlap of predicted and true boxes by their combined area, and a common rule counts a detection when it reaches one half.
- Two ten-by-ten boxes offset two pixels sideways score two thirds, but offset two pixels in both directions score about forty-seven hundredths and fail.
- Segmentation networks shrink feature maps to gather context, then expand them again, copying fine detail across so outlines stay sharp.
- A detector's confidence score is not a calibrated probability, and modern networks are often overconfident until calibrated on held-out data.

# Images, Sound and Compression

In 1957 Russell Kirsch, a computer scientist at the United States National Bureau of Standards, scanned a photograph of his infant son into a computer. The image was one hundred seventy-six dots on a side, and each dot was only black or white. It is often called the first digital image scanned into a computer. A phone camera of the 2020s takes pictures with millions of dots, each in full color. How does a picture, or a sound, become numbers, how many numbers does it take, and how can we store fewer?

Pictures first. A digital image is a grid of pixels, short for picture elements, each a small square of a single color. Two choices set the quality. Resolution is the number of pixels, which decides how much detail the grid can show. Color depth is the number of bits per pixel, which decides how many colors each pixel can take. Kirsch's image used one bit per pixel. Most color images today use twenty-four: eight bits each for red, green and blue light, two hundred fifty-six levels of each, mixed to make about sixteen point eight million colors.

Sound works the same way along time instead of across space. A microphone turns sound into a voltage that rises and falls smoothly. To store it, a computer measures that voltage many times a second, each measurement called a sample, and rounds each one to a fixed number of bits. The sampling rate is the number of samples per second, and the bit depth is the number of bits per sample. The sampling rate must be more than twice the highest frequency you want to keep, for reasons Electronics treats in detail. Telephone networks have long carried voice as eight thousand samples a second at eight bits each. That is enough for speech, which stays understandable when only frequencies below about four thousand hertz survive, but far too few for the shimmer of cymbals.

Here is the worked case: how big are these files before any compression?

Step one: Kirsch's image. One hundred seventy-six times one hundred seventy-six is thirty thousand nine hundred seventy-six pixels at one bit each, which is about three thousand nine hundred bytes.

Step two: a phone photo four thousand pixels wide and three thousand high. That is twelve million pixels, or twelve megapixels, at twenty-four bits each, which makes two hundred eighty-eight million bits, or thirty-six million bytes. That is more than nine thousand times the size of Kirsch's image.

Step three: one minute of telephone voice. Eight thousand samples times eight bits times sixty seconds is three million eight hundred forty thousand bits, or four hundred eighty thousand bytes.

The rule is the same in every case: size is the number of measurements times the bits per measurement. Double the resolution in both directions and the image takes four times the space. Raise the sampling rate and the file grows in proportion. Quality is bought with bits.

Compression stores the same content in fewer bits. Lossless compression lets you rebuild the original exactly, bit for bit. It works by finding redundancy, things said more than once. The simplest method is run-length encoding: instead of storing every pixel, store how many identical pixels come in a row and their color. A row of twenty pixels, twelve white, three black and five white, becomes three pairs, six numbers instead of twenty.

Your turn. A row of twenty pixels alternates black, white, black, white all the way across. What does run-length encoding do to it? Answer before going on.

It makes it bigger. Every run has length one, so the row becomes twenty pairs, forty numbers. This is not a flaw of one method. No lossless method can shrink every file, because there are fewer short files than long ones, so some inputs must stay the same size or grow. Lossless methods win on data with patterns, such as text, drawings and screenshots. The portable network graphics format for images and zip archives for files are both lossless.

Lossy compression throws information away for good, choosing what people are least likely to notice. Our eyes see fine changes in brightness better than fine changes in color, so the format from the Joint Photographic Experts Group, known as JPEG, keeps color at lower detail than brightness and rounds off the finest patterns. A good-quality photo often shrinks to about a tenth of its raw size with little visible change. For sound, formats such as MP3 drop quiet sounds that a louder sound at a nearby frequency would hide from the ear. Push either method too far and flaws appear: blocky squares in a photo, a swirling, watery sound in music.

The usual mistake is to think that compressing a file again, or saving it again in a lossy format, is harmless. Zipping an already compressed file gains almost nothing, because the redundancy is already gone. Saving a JPEG over and over at reduced quality loses a little more each time, and a lost detail never comes back. Keep an original in a lossless form and make lossy copies from it.

You can now compute the raw size of an image or a recording, explain how resolution, color depth and sampling rate trade quality for size, and choose between lossless and lossy compression.

## Key ideas

- A digital image is a grid of pixels, and its raw size is the number of pixels times the bits of color depth per pixel.
- Sound is stored as samples of a voltage taken many times a second, and its raw size is samples per second times bits per sample times seconds.
- A twelve-megapixel photo at twenty-four bits per pixel takes thirty-six million bytes before compression.
- Lossless compression, such as run-length encoding, rebuilds the original exactly by removing redundancy, but no lossless method can shrink every file.
- Lossy compression, as in JPEG and MP3, discards details people are least likely to notice and cannot be undone.
- Higher resolution, color depth or sampling rate improves quality at the cost of size, and repeated lossy saving loses a little more each time.

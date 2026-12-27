# Sampling Rate and Resolution

A compact disc stores sound as forty-four thousand one hundred numbers for each second of each stereo channel, and every number has sixteen bits. Neither figure is arbitrary. Sample a sound less often and part of it is not merely lost but turned into tones that were never played. Use fewer bits and a hiss rises under the quiet passages. How often must a signal be measured, and how finely?

The last lesson showed how a single sample is measured. Digitizing a changing signal involves two choices. Resolution, set by the number of bits, decides how finely each sample is measured. The sampling rate, the number of samples taken each second, decides how often, and it is measured in hertz.

The rule for the sampling rate is the sampling theorem, often named after Harry Nyquist and Claude Shannon, the same Shannon who linked switching circuits to logic. In words, a signal can be captured completely, and later rebuilt exactly, if it is sampled more than twice as often as its highest frequency. Half the sampling rate is called the Nyquist frequency, and everything below it is captured faithfully.

Human hearing reaches up to about twenty thousand hertz. The compact disc rate gives a Nyquist frequency of twenty-two thousand fifty hertz, a little above that limit. The small gap between them has a purpose, which will become clear shortly.

What happens to a frequency above the Nyquist frequency? It does not disappear. It is recorded as a false, lower frequency, an effect called aliasing. Here is a worked case. A system samples ten thousand times a second, so its Nyquist frequency is five thousand hertz, and it is fed a pure tone of seven thousand hertz. Step one: between one sample and the next, a ten-thousandth of a second passes, and the tone advances seven tenths of a cycle. Step two: a wave that moves forward seven tenths of a cycle lands at the same point as one that moves back three tenths, because a whole cycle brings any wave back to where it started. Step three: the samples therefore match a wave that shifts three tenths of a cycle per sample, which is three thousand hertz. The data now hold a three-thousand-hertz tone that no instrument played, equal to the sampling rate minus the true frequency.

Now a check. The same system is fed a tone of nine thousand hertz. What frequency appears in the data? Answer before going on. Each sample the tone advances nine tenths of a cycle, the same as stepping back one tenth, so it appears at one thousand hertz. As the true tone climbs toward the sampling rate, its false image falls toward zero.

The usual mistake is to think aliasing can be filtered out afterward. Once the samples are taken, a false three-thousand-hertz tone and a real one produce identical numbers, so no later processing can tell them apart. Aliasing must be prevented before sampling, with the anti-aliasing low-pass filter from the lesson on signal conditioning, which removes everything above the Nyquist frequency before it reaches the converter. Real filters cannot fall from full strength to nothing at a single frequency; they need a band in which to roll off. That is the job of the compact disc's gap between twenty thousand and twenty-two thousand fifty hertz. Many modern systems go further and sample far faster than needed, so a gentle analog filter is enough, and then do the sharp filtering digitally. This is called oversampling.

Now resolution. Every sample is rounded to a step, as the last lesson showed, and the rounding error behaves like a faint random hiss called quantization noise. Each extra bit halves the step and so halves the size of that noise. The ratio between the largest signal a system can handle and its noise is called its dynamic range, and engineers state it in decibels, a scale on which each doubling of a voltage ratio adds about six decibels. So each bit adds about six decibels. Eight bits give about forty-eight, adequate for a simple sensor but audibly hissy for music. Sixteen bits give a ratio of sixty-five thousand five hundred thirty-six, about ninety-six decibels, enough to keep the hiss far below the music.

The two choices together set the amount of data: the sampling rate times the bits per sample times the number of channels. For a compact disc that is forty-four thousand one hundred, times sixteen, times two, about one point four million bits each second. Doubling either the rate or the bits doubles the data to store and process.

Good design matches each choice to the job. Sample comfortably above twice the highest frequency that matters, and choose a resolution that matches the analog signal's own noise and accuracy. A room thermostat follows a temperature that drifts over minutes, so one sample a second is ample, and a sensor accurate to half a degree gains nothing from steps far finer than that. No converter can recover information the analog circuits have already lost.

You can now find a system's Nyquist frequency, predict the false frequency an alias will produce, explain why the filter must come before the converter, and estimate dynamic range from the number of bits.

## Key ideas

- A signal can be captured completely only if it is sampled more than twice as often as its highest frequency, and half the sampling rate is called the Nyquist frequency.
- A tone above the Nyquist frequency is recorded as a false lower tone, so a seven-thousand-hertz tone sampled ten thousand times a second appears at three thousand hertz.
- Aliasing cannot be removed after sampling, so an anti-aliasing low-pass filter must remove high frequencies before the converter.
- Each extra bit halves the quantization step and adds about six decibels of dynamic range, so sixteen bits give about ninety-six decibels.
- The data rate is the sampling rate times the bits per sample times the channels, about one point four million bits a second for a compact disc.

# Robustness in Real World Scenarios

Can a network tell which hospital a chest X-ray came from? In 2018 John Zech and colleagues at the Mount Sinai medical school in New York trained networks to detect pneumonia on X-rays from three hospital systems, and found that a network could also name the hospital system behind an X-ray almost perfectly. The network had picked up details that differ between hospitals, such as their equipment and the way their images were prepared, which no radiologist would use as evidence. Because pneumonia was far more common at some hospitals than others, knowing the hospital helped predict the disease. And in most of their comparisons, the pneumonia detectors did worse on X-rays from hospitals they had not trained on. Why do models that pass their tests fail when the inputs change, and why does the failure so often come without warning?

The ability to keep performing when inputs differ from the training data is called robustness. Its first enemy is distribution shift, a difference between the data a model learned from and the data it meets in use. A new scanner, a different city or a new season changes the inputs. A model trained by minimizing loss uses whatever features predict the label in its training data. It cannot tell causes from accidents of collection. The hospital details were accidents. In the training data they predicted pneumonia; at a new hospital they predict nothing, and the model that relied on them falls apart. Shift can also change how common the positive class is, which by itself moves precision, as the first lesson of this module showed.

The second enemy is deliberate. In 2013 Christian Szegedy and colleagues reported that image classifiers could be made to change their answers by tiny, carefully chosen changes to the pixels, invisible to a person. Such altered inputs are called adversarial examples. In 2014 Ian Goodfellow and colleagues offered an explanation, and it can be worked with small numbers. Here is a worked case, made up for clarity.

Step one: the model. A camera on a production line feeds ten thousand pixel brightnesses, each between zero and one, into a linear score. Every weight has size three hundredths, some positive and some negative. A score above zero means the part passes inspection, and this part scores two.

Step two: the attack. An attacker nudges every pixel by one hundredth of the brightness range, too little to see. Each nudge goes in the direction that lowers the score: down where the weight is positive, up where it is negative. Each nudge therefore lowers the score by one hundredth times three hundredths.

Step three: add it up. Ten thousand nudges, each worth three ten-thousandths, lower the score by three. The score falls from two to minus one, and the part is rejected.

Step four: compare with random noise. If the same nudges went in random directions, most would cancel, and the typical change would be about the square root of ten thousand, one hundred times smaller: about three hundredths. Random noise barely matters, while aligned noise of the same size is decisive. Deep networks built from rectifiers, the lesson on activation functions showed, behave like linear functions within any small region, so the same arithmetic applies to them. Such attacks also survive the physical world: in 2018 researchers showed that a few black and white stickers on a stop sign could make a road-sign classifier misread it.

Now a check. Keep the same nudge of one hundredth and the same weights, but give the camera only one hundred pixels. How far can the attack move the score, and does the part get rejected? Answer before going on.

Only three hundredths. One hundred nudges worth three ten-thousandths each add up to three hundredths, nowhere near enough to pull a score of two below zero. The danger grows with the number of inputs, which is why images, with hundreds of thousands of values, are so exposed.

The usual mistake is to assume that a model will signal when it is out of its depth. The module on specialized architectures introduced calibration: a model is calibrated when, among answers given with eighty percent confidence, about eighty in a hundred are right. Calibration measured on the test set does not survive shift. A large 2019 study by Yaniv Ovadia and colleagues at Google corrupted images and moved text models to new sources step by step, and found that the confidence of many kinds of model became steadily less trustworthy as the shift grew. A detector like the pneumonia one, moved to a new hospital, does not announce that it is guessing. It keeps giving confident answers, built on details that no longer mean anything.

Defenses exist, and none is complete. Testing should include data from places and times the model did not train on, as the pneumonia study did. Data augmentation adds blurred, recolored and rotated copies of training images so that irrelevant changes stop mattering. Adversarial training, studied systematically by Aleksander Madry and colleagues in 2018, generates attacks during training and teaches the model to resist them, at the price of more computation and usually some accuracy on clean inputs. In deployment, systems can monitor their inputs for drift and pass unusual cases to a person. Each defense covers the shifts and attacks someone thought to anticipate, and the world keeps supplying new ones.

You can now distinguish distribution shift from adversarial attack, explain with arithmetic why tiny aligned changes defeat models with many inputs, and say why confidence scores cannot be trusted to warn of failure under shift.

## Key ideas

- Robustness is the ability to keep performing when inputs differ from the training data, and it fails through natural distribution shift and through deliberate adversarial attack.
- Models use any feature that predicts the label in training, including accidents of collection such as traces of a hospital's equipment, which stop predicting anything at a new site.
- Nudging each of ten thousand inputs by one hundredth against weights of size three hundredths moves a linear score by three, while random nudges of the same size move it by only about three hundredths.
- Calibration measured on test data degrades under shift, so a model's confidence does not warn that it is failing.
- Testing on new sites, augmentation, adversarial training and monitoring each reduce failures, but none covers shifts nobody anticipated.

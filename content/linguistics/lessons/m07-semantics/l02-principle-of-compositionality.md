# The Principle of Compositionality

A red diamond is a diamond. A large diamond is a diamond too, though it would fit in your hand. A fake diamond is not a diamond at all. Each phrase is an adjective followed by the noun "diamond", in the same order, with the same grammar. Yet the three adjectives do quite different things to the noun. A listener who hears "a fake ruby" or "a large flea" for the first time still knows at once what is meant. How can anyone understand combinations that no one taught them?

The standard answer is the principle of compositionality: the meaning of a complex expression is determined by the meanings of its parts and the way they are put together. It is usually credited to the German logician Gottlob Frege, who in the early twentieth century marveled that a few syllables can express a thought no one has ever had, because the parts of the sentence match the parts of the thought. The principle explains productivity, the design feature from the first module. If meanings were stored whole, a speaker could understand only sentences heard before. Because they are computed, a finite dictionary and a finite set of rules cover unlimited sentences, just as recursion does for syntax.

It also explains systematicity. Anyone who understands "Ana admires Ben" also understands "Ben admires Ana". The words are the same, and the structure assigns them different roles. The principle predicts exactly the cases of Structural Ambiguity, where one string with two structures has two meanings.

Now compute the diamond phrases, one at a time.

Step one, "red diamond". It describes things that are red and are diamonds. The phrase guarantees both "It is red" and "It is a diamond". The adjective and the noun each pick out a set of things, and the phrase picks out the overlap. Adjectives that work this way are called intersective.

Step two, "large diamond". It guarantees "It is a diamond". It does not guarantee "It is large" in any absolute sense, since a large diamond is smaller than a small house. "Large" means large for the kind of thing the noun names. The noun supplies a comparison class, and the adjective measures against it. Such adjectives are called subsective: the phrase still names a subset of the diamonds.

Step three, "fake diamond". It guarantees that the thing is not a diamond, but something made to look like one. "Fake" cannot pick out a set of fake things and overlap it with diamonds, because no diamond is in the result. Instead "fake" works like an operation on the noun's meaning: give it any kind of thing, and it returns things that imitate that kind. Such adjectives are called privative.

Step four, "former mayor". It describes someone who was a mayor and no longer is. Like "fake", "former" takes the meaning of the noun and returns something new, here by shifting it into the past.

Step five, check the principle. In every case, the meaning of the phrase came from the meaning of the adjective, the meaning of the noun, and the rule that an adjective modifies the noun it stands before. The differences came from the adjectives' own meanings, which say how they combine. Nothing had to be memorized for "fake ruby" or "large flea". Compositionality holds, but the combining is not always simple overlap.

From the late 1960s the American logician Richard Montague showed that a fragment of English could be given a precise compositional semantics, pairing each rule of syntax with a rule for computing meaning. His approach founded much of formal semantics, the topic of the upper-division lesson Predicate Logic for Meaning.

The principle has limits. Idioms are phrases whose meaning cannot be computed from their parts. "Kick the bucket", meaning die, has nothing to do with kicking or buckets, and it must be stored whole. Even idioms differ. In "break the ice", the ice stands for social stiffness and breaking it for ending that stiffness, and speakers accept "The ice was finally broken". They reject "The bucket was kicked by Grandpa" as a way to report a death. Some idioms are partly compositional once their parts are given special meanings. How much context adds beyond the parts is the territory of the Pragmatics module.

Here is the usual mistake. Learners hear compositionality as the claim that a phrase means the sum of its words, as if meanings were simply added. A sum would make "fake diamond" a diamond that is also fake, which is a contradiction, and it would make "Ana admires Ben" mean the same as "Ben admires Ana". The principle says the parts and their arrangement determine the meaning, through rules that can do far more than add.

Now a check. A garden has a stone lion by its gate. Is a stone lion a lion? Which of the diamond phrases does it behave like, and what rule produces its meaning? Answer before going on.

A stone lion is not a lion, so it behaves like "fake diamond", not like "red diamond". The noun "stone" names the material, and the combination means an object made of stone in the shape of a lion. The rule still works from the parts: "lion" supplies a shape, "stone" supplies a material. The result is predictable, which is why "a stone eagle" or "a chocolate rabbit" needs no explanation.

You can now compute the meaning of a new modifier and noun, say whether the result is intersective, subsective or privative, and spot an idiom that has to be stored whole.

## Key ideas

- The principle of compositionality states that the meaning of a complex expression is determined by the meanings of its parts and the way they are combined.
- Compositionality explains how speakers understand new sentences and why "Ana admires Ben" and "Ben admires Ana" differ despite sharing their words.
- "Red diamond" picks out the overlap of red things and diamonds, "large diamond" measures size against diamonds, and "fake diamond" names something that is not a diamond.
- The combining rule depends on the adjective's own meaning, so compositional meaning is not a simple sum of word meanings.
- Idioms such as "kick the bucket" must be stored whole, while others such as "break the ice" are partly compositional once their parts take special meanings.

# Lexical Semantics

In 1985 the psychologist George Miller and his colleagues at Princeton University began building WordNet, a database of English that defines words less by explanation than by connection. In it, "tulip" points up to "flower", "flower" points up to "plant", "hot" points across to "cold", and "big" sits in a set with "large". The database grew to cover well over a hundred thousand English words and became a standard tool in language research. Its bet was that much of what a word means can be captured by its relations to other words. Which relations are those, and how can anyone tell one from another?

The study of word meaning is lexical semantics, and three relations are central to it. Synonymy is sameness of meaning. Hyponymy is inclusion, the relation of a narrower word to a broader one. Antonymy is oppositeness, which comes in several kinds. Each relation can be tested in the same way, by asking what a sentence containing one word guarantees about a sentence containing the other. The test is the reason behind the label. A later lesson in this module, Entailment and Presupposition, gives the guarantee its technical name.

Run the tests on five pairs of English words.

Step one, synonymy, with "big" and "large". "They live in a big house" and "They live in a large house" describe the same situation, and each guarantees the other. Now try "my big sister". It means my older sister. "My large sister" means something else and sounds rude. Two words are full synonyms only if one can replace the other in every sentence without changing its meaning. "Big" and "large" fail in one context, so they are near-synonyms, like nearly all pairs that are called synonyms. Languages rarely keep two words that do exactly the same work.

Step two, hyponymy, with "tulip" and "flower". "This is a tulip" guarantees "This is a flower". The reverse fails, since a flower may be a rose. The guarantee runs one way only, and that is the mark of hyponymy. "Tulip" is a hyponym of "flower", and "flower" is the superordinate term, the broader one. Words under the same superordinate, such as "tulip" and "rose", are co-hyponyms, and they exclude each other: nothing is both.

Step three, gradable antonymy, with "hot" and "cold". "The soup is not hot" does not guarantee "The soup is cold"; it may be warm. The two words mark points on a scale, and there is ground between them, so "neither hot nor cold" makes sense. Gradable antonyms also take degrees: "very hot", "hotter". The pairs "tall" and "short" and "old" and "young" work the same way.

Step four, complementary antonymy, with "alive" and "dead". For anything that can be either, "not alive" guarantees "dead". There is no middle ground, so "neither alive nor dead" sounds like a riddle, and "very dead" is a joke. Complementaries divide a domain into two parts with nothing left over.

Step five, converses, with "buy" and "sell". "Ana sold the bike to Ben" guarantees "Ben bought the bike from Ana", and the reverse holds too. The two verbs describe one event from opposite ends. "Parent" and "child", "above" and "below", "lend" and "borrow" are converses as well.

Languages divide the same territory in different ways. French has two words where English has "river". A "fleuve" flows into the sea, and a "rivière" flows into another river. English groups both under one word, while French splits them into two co-hyponyms. No arrangement is better; each language draws its own map, and translators work across the gaps.

The relations also show up inside the grammar. Ask "How tall is Ana?" and nothing is assumed about her height. Ask "How short is Ana?" and the question assumes she is short. One member of a gradable pair is neutral and names the whole scale, while the other names one end of it.

Here is the usual mistake. Learners treat every pair of opposites as the same kind of thing, and assume that denying one word asserts the other. That holds for complementaries, so "not dead" means alive. It fails for gradable pairs, since "not rich" does not mean poor. And for converses, denial is the wrong test altogether, because "buy" and "sell" are not in conflict at all; they are two descriptions of one sale. Knowing which kind of opposite a pair is tells you which conclusions it supports.

Now a check. Classify each pair: "rose" and "flower"; "married" and "single"; "teacher" and "pupil"; "wide" and "narrow". Answer before going on.

"Rose" is a hyponym of "flower", since being a rose guarantees being a flower but not the reverse. "Married" and "single" are complementaries, since for an adult who could be either, not one means the other. "Teacher" and "pupil" are converses: if Ana is Ben's teacher, Ben is Ana's pupil. "Wide" and "narrow" are gradable antonyms, with a middle ground and degrees such as "very wide".

The artificial intelligence lessons Representing Knowledge with Symbols and Word Embeddings and Semantic Space show two ways machines capture such relations, by hand-built hierarchies and by patterns of use. You can now test any pair of words for synonymy, hyponymy and the three kinds of antonymy, and say what each relation lets a listener conclude.

## Key ideas

- Lexical semantics studies word meaning, and its central relations are synonymy, hyponymy and antonymy, each tested by what one sentence guarantees about another.
- Full synonyms must be interchangeable in every context, so "big" and "large" are only near-synonyms, as "my big sister" shows.
- Hyponymy is a one-way guarantee: "This is a tulip" guarantees "This is a flower", but not the reverse, and co-hyponyms such as "tulip" and "rose" exclude each other.
- Gradable antonyms such as "hot" and "cold" leave a middle ground, complementaries such as "alive" and "dead" leave none, and converses such as "buy" and "sell" describe one event from opposite ends.
- Languages divide meaning differently, as French separates "fleuve", a river that reaches the sea, from "rivière", a river that flows into another.

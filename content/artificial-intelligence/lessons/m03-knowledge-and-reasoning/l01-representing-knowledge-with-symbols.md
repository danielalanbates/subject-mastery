# Representing Knowledge with Symbols

In 1984 Douglas Lenat began a project called Cyc, short for encyclopedia, with an unusual aim: to write down, by hand and in a precise formal language, the everyday knowledge that encyclopedias leave out because every reader already has it. That water runs downhill. That a person cannot be in two places at once. That someone asleep does not answer the telephone. The project ran for decades, and its team entered millions of such statements. Why would anyone expect typed facts to produce reasoning, and how must they be typed for a machine to use them?

The idea comes from the symbolic era of the first module. A symbol stands for something, and a knowledge base is a collection of statements built from symbols in a formal language, one with exact rules for what counts as a statement and what each statement means. Two kinds of symbol do most of the work. Constants name individual things, such as one particular trumpet. Predicates name properties and relationships, such as is made of, or is a member of. A statement joins them: this trumpet is made of brass.

The payoff is inference. If the knowledge base says that every brass instrument sounds by the player buzzing the lips, and that the trumpet is a brass instrument, a program can conclude that the trumpet sounds by lip buzzing, a fact nobody typed. General statements, entered once, apply to every case they cover. The most common way to organize them is a hierarchy of categories, in which a member inherits the properties of every category above it. Ross Quillian drew such hierarchies as networks of linked nodes in the late 1960s, calling them semantic networks, and Marvin Minsky's frames of 1974 bundled a category's typical properties into a record with named slots.

Here is the worked case, a small knowledge base about musical instruments.

Step one: choose the things to name. We need the trumpet, the clarinet and the saxophone, and the categories brass family, woodwind family and wind instrument.

Step two: choose the relations. We need is a member of, for category membership; is a subcategory of, linking families to larger groups; is made of, for material; and sounds by, for how sound is produced.

Step three: write the facts. The brass family and the woodwind family are subcategories of wind instrument. Every wind instrument sounds by a vibrating column of air. Every member of the brass family sounds by lip buzzing. The trumpet is a member of the brass family and is made of brass. The clarinet is a member of the woodwind family and sounds by a single reed. The saxophone is a member of the woodwind family, is made of brass, and sounds by a single reed.

Step four: ask a question nobody typed the answer to. Does the trumpet sound by a vibrating column of air? The program follows the links from trumpet to brass family to wind instrument, where the property sits, and answers yes.

Step five: ask a harder question. Is the saxophone a member of the brass family? A careless representation that used one symbol, brass, for both the material and the family would say yes, because the saxophone is made of brass. This knowledge base keeps the two relations separate, so it answers correctly: made of brass, but a woodwind, because it sounds by a reed.

Step five is the lesson in miniature. The meaning of a symbol lies in the relations that connect it, not in the letters of its name. To the computer, brass is only a label, and only the structure tells it that a material and an instrument family are different kinds of thing.

Now a check. Suppose someone adds the general statement that every woodwind sounds by a reed. What will the knowledge base conclude about the flute, entered as a woodwind, and is the conclusion right? Answer before going on.

It concludes that the flute sounds by a reed, and that is wrong: a flute sounds by air blown across the edge of a hole. The fix is to attach reeds to the smaller groups that actually use them, single-reed and double-reed instruments, rather than to the whole woodwind family. A general statement must be exactly as general as the truth, and real categories are full of exceptions, a problem this module returns to when it reaches uncertainty.

The usual mistake is to think that symbols carry their meaning with them. In 1990 the cognitive scientist Stevan Harnad named the difficulty the symbol grounding problem. A system whose symbols are defined only by other symbols is, in Harnad's comparison, like someone trying to learn a foreign language from a dictionary written entirely in that language: every entry leads only to more entries. People ground the word brass in seeing and touching the metal; a knowledge base has only the links someone typed. Hand-built knowledge bases are clear, checkable and easy to explain, but they are only as good as their authors, and a missing statement means a missing conclusion. Later modules show a very different approach, in which learned representations place words as points in a space of numbers.

You can now build a small knowledge base from constants, predicates and categories, run inheritance through it, spot a symbol doing double duty, and explain why symbols need grounding.

## Key ideas

- A knowledge base stores statements built from constants, which name individual things, and predicates, which name properties and relations, in a formal language with exact meanings.
- Inheritance through a hierarchy of categories lets one general statement apply to every member, producing conclusions nobody typed.
- The saxophone is made of brass but belongs to the woodwind family, so a representation must keep material and family membership as separate relations.
- A general statement placed too high in a hierarchy, such as every woodwind sounding by a reed, yields false conclusions like a reed in the flute.
- The symbol grounding problem, named by Harnad in 1990, is that symbols defined only by other symbols have no connection to the world they describe.

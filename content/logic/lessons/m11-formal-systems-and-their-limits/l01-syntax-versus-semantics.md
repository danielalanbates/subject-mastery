# Syntax Versus Semantics

According to his student and biographer Otto Blumenthal, David Hilbert made a remark in 1891 after hearing a lecture on geometry. One must always be able to say, Hilbert said, "tables, chairs and beer mugs" in place of "points, lines and planes." In 1899 his book The Foundations of Geometry set out axioms from which every proof had to follow. The joke carried a serious claim. If a proof is correct, it never uses what the words point and line mean. It uses only the axioms, and the axioms could be talking about furniture. Can reasoning really proceed without meaning, and if so, where does meaning come back in?

Logic answers by separating two things. Syntax is everything about symbols and their arrangement, studied without regard to what they mean. A formal system is a syntactic object. It has a formal language, with rules saying which strings of symbols are well-formed sentences. It has axioms, sentences accepted at the start. And it has rules of inference that permit writing one sentence after others purely because of their shapes. A derivation is a sequence of sentences, each an axiom, a premise, or the result of a rule. A theorem is a sentence with a derivation from the axioms alone.

Semantics is the study of meaning and truth. An interpretation assigns meanings to the non-logical words of the language: it says what things are being talked about and which of them count as points, which as lines, and which lie on which. A sentence is then true or false in that interpretation. A model of a set of sentences is an interpretation in which all of them are true.

You have been doing both all along. The truth tables of module two were semantics: each row is an interpretation of the sentence letters, and validity meant that no row makes the premises true and the conclusion false. The proofs of module three were syntax: modus ponens asks only whether one line has the shape "if P then Q" and another is P. So there are two ways to say a conclusion follows from premises. The premises prove it when a derivation exists. The premises entail it when every interpretation that makes the premises true makes the conclusion true. Logicians write the first with a single turnstile symbol and the second with a double one.

Here is a small geometry, worked in steps, in Hilbert's spirit.

Step one: the axioms. Axiom one: any two different points lie on exactly one line. Axiom two: there are three points that do not all lie on one line.

Step two: a derivation. By axiom two, call three such points A, B and C, as existential instantiation allows. By axiom one, A and B lie on a line, call it l. B and C lie on a line m, and A and C lie on a line n. Now assume, for indirect proof, that l and m are the same line. Then A, B and C all lie on it, contradicting the choice of the three points. So l and m are different, and the same reasoning separates each other pair. Theorem: there are at least three lines. At no step did we ask what a point is.

Step three: an interpretation that is a model. Let the points be three made-up towns, the lines be roads that directly join two towns, and "lies on" mean that a road reaches a town. If each pair of towns has exactly one direct road, both axioms are true, and the theorem must be true too. It is: there are three roads.

Step four: an interpretation that is not a model. Let there be only two towns joined by one road. Axiom one holds, but axiom two is false, since there are not three towns at all. The theorem is false as well: there is one road. That is no failure of the proof. The derivation was syntax, the towns were semantics, and the bridge between them is a guarantee: a theorem is guaranteed true in every interpretation that makes the axioms true. Where the axioms fail, the proof promises nothing either way.

The usual mistake is to let meaning sneak into a proof. Familiar words tempt us to use a fact about real lines that the axioms never state. In 1882 the German mathematician Moritz Pasch pointed out that some of Euclid's proofs rely on facts read off the diagram, such as which of three points lies between the other two, rather than on any stated axiom. Hilbert's beer mugs are a guard against exactly this. A second mistake is to treat "provable" and "valid" as the same idea by definition. One is about derivations and the other about interpretations. Whether they always agree is a question with an answer, and it takes two lessons to give it.

Your turn. Let the points be four people, and let the lines be every possible committee of exactly two of them, with "lies on" meaning "serves on." Is this interpretation a model of the two axioms, and what does the theorem then tell you? Answer before going on.

Any two people serve together on exactly one committee, their own pair, so axiom one is true. Any three people are never all on one two-person committee, so axiom two is true. It is a model, so the theorem must hold, and it does: four people make six committees, at least three.

You can now say what belongs to syntax and what to semantics, tell proving from entailing, and test whether an interpretation is a model of a set of axioms.

## Key ideas
- Syntax concerns symbols and their arrangement, including well-formed sentences, axioms, rules of inference and derivations, without regard to meaning.
- Semantics concerns meaning and truth, and an interpretation assigns meanings to a language's non-logical words so that its sentences become true or false.
- A model of a set of sentences is an interpretation in which every one of them is true.
- Premises prove a conclusion when a derivation exists, and entail it when every interpretation that makes the premises true makes the conclusion true.
- A derived theorem is guaranteed true only in models of the axioms, so a proof must never rely on a meaning the axioms do not state.

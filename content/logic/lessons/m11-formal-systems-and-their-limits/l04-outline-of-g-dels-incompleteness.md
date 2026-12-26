# The Outline of Gödels Incompleteness

On 7 September 1930, at a conference in Königsberg on the foundations of mathematics, a twenty-four-year-old from Vienna named Kurt Gödel made a brief remark during a closing discussion. He said that for formal systems of arithmetic there are sentences that are true but cannot be proved within the system. Few listeners grasped it. The next day, in the same city, David Hilbert gave a public address that ended, in German, with the words "We must know. We will know." Gödel's paper appeared in 1931. What exactly had he shown, and why does it hold?

Here is the first incompleteness theorem, stated with its conditions. Take any formal system that meets three conditions. First, it is consistent. Second, it is effectively axiomatized, meaning a mechanical procedure can list its axioms and check whether a given sequence of sentences is a correct proof. Third, it is strong enough to prove a modest stock of basic facts of arithmetic about addition and multiplication of whole numbers. Then there is a sentence in its language that the system can neither prove nor disprove. Such a system is incomplete in the sense of the last lesson: it fails to settle some sentence.

The idea has three parts. Gödel turned sentences into numbers, turned the checking of proofs into arithmetic, and then built a sentence that talks about its own provability. Here is the outline, worked in steps.

Step one: give each symbol a code number. In a toy version, let the symbol for zero be one, the symbol for "the number after" be two, and the symbol for "equals" be three.

Step two: code a whole sentence. Take the sentence "the number after zero equals the number after zero," which says that one equals one. Its symbols, in order, have codes two, one, three, two, one. Raise the first five prime numbers to those powers and multiply: two squared, times three, times five cubed, times seven squared, times eleven. The result is eight hundred eight thousand five hundred. Because every whole number factors into primes in only one way, the sentence can be read back from its number. Each sentence gets its own number, and a proof, a list of sentences, can be coded the same way.

Step three: turn proof checking into arithmetic. Because the system is effectively axiomatized, checking whether one number codes a correct proof of the sentence coded by another number is a mechanical calculation on those two numbers. So "the number x codes a proof of the sentence coded by y" is a property of numbers, and the system's arithmetic can express it. When a particular number does code a proof, the system can verify that fact, just as it can verify that seven times eight is fifty-six.

Step four: build the sentence. Gödel showed how to construct, by a mechanical substitution, a sentence G with a code number g, such that G says: no number codes a proof of the sentence with code g. In effect, G says, "I am not provable in this system."

Step five: draw the conclusion. Suppose the system proved G. Then some number would code that proof, and by step three the system could verify this, proving that G is provable. But G says it is not provable, so the system would prove both a sentence and its denial, and it would be inconsistent. Since the system is consistent, it does not prove G. And that is exactly what G says, so G is true of the whole numbers. Showing that the system also cannot disprove G takes more care. Gödel used a slightly stronger assumption, and in 1936 the American logician J. Barkley Rosser showed that plain consistency suffices.

The second incompleteness theorem comes from looking again at step five. The reasoning "if the system is consistent, then G is not provable" can itself be carried out inside a system strong enough for ordinary arithmetic. If such a system could also prove its own consistency, it would then prove G, which step five ruled out. So a consistent system of this kind cannot prove the arithmetic sentence that expresses its own consistency.

The usual mistake is to drop the conditions. The theorem does not say that every formal system is incomplete. First-order logic itself is complete, as the last lesson showed. In 1929 Mojżesz Presburger showed that the arithmetic of whole numbers with addition alone, without multiplication, is complete and consistent, because it is too weak for the coding. And the set of all true sentences of arithmetic, taken as axioms, is consistent and complete, but no mechanical procedure can list it, so it fails the second condition. Each condition does real work.

Your turn. A system has axioms a computer can list, and it proves every basic fact of arithmetic. It also proves every sentence of its language. Does Gödel's theorem say it contains a true sentence it cannot prove? Answer before going on.

No. A system that proves every sentence proves each sentence and its denial, so it is inconsistent, and it fails the first condition. It has no unprovable sentences at all, true or false. Its trouble is the opposite of incompleteness: it proves too much to be worth anything.

You can now state both incompleteness theorems with their three conditions, retrace the outline from code numbers to the self-referring sentence, and say why the theorems do not reach systems that fail a condition.

## Key ideas
- The first incompleteness theorem says that any consistent, effectively axiomatized system strong enough for basic arithmetic has a sentence it can neither prove nor disprove.
- Gödel coded symbols, sentences and proofs as numbers, so that checking a proof became a calculation the system's own arithmetic can express.
- The key sentence says, in effect, that it is not provable, and if the system is consistent that sentence is both unprovable and true of the whole numbers.
- The second incompleteness theorem says that a consistent system of this kind, able to carry out ordinary arithmetic reasoning, cannot prove the sentence expressing its own consistency.
- The theorems do not apply to systems that fail a condition, such as first-order logic alone, arithmetic with addition only, or the set of all arithmetic truths, which no procedure can list.

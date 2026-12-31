# Existential Instantiation and Generalization

Uranus kept straying from its predicted path. In the summer of 1846, the French astronomer Urbain Le Verrier worked out where an unseen planet would have to be to explain the drift. He did not know that such a planet existed. He reasoned that, if his explanation was right, there was some planet beyond Uranus pulling on it, and he treated that planet as if it had a name. On the night of the twenty-third of September, Johann Galle at the Berlin Observatory looked near the predicted spot and found Neptune within about a degree of it. Reasoning about the planet, whatever it is, is ordinary and risky. When may a proof give a name to something it knows only exists?

Two rules govern existential claims. The easy one is existential generalization. From a line F of c, you may write "there is some x such that F of x." It is valid because the object c names is a witness, and one witness makes the existential claim true. There is no restriction on the name.

The other rule is existential instantiation. From a line "there is some x such that F of x," you may write F of n, where n is a new name. New means that n appears nowhere earlier in the proof, in no premise, and not in the conclusion the proof is aiming at. The name is a label for a witness, whichever object that is.

Why must the name be new? Because the existential claim says only that something has F. It does not say which thing. If you instantiated to a name already in use, say Saturn, you would be asserting that Saturn in particular has F, which the claim never said. A fresh name carries only what the existential line gives it. That also explains the third condition promised in the previous lesson. A name introduced by existential instantiation stands for one particular witness, so it is not arbitrary, and universal generalization may never be applied to it.

Here is a proof that uses both rules. Let the domain be the bodies of the solar system. Let P stand for "is a planet," O for "orbits the Sun," and B for "lies beyond Uranus."

Line one, a premise: for every x, if P of x, then O of x.

Line two, a premise: there is some x such that P of x and B of x.

The goal: there is some x such that O of x and B of x.

Line three: P of n, and B of n. This follows by existential instantiation from line two, with n a new name, used nowhere before.

Line four: if P of n, then O of n. This follows by universal instantiation from line one.

Line five: P of n. This follows by simplification from line three.

Line six: O of n. This follows by modus ponens from lines four and five.

Line seven: B of n. This follows by simplification from line three.

Line eight: O of n, and B of n. This follows by conjunction from lines six and seven.

Line nine: there is some x such that O of x and B of x. This follows by existential generalization from line eight.

Notice the order. Existential instantiation came before universal instantiation. Had we instantiated line one to n first, n would no longer have been new, and existential instantiation to n would have been forbidden. The working rule is simple: instantiate existentials first, with fresh names, then instantiate universals to the names you already have. Notice too that n is gone from the final line. The conclusion speaks only of some object, and that is all the premises can support.

The usual mistake is to reuse a name across two existential claims. Take two true premises: there is some x such that x is a planet, and there is some x such that x is a dwarf planet. A careless proof instantiates both to the same name n, conjoins them, and generalizes to "there is some x such that x is a planet and x is a dwarf planet." That is false, and a small world shows it. Let the domain hold two objects, Neptune and Pluto. Neptune is a planet and not a dwarf planet; Pluto is a dwarf planet and not a planet. Both premises are true, and the conclusion is false. Each existential claim gets its own fresh name, since two claims of existence may be about different things.

Your turn. From the single premise "there is some x such that x is a whale and x sings," derive "there is some x such that x sings," naming the rule for each line. Then say why the proof may not stop at a line that mentions the instantiated name. Answer before going on.

Line two: c is a whale and c sings, by existential instantiation from line one, with c a new name. Line three: c sings, by simplification from line two. Line four: there is some x such that x sings, by existential generalization from line three. The proof may not stop at line three, because "c sings" claims something about a particular object the premise never identified. The name c was only a label for a witness, so a finished conclusion must not depend on it.

You can now generalize from any named instance, instantiate an existential claim to a fresh name, order the two instantiation rules correctly, and spot a proof that smuggles in the claim that two witnesses are the same.

## Key ideas
- Existential generalization: from F of c, write there is some x such that F of x, with no restriction on the name.
- Existential instantiation: from there is some x such that F of x, write F of n, where n is a new name that appears in no earlier line, no premise and not in the conclusion.
- A name introduced by existential instantiation stands for one particular witness, so universal generalization may never be applied to it.
- In a proof, existential claims are instantiated first with fresh names, and universal claims are then instantiated to those names.
- Instantiating two existential claims to the same name is invalid, as a world holding only Neptune, a planet, and Pluto, a dwarf planet, shows.

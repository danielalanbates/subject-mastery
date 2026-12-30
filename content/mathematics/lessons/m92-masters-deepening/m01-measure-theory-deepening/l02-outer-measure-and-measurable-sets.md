# Outer Measure and Measurable Sets

The previous lesson fixed which sets integration is allowed to see. This lesson builds the measuring instrument itself. The strategy is classical: first define a crude notion of size for every subset of the line, then declare a set measurable when it cuts every test set cleanly, and finally check that the crude size, restricted to the measurable sets, is a genuine countably additive measure.

An outer measure on a set $X$ is a function $\mu^*$ from the subsets of $X$ to the extended half-line $[0, \infty]$ that assigns zero to the empty set, is monotone, and is countably subadditive: the size of a countable union is at most the sum of the sizes. Subadditivity replaces additivity, which we cannot yet demand, because we do not know which sets deserve to be added. On the real line, Lebesgue outer measure is defined by covering a set $A$ with countably many open intervals $I_k$ and taking the infimum of the sums $\sum_k |I_k|$ over all such covers.

That infimum is the heart of the construction, so it is worth reading slowly. To say $\mu^*(A) = c$ means that $A$ can be covered by intervals of total length arbitrarily close to $c$, and by no cover of total length appreciably smaller. For an interval, efficiency of covers shows that the outer measure equals its length. For a single point, covers by tiny intervals show the outer measure is zero. For a countable set, subadditivity then gives outer measure zero as well. Outer measure is defined for every set, measurable or not, and that universality is its strength: we never have to ask permission before covering.

Measurability is Carathéodory's criterion. A set $E$ is Lebesgue measurable when, for every test set $A$, splitting $A$ by $E$ does not increase outer measure:

$$\mu^*(A) = \mu^*(A \cap E) + \mu^*(A \cap E^c) \qquad \text{for every } A \subseteq \mathbb{R}.$$

The intuition is that $E$ behaves like a genuine piece of space: cutting along $E$ loses nothing. The criterion looks strong, and it is, but it has a workable equivalent form: it suffices to test against sets $A$ of finite outer measure. The key theorem is that the measurable sets form a sigma-algebra and that $\mu^*$ restricted to them is countably additive. In other words, the class of sets passing the splitting test is exactly closed under the operations from the previous lesson, and on that class the crude covering size becomes an honest measure.

Every Borel set is Lebesgue measurable, and more. The Lebesgue sigma-algebra, all sets passing Carathéodory's test, is strictly larger than the Borel sigma-algebra. Its extra sets include every subset of a null set: any part of a set of outer measure zero is measurable with measure zero, however irregular. Completeness sounds like a technicality, but it matters in probability and analysis, where modifying a function on a null set should not destroy measurability. The price of completeness is the existence of nonmeasurable sets, the standard example being a Vitali set, whose existence uses the axiom of choice. Nonmeasurable sets are not a defect of the theory; they are the proof that measurability is a real restriction with real content.

Two computations fix the ideas. The middle-thirds Cantor set has outer measure zero because at stage $n$ it is covered by $2^n$ intervals of length $3^{-n}$, total length $(2/3)^n$, which tends to zero. The rationals in $[0,1]$ likewise have measure zero, being countable. By contrast the irrationals in $[0,1]$ have measure one, because the unit interval has measure one and removing a null set does not change measure. Students should also check that translation and dilation behave as expected: $\mu^*(A + t) = \mu^*(A)$ and $\mu^*(cA) = |c|\,\mu^*(A)$ for measurable $A$, since covers translate and scale along with the set.

## Key ideas
- Outer measure is defined on all sets by interval covers; it is monotone and countably subadditive but not yet additive.
- A set is measurable when it splits every test set without loss of outer measure: $\mu^*(A) = \mu^*(A \cap E) + \mu^*(A \cap E^c)$.
- The measurable sets form a sigma-algebra on which outer measure is countably additive.
- Lebesgue measurable properly extends Borel measurable, and every subset of a null set is measurable with measure zero.
- Countable sets and the Cantor set have measure zero; the irrationals in $[0,1]$ have measure one.

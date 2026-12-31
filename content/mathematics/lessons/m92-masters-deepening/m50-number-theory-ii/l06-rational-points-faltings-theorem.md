# Rational Points: Faltings Theorem and Chabauty Methods

Rational points on curves are governed by genus: genus zero curves have conic parametrizations, genus one curves are elliptic curves with finitely generated point groups, and Faltings' theorem proves finitely many rational points for genus two and higher. Chabauty methods compute rational points on specific high-genus curves through p-adic integration. This lesson develops rational points foundations. Students know elliptic curves from algebra modules, and higher genus finiteness is the new landmark.

Faltings' theorem, the Mordell conjecture, says a smooth projective curve of genus at least two over a number field has finitely many rational points. The proof uses moduli spaces of curves and abelian varieties, height bounds, and the theory of Jacobians from algebraic geometry modules. Mordell-Weil for Jacobians gives finite generation of rational points in the Jacobian, and the Abel-Jacobi embedding of the curve shows finiteness must come from its failure to cover the Jacobian rationally. Effective versions remain largely open: bounds depend on the curve uncomputably through Faltings' proof, and uniform boundedness conjectures predict genus-only bounds. Students should explain why finite generation in the Jacobian does not immediately give finiteness on the curve.

Chabauty-Coleman methods make computation possible when Jacobian rank is less than genus. Coleman p-adic integration defines logarithm maps from curve points to the tangent space of the Jacobian dual, zeros of p-adic analytic functions bound rational points, and Chabauty's finiteness criterion applies under the rank-genus inequality. Quadratic Chabauty extends to rank equal to genus through p-adic heights, and nonabelian Chabauty aims higher. Hyperelliptic Chabauty algorithms compute rational points on explicit genus two and three curves in practice. Integral points on Mordell curves and superelliptic equations are the Diophantine application layer. Students should verify the Chabauty rank condition for a genus three curve with Jacobian rank two.

Height machinery underlies both theorem and computation. Weil heights measure arithmetic complexity of points, functoriality bounds heights under morphisms, and Faltings' proof uses moduli of abelian varieties where height of the moduli point controls rational points through modular unit equations. Vojta's conjectures predict height inequalities mirroring Nevanlinna theory and would imply effective Mordell-type bounds and ABC-type results. Shimura varieties of Hodge type parametrize abelian varieties with polarization data, and their rational points relate to Andre-Oort phenomena. Students should verify height functoriality for a morphism of curves of degree two.

Computation is now practical for many curves. Chabauty-Coleman over finite fields and p-adic fields, Mordell-Weil sieve methods combining local obstructions, and descent through Jacobian covers solve explicit curves in textbooks and databases. Integral points on elliptic curves were settled algorithmically by Baker's bounds via linear forms in logarithms, and hyperelliptic integral points follow similar patterns. The rational points problem for genus two curves over the rationals is now routinely solvable with Jacobian rank computations and Chabauty refinements. Students should outline a Mordell-Weil sieve argument for a genus two curve.

Uniformity conjectures predict that the number of rational points on genus g curves over a fixed number field is bounded in terms of g alone. Students should state the uniform boundedness conjecture precisely and identify known cases in genus two and three.

Integral point problems refine the picture from rational to integral solutions, where Siegal and Mahler finiteness theorems for S-integral points on curves predate Faltings and already follow from unit equation methods. Students should derive S-integral finiteness on an elliptic curve from the unit equation theorem statement.

For practice, students should apply Faltings' theorem to determine finiteness for a genus three curve over the rationals. They should verify the Chabauty-Coleman rank inequality for an explicit Jacobian. Finally, they should outline quadratic Chabauty when rank equals genus.

## Key ideas
- Genus at least two curves have finitely many rational points (Faltings).
- Jacobians have finitely generated rational point groups (Mordell-Weil).
- Chabauty bounds points when Jacobian rank is below genus.
- Quadratic Chabauty extends the method to equal rank and genus.
- Effective uniform bounds remain conjectural in general.

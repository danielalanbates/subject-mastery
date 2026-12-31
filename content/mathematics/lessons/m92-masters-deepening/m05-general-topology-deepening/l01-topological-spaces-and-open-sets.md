# Topological Spaces and Open Sets

Topology abstracts the notion of openness away from distance. A topology on a set $X$ is a collection $\tau$ of subsets — the open sets — containing the empty set and $X$, closed under arbitrary unions and finite intersections. The pair $(X, \tau)$ is a topological space. Everything in this module flows from those three axioms and the decision to take open sets as primitive.

The axioms reward inspection. Arbitrary unions being open is what makes limits and approximations behave: a union of neighborhoods is a neighborhood of each of its points. Finite intersections being open makes the neighborhood filter at a point closed under finite refinement, which is what convergence needs. Infinite intersections are not required to be open, and in $\mathbb{R}$ they generally are not: $\bigcap_n (-1/n, 1/n) = \{0\}$ is not open. Closed sets are complements of open sets; interiors and closures are built from them: the interior is the largest open subset, the closure the smallest closed superset.

Neighborhoods rephrase openness pointwise. A set $U$ is a neighborhood of $x$ when some open set contains $x$ and is contained in $U$. A set is open exactly when it is a neighborhood of each of its points. Convergence of sequences — when it works — is eventual entry into every neighborhood. In general topological spaces convergence of sequences is too weak to detect continuity, a defect repaired by nets and filters in advanced treatments; metric spaces, where sequences suffice, are the friendly case treated in the compactness lesson.

Standard topologies on familiar sets orient the theory. The metric topology from a distance function has open balls as basic neighborhoods. The order topology on $\mathbb{R}$ has open intervals as basic open sets and agrees with the metric topology there. The cofinite topology on an infinite set — open sets are the empty set and complements of finite sets — is $T_1$ but not Hausdorff, and every infinite subset is dense, a useful pathology. Discrete topology makes every set open; indiscrete makes only $\varnothing$ and $X$ open. Subspace topology restricts open sets to subsets: $U \cap A$ for open $U$ in the ambient space. Closed implies... every subset of an indiscrete space is closed, every function out of a discrete space is continuous, small facts with long tails.

Separation axioms grade how well points can be told apart. $T_0$ (Kolmogorov): distinct points have neighborhoods not containing the other. $T_1$ (Frechet): points are closed, equivalently finite sets are closed. $T_2$ (Hausdorff): distinct points have disjoint neighborhoods. Metric spaces are Hausdorff. Regular and normal spaces separate points from closed sets and disjoint closed sets respectively; Urysohn's lemma, in the functional analysis deepening, needs normality to build continuous functions from closed sets. Most spaces in analysis are Hausdorff, and non-Hausdorff examples in this module are explicitly flagged as counterexamples, not working spaces.

The closure operators algebra: closure of a union contains the union of closures; closure of a finite union is the union of closures; interior reverses inclusions. Boundary is closure minus interior. Dense sets meet every nonempty open set. Every metric space has a countable base... second countability, discussed next lesson with bases, is what makes analysis on $\mathbb{R}$ and its standard subspaces separable and metrizable.

For practice, students should verify the cofinite topology axioms on an infinite set and prove it is not Hausdorff. They should compute interior, closure, and boundary of $\mathbb{Q}$ and of $[0,1) \cap \mathbb{Q}$ inside $\mathbb{R}$. Finally, they should prove a set is closed if and only if it contains all its limit points in the sequential sense, in a metric space, by contrapositive with balls of radius $1/n$.

## Key ideas
- Topology axioms: $\varnothing$ and $X$ open, arbitrary unions open, finite intersections open.
- Closed sets are complements of open sets; interior, closure, and boundary are built from them.
- Neighborhoods localize openness; sequences detect topology only in first-countable spaces.
- Metric, order, cofinite, discrete, and subspace topologies are the standing examples.
- Separation axioms $T_0$, $T_1$, $T_2$ grade how points can be distinguished; metric spaces are Hausdorff.

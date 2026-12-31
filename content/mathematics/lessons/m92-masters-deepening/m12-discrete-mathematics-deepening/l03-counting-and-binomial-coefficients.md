# Counting: Permutations, Combinations, and Generating Functions

Counting finite sets is combinatorics' core: multiplication and addition principles, permutations and combinations, binomial and multinomial coefficients, stars and bars, inclusion-exclusion, and generating functions converting counting recurrences into algebra. This lesson builds enumerative combinatorics from principles to generating functions.

The multiplication principle counts sequential choices; addition counts disjoint cases. Permutations of $n$ distinct objects: $n!$. Arrangements of $k$ from $n$: $P(n, k) = n! / (n - k)!$. Combinations $\binom{n}{k} = \frac{n!}{k! (n - k)!}$ choose unordered subsets. Binomial theorem $(1 + x)^n = \sum_k \binom{n}{k} x^k$ encodes subset counts. Multinomial coefficients $\frac{n!}{k_1! \cdots k_r!}$ split into labeled groups. Stars and bars: solutions to $x_1 + \cdots + x_r = n$ in nonnegative integers number $\binom{n + r - 1}{r - 1}$.

Inclusion-exclusion counts unions by alternating intersections: $|\bigcup A_i| = \sum |A_i| - \sum |A_i \cap A_j| + \cdots$. Derangements — permutations with no fixed points — come from it: $!n = n! \sum_{k=0}^{n} (-1)^k / k! \approx n! / e$. Pigeonhole principles lower-bound collisions. Catalan numbers $\frac{1}{n + 1} \binom{2n}{n}$ count Dyck paths, binary trees, parenthesizations, triangulations — one sequence, many bijections, each bijection a proof.

Ordinary generating functions $A(x) = \sum a_n x^n$ turn convolution recurrences into products: Fibonacci $F(x) = x / (1 - x - x^2)$, coefficient extraction by partial fractions giving Binet's formula. Exponential generating functions $\sum a_n x^n / n!$ suit labeled structures: permutations have EGF $1 / (1 - x)$, and sets of sets exponentiate, $e^{e^x - 1}$ counting Bell numbers. Asymptotic enumeration: saddle-point and singularity analysis extract $a_n \sim C \rho^{-n} n^{\alpha}$ from dominant singularities — analytic combinatorics in Flajolet's form, with probabilistic combinatorics (random mappings, random graphs) as neighbor.

Exponential generating functions deserve their combinatorial semantics: labeled structures $\mathcal{A}$ with EGF $A(x)$ multiply under labeled product, sets of components exponentiate, pointing $\Theta = x \frac{d}{dx}$ marks atoms. Species theory — Joyal's combinatorial species — makes these operations functorial, cycle index sums refining to group actions by symmetry: Pólya enumeration counts colorings up to rotation by averaging fixed points over Burnside, falling directly out of species substitution. Necklace and molecule isomer counting from the algebra module's Burnside discussion are this lesson's EGFs meeting group actions.

Probabilistic combinatorics counts by sampling: random mappings, random permutations' cycle statistics, random graphs' thresholds — phase transitions where properties flip at critical densities, Erdős-Rényi evolution $G(n, p)$ with $p = c/n$ revealing giant components at $c = 1$. Second-moment and first-moment methods bound existence; Talagrand concentration sharpens. Analytic combinatorics and probabilistic combinatorics are the two asymptotic cultures of enumeration, both industrialized in algorithm analysis: expected quicksort costs, hash table load distributions, and randomized data structures are their applied faces.

Bijections remain combinatorics' proof gold standard: formal power series can prove identities that no bijection explains — the integrality of binomial transforms, $q$-analogues like Gaussian binomial coefficients counting subspaces over finite fields with $q$ a prime power, their $q \to 1$ limits recovering ordinary counts. Algebraic combinatorics lives on this border between counting and structure.

Analytic combinatorics completes the arc from enumeration to asymptotics: singularity analysis reads growth from generating function poles and branch points, transfer theorems converting local singular expansions into coefficient asymptotics with error bounds. The workflow — specify the class, translate to equations, solve for the generating function, locate singularities, extract asymptotics — is now algorithmic.

For practice, students should prove the binomial theorem by counting subsets of each size. They should derive derangements $!n$ by inclusion-exclusion and compute $!4 = 9$ both ways. Finally, they should find the generating function for the recurrence $a_n = 3 a_{n-1} - 2 a_{n-2}$ with $a_0 = 1$, $a_1 = 3$, and extract $a_n = 2^n + 1$ by partial fractions, verifying $n = 2$.

## Key ideas
- Multiplication and addition principles; permutations $P(n,k)$, combinations $\binom{n}{k}$.
- Binomial theorem counts subsets; stars and bars counts compositions.
- Inclusion-exclusion alternates intersections; derangements fall out.
- Catalan structures unify trees, paths, and triangulations bijectively.
- Generating functions algebraize recurrences; singularity analysis gives asymptotics.

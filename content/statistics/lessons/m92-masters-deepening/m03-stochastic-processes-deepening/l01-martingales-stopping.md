# Martingales and Optional Stopping

Martingales are fair game processes whose conditional expectation given the past equals current value, and optional stopping theorems determine when gambling strategies can or cannot beat fairness in expected terms. This lesson develops filtration adapted processes formalizing information arrival, martingale convergence guaranteeing almost sure limits under integrability, and optional stopping conditions separating legitimate stopping times from doubling strategies that appear to cheat. Students finish by explaining why a betting system cannot convert a fair game into guaranteed profit, and how martingale proofs streamline strong law arguments.

A filtration is an increasing sequence of sigma algebras representing information available at each time. Adapted processes are measurable with respect to current information, while martingales satisfy conditional expectation of future equals present almost surely. Random walks, centered sums of independent variables, and likelihood ratios under changed measures all furnish examples. Submartingales with inequality replace equality for one sided fair games such as nonnegative wealth processes. Doob decomposition splits adapted processes into martingale plus predictable compensator, the workhorse representation behind stochastic calculus and empirical process theory alike.

Optional stopping asks whether E X tau equals E X zero for stopping times tau. Bounded stopping times always qualify under integrability, while unbounded times need uniform integrability or bounded increments conditions. The doubling strategy exposing the gap bets escalating stakes after losses on a fair coin: it wins one dollar almost surely eventually, yet expected value stays zero because rare catastrophic losses balance certain small gains, and credit constraints make the strategy physically impossible. Wald equations for Poisson processes and Wald identities for random walks are optional stopping corollaries practitioners use through verification conditions rather than slogans.

Martingale convergence theorems anchor strong laws. L1 bounded martingales converge almost surely and in L1, underpinning proofs of the strong law of large numbers through truncation arguments on martingale difference sequences. Upcrossing lemmas control oscillation counts, converting submartingale inequalities into convergence. Azuma Hoeffding concentration bounds martingale tail probabilities by increment sizes, powering online learning regret analyses. Likelihood ratio martingales underpin sequential testing theory, where stopping boundaries derive from martingale maximal inequalities. Each application converts conditional fairness into global guarantees.

Uniform integrability separates true martingales from local martingales. Processes satisfying martingale property only locally can be strict local martingales whose expectations grow or shrink over time, phenomena pricing models discovered through bubble examples where discounted asset prices fail martingale properties under equivalent measures. Ville's maximal inequality bounds excursion probabilities for nonnegative supermartingales without integrability side conditions, powering sequential e value constructions in modern testing. Stopping theory therefore always audits integrability class before quoting expectation preservation, the technical habit separating theorem applications from gambling fallacies.

Students should define filtrations and adapted processes formalizing information flow. Students should prove martingale property preservation through conditional expectation calculations. Students should apply optional stopping under boundedness and integrability conditions precisely. Students should explain doubling strategy limits through expected value conservation. Students should distinguish strict local martingales from true martingales through integrability.

Students should check that martingale increments have zero conditional means. Students should verify that bounded stopping times preserve expectations. Students should confirm that doubling losses remain integrable only with unbounded credit. Students should recheck convergence under L1 boundedness assumptions. Students should examine upcrossing counts controlling oscillation. Students should test whether Azuma bounds match simulated tail frequencies. Students should sanity check Wald identities on Poisson collectives.

Students should apply these mechanisms to a sequential clinical trial monitoring plan. They should separate optional stopping validity from peeking inflation of error rates. They should verify predictions against alpha spending simulations. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram filtration information growth over a betting process. They should calculate optional stopping expectations for bounded strategies. Finally, they should explain why fair games resist guaranteed profit systems.

## Key ideas

- Filtrations formalize information arriving over time.
- Martingales are fair conditional expectation processes.
- Optional stopping needs boundedness or integrability conditions.
- Doubling strategies trade certain gains for catastrophic tails.
- Convergence theorems anchor strong laws and concentration.

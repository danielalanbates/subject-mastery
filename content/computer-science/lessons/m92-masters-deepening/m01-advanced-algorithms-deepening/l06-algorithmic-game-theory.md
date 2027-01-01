# Algorithmic Game Theory and Mechanism Design

When algorithms allocate resources among strategic agents who respond to rules, optimization merges with game theory: mechanisms must elicit truthful behavior while approximating efficiency. This lesson develops how VCG mechanisms achieve truthfulness through externality pricing, how Nash equilibria and price of anarchy measure self interested inefficiency, and how auction design turned theory into spectrum and advertising markets. Students finish by explaining why the second price auction makes honest bidding dominant, and why selfish routing can double congestion costs even under optimal equilibria.

Mechanism design reverses the usual direction: specify desired outcomes, then design rules making honesty the best strategy. Clarke pivot payments in Vickrey Clarke Groves mechanisms charge each participant the harm their presence imposes on others, aligning private incentives with social welfare maximization. Second price auctions are the special case everyone knows: bidding true value dominates because payment depends on the runner up bid, not your own. Combinatorial auctions extend the logic to bundles, where winner determination is NP hard and polynomial approximations must preserve incentive guarantees approximately. Market deployments from spectrum sales to ad exchanges validated theory at national scale.

Equilibrium analysis prices selfishness. Price of anarchy bounds equilibrium cost against social optimum: selfish routing on networks with linear latencies costs at most four thirds of optimal, while polynomial latencies degrade bounds through smoothness arguments. Braess paradox shows adding a road can worsen equilibrium travel times for everyone, a network effect designers must anticipate. Best response dynamics and no regret learning converge toward coarse correlated equilibria in repeated play, connecting learning theory to market stability. Mechanism design plus equilibrium analysis together predict deployed system behavior where agents adapt to rules.

Approximation meets incentives in algorithmic mechanism design proper. Truthful polynomial mechanisms for scheduling and facility location achieve approximation ratios while preserving dominant strategies, sometimes at worse ratios than unincentivized optimization allows. Myerson optimal auction theory characterizes revenue maximizing rules under distributional assumptions, foundational for online advertising ranking. Computational considerations of agent rationality, from polynomial time equilibrium computation to communication complexity, bound which mechanisms are implementable at all. Theory that ignores computation designs auctions nobody can run.

Deployed ad markets illustrate theory meeting compromise. Generalized second price auctions rank ads by bid times quality score and charge the minimum beating the next rank, a rule search engines adopted for revenue and simplicity although it lacks full truthfulness. VCG position auctions remain the theoretical benchmark, and their practical revenue and bidder experience differences against generalized second price remain debated with evidence from both directions. Market designers therefore trade incentive purity against robustness to budgets, entry, and advertiser heterogeneity that textbook models omit.

Students should derive VCG pivot payments aligning incentives with welfare externalities. Students should explain second price dominance through payment independence from own bid. Students should trace price of anarchy bounds for selfish routing smoothness arguments. Students should contrast incentive preserving approximation ratios against unconstrained optimization ratios. Students should explain generalized second price deployment compromises against VCG benchmarks.

Students should check that VCG payments equal externalities imposed on others. Students should verify that overbidding in second price auctions never improves outcomes. Students should confirm that Braess additions worsen equilibrium costs measurably. Students should recheck smoothness bounds predicting price of anarchy constants. Students should examine equilibrium computation complexity in mechanism implementability. Students should test whether no regret learning converges to stable play empirically. Students should sanity check auction revenue predictions against deployed market outcomes.

Students should apply these mechanisms to a cloud spot market design. They should separate incentive compatibility failures from efficiency losses in market inefficiency. They should verify predictions against bidding behavior measurements. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram a second price auction with dominant strategy reasoning. They should calculate VCG payments for a three bidder allocation. Finally, they should explain why selfish equilibrium can double social cost.

## Key ideas

- Pivot payments price the externalities agents impose.
- Second price rules make honesty dominant strategy.
- Selfish equilibrium inefficiency is bounded by smoothness.
- Added capacity can worsen equilibrium outcomes paradoxically.
- Implementable mechanisms must respect computation limits.

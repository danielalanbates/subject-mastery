# Online Algorithms and Competitive Analysis

Online algorithms decide without seeing the future, committing to choices as requests arrive, and competitive analysis grades them against the clairvoyant optimum that knew everything in advance. This lesson develops how competitive ratios bound worst case behavior, how paging and ski rental expose the classic tradeoffs, and how randomization and advice improve guarantees when the future cooperates partially. Students finish by explaining why marking the least recently used page is provably near optimal, and why no deterministic online algorithm can match a fortune teller beyond a factor of two in the simplest rental problem.

The competitive framework normalizes by an optimal offline adversary. An algorithm is c competitive when its cost on every input stays within factor c of the best offline cost plus a constant. Deterministic paging exhibits the theory cleanly: least recently used eviction is optimal among deterministic online algorithms by the marking equivalence argument, yet any deterministic pager still faults proportionally more than offline optimum on adversarial sequences. Randomized marking algorithms improve the expected competitive ratio from linear in cache size to logarithmic in cache size, showing that coins help precisely where determinism is cornered.

Ski rental compresses the dilemma into one decision. Renting daily versus buying outright, without knowing trip length, forces a break even gamble. The optimal deterministic strategy buys on the day equal to purchase price, guaranteeing factor two competitiveness, and no deterministic strategy beats it. Randomized strategies mix purchase times by an exponential distribution, improving the worst case ratio toward e over e minus one, about 1.58. The pair of results teaches the general lesson: randomization buys measurable insurance where deterministic commitment is exploitable by adversaries.

Advice and prediction soften the online constraint modernly. Algorithms augmented with predictions of unknown input, from cache reuse distances to traffic forecasts, trade consistency under correct predictions against robustness under wrong ones. Learning augmented paging and scheduling results set Pareto frontiers between the two metrics, letting system designers buy partial foresight at quantified worst case prices. Secretaries, matching, and ad allocation online problems extend the framework to modern platforms. Competitive analysis remains the grading language because it prices ignorance honestly instead of averaging it away.

The secretary problem is the framework's most quoted parable. Interviewing candidates in random order and hiring irrevocably, the optimal strategy observes the first thirty seven percent of applicants, then hires the first candidate beating all observed, succeeding with probability near one over e. No strategy does better in the worst case, a result proved by exchange arguments over stopping thresholds. Online matching generalizes the parable to allocation at platform scale, where greedy matching still guarantees half of optimal offline weight and balance constraints improve constants under known distributional assumptions.

Students should define competitive ratio against optimal offline cost plus additive constants. Students should explain marking equivalence proving deterministic paging optimality. Students should contrast deterministic ski rental factor two against randomized purchase distributions. Students should explain consistency robustness tradeoffs for prediction augmented algorithms. Students should derive the secretary stopping threshold from success probability optimization.

Students should check that adversarial sequences force deterministic paging faults proportionally. Students should verify that randomized marking improves expected competitive ratios measurably. Students should confirm that break even purchase timing achieves the deterministic bound. Students should recheck exponential mixing distributions minimizing worst case rental cost. Students should examine prediction error effects on augmented algorithm guarantees. Students should test whether advice bits improve ratios as theory predicts. Students should sanity check competitive claims against brute force offline optima on small inputs.

Students should apply these mechanisms to a cloud autoscaling policy. They should separate provisioning gamble costs from prediction quality in policy performance. They should verify predictions against trace replays with known futures. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram ski rental cost curves for deterministic and randomized strategies. They should calculate competitive ratios from stated purchase and rental prices. Finally, they should explain why no online algorithm can promise offline optimality.

## Key ideas

- Competitive ratio grades online cost against clairvoyant optimum.
- Marking arguments prove paging optimality bounds.
- Ski rental prices the buy or wait gamble exactly.
- Randomization improves worst case ratios measurably.
- Predictions trade consistency against robustness explicitly.

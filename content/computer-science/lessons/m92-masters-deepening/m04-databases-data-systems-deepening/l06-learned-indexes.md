# Learned Indexes and AI Assisted Databases

Learned indexes replace hand designed B tree structures with predictive models that approximate key positions, turning search into model inference plus local correction. This lesson develops how recursive model indexes predict positions within bounded error, how learned Bloom filters trade false positive rates against model size, and how AI assisted components extend from indexes to cardinality estimation and tuning advisors. Students finish by explaining why a model that predicts positions still needs guarantees B trees give free, and where learned components fail distributions they never trained on.

A learned index trains a model, often a piecewise linear or recursive neural structure, mapping keys to approximate ranks in sorted order. Lookup predicts position, then searches the neighborhood bounded by the model's maximum error, correcting residual displacement locally. Error bounds make correctness absolute while performance depends on model quality: CDF shifting workloads degrade predictions toward B tree behavior gracefully if fallback search remains. Training data weight recent distributions, with retraining triggers when prediction errors exceed thresholds monitored in production. The data structure becomes a maintained statistical artifact rather than a fixed algorithm.

Learned Bloom filters substitute model predictions for bit arrays in membership testing. The model classifies keys it believes present, deferring uncertain region queries to a backup filter sized for residual false positives. Model memorization of training keys with generalization gaps for unseen keys sets achievable false positive rates below classical filters at equal memory. Distribution shift between training keys and query keys is the standing hazard, mitigated by fallback sizing and retraining pipelines. Membership structures inside large scale storage engines adopted learned variants cautiously for exactly this reason.

AI assistance extends beyond indexes into optimizer components. Neural cardinality estimators predict join selectivities from query features and data samples, capturing correlations histograms miss. Reinforcement learned index advisors recommend physical designs from workload traces, occasionally discovering counterintuitive organizations outperforming DBA heuristics. Autonomous tuning loops adjust configuration parameters continuously against latency objectives, with guardrails reverting harmful changes. Each learned component imports training distribution assumptions into production paths, so monitoring, fallback, and rollback machinery counts as first class engineering rather than afterthought.

The PGM index made learned guarantees rigorous. Piecewise geometric models approximate the sorted key distribution with epsilon error bounds maintained dynamically under insertions, giving worst case search ranges independent of data distribution quality. RMI architectures cascade models from coarse root prediction to fine leaf models, trading prediction layers against error correction ranges. Benchmarks show learned structures winning on read heavy static datasets while B trees retain advantages under update churn, which is why production adoption concentrates in immutable segments and analytical stores first.

Students should explain learned index position prediction with bounded local correction search. Students should trace learned Bloom filter deferral to backup filters for uncertain keys. Students should contrast neural cardinality estimation against histogram correlation blindness. Students should explain distribution shift hazards requiring retraining and fallback machinery. Students should explain piecewise geometric models maintaining worst case error bounds dynamically.

Students should check that maximum prediction error bounds local search ranges. Students should verify that distribution shift degrades model accuracy measurably. Students should confirm that backup filters preserve false positive guarantees. Students should recheck retraining triggers against monitored error thresholds. Students should examine advisor recommendations against manual tuning baselines. Students should test whether guarded tuning loops revert harmful changes automatically. Students should sanity check learned estimates against exact counts on validation queries.

Students should apply these mechanisms to a storage engine upgrade proposal. They should separate prediction accuracy gains from operational retraining costs. They should verify predictions against shadow deployment comparisons. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram recursive learned index prediction through model layers. They should calculate search range from stated maximum error bounds. Finally, they should explain why learned indexes still need correctness fallbacks.

## Key ideas

- Models predict key positions within bounded error.
- Local correction restores exactness after prediction.
- Learned filters defer uncertainty to backup structures.
- Distribution shift degrades learned components silently.
- Fallbacks and retraining are first class requirements.

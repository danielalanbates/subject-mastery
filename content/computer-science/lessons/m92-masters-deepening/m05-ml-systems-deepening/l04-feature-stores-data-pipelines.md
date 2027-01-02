# Feature Stores and ML Data Pipelines

Feature stores serve consistent training and serving features from shared definitions, preventing train serve skew where offline training values diverge from online prediction inputs. This lesson develops offline stores for historical point in time correct joins against online low latency serving stores, transformation consistency through shared code paths, and monitoring drift between training and production feature distributions. Students finish by explaining why leakage free historical joins matter more than storage technology, and how feature definitions become organizational interfaces teams negotiate.

Point in time correctness governs training data construction. Feature values must reflect only information available at prediction timestamps, joins using event times rather than ingestion times preventing future leakage into training rows. Offline stores backed by lakehouse tables compute historical features through batch jobs over event logs with temporal joins expressed declaratively. Online stores materialize latest feature values into key value serving planes optimized for millisecond lookups. Dual write pipelines keep stores converged with lag tolerances monitoring freshness service levels. Backfills recompute historical features when definitions change, versioning travels with feature metadata.

Shared transformation code eliminates skew by construction. Feature definitions registered once compile to batch spark jobs and streaming processors emitting identical semantics. Unit tests compare offline and online outputs on sampled entities continuously. Schema registries enforce compatibility rules as feature types evolve. Ownership models assign feature stewards accountable for definitions downstream training teams consume, catalogs documenting freshness, lineage, and quality metrics. Feature stores thus become data governance artifacts as much as serving infrastructure.

Monitoring closes the loop operationally. Feature drift detection compares production distributions against training references detecting pipeline breakages and genuine population shifts separately through pipeline lineage checks. Point-in-time join bugs historically inflated offline metrics until online performance collapsed, incidents motivating store architectures. Label pipelines joining delayed outcomes to prediction logs complete training data freshness cycles. Cost accounting tracks storage replication across offline and online planes against reuse counts justifying platform investment to finance reviews. Reuse counts per feature then decide which definitions merit online materialization at all.

Streaming feature computation maintains rolling aggregates with bounded state. Windowed counts, decaying averages, and sketch based distinct counts update incrementally per event, emitted into online stores at frequencies latency budgets dictate. Exactly once stream processing semantics through checkpointed state protect aggregates against replay double counting after failures. Retention windows determine historical depth for rolling features, storage costs against model reliance on stale aggregates expanding review scopes each definition change triggers.

Students should construct point in time joins preventing future information leakage in training data. Students should trace dual store materialization from batch history to online serving values. Students should explain shared transformation code eliminating train serve skew. Students should monitor feature drift separating pipeline failures from population shifts. Students should explain streaming aggregates maintaining rolling windows incrementally.

Students should check that temporal joins exclude events after prediction timestamps. Students should verify that offline online values agree on sampled entities. Students should confirm that freshness lags stay within service level bounds. Students should recheck backfill recomputation after definition changes. Students should examine schema compatibility enforcement across feature versions. Students should test whether drift alarms distinguish breakage from genuine shifts. Students should sanity check training metrics against online performance after store introduction.

Students should apply these mechanisms to a fraud model retraining incident review. They should separate leakage inflated validation from genuine model degradation in metric gaps. They should verify predictions against point in time audit queries. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram batch and streaming flows into offline and online stores. They should calculate leakage exposure windows from join timestamp choices. Finally, they should explain why shared definitions prevent skew.

## Key ideas

- Point in time joins prevent future leakage into training rows.
- Dual stores serve history offline and freshness online.
- Shared transformations compile identical semantics everywhere.
- Drift monitoring separates pipeline breakage from population shift.
- Feature definitions become governed organizational interfaces.

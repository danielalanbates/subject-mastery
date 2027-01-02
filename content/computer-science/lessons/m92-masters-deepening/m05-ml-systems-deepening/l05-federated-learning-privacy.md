# Federated Learning and Privacy

Federated learning trains models across devices holding data locally, exchanging parameter updates instead of raw records under protocols for aggregation, personalization, and privacy accounting. This lesson develops FedAvg averaging client updates against non identically distributed data challenges, secure aggregation shielding individual updates cryptographically, and differential privacy budgets composing across federated rounds. Students finish by explaining why local training preserves data residency without guaranteeing privacy, and how client heterogeneity shapes convergence analyses.

Federated averaging cycles local SGD epochs on each client, server averaging parameter deltas weighted by sample counts. Statistical heterogeneity across clients, label distribution skew dominating practical difficulty, slows convergence and biases global models toward majority populations. Personalization methods fine tune global models per client or cluster clients by similarity mitigating heterogeneity at deployment complexity costs. Communication efficiency via update compression, sparsification, and quantization trades convergence speed against bandwidth budgets mobile fleets constrain. Availability sampling random subsets per round introduces participation bias careful weighting schemes correct. Client weighting by reported sample counts itself requires verification safeguards against strategic misreporting in adversarial settings.

Secure aggregation protocols sum client updates inside cryptographic masks cancelling in aggregate, server learning only sums never individual contributions. Threshold secret sharing tolerates dropout below privacy thresholds, protocols scaling to thousands of clients per round in production keyboard prediction deployments. Differential privacy adds calibrated noise to aggregates bounding membership inference from released models, privacy budgets composing across rounds tracked in Renyi accountants from statistics deepening. Local differential privacy at device level protects against server adversaries at substantial utility costs deployed telemetry systems accept for simple statistics.

Byzantine robustness intersects privacy protections uncomfortably. Robust aggregation rules excluding outlier updates conflict secure aggregation hiding individual vectors from inspection, median and trimmed mean aggregators requiring plaintext access secure protocols deny. Poisoning attacks by compromised clients degrade global models when robust filtering weakens. Production systems balance participation weighting, anomaly detection on aggregate statistics, and client attestation checks. Federated learning therefore solves data residency and centralization risks while importing distributed trust problems classical datacenter training never faced.

Cross silo and cross device federations impose different operating regimes. Cross silo collaborations among hospitals or banks involve few clients with large datasets, reliable participation, and contractual governance coordinating rounds. Cross device fleets involve millions of phones with intermittent charging connectivity constraints dictating round eligibility windows and dropout tolerant protocols. Algorithm choices follow regime: silo settings tolerate richer secure computations jointly while device settings prioritize communication frugality and statistical efficiency under sampling randomness.

Students should trace FedAvg local epochs through server weighted averaging rounds. Students should explain secure aggregation masks cancelling leaving only sums visible. Students should derive differential privacy composition across federated communication rounds. Students should analyze heterogeneity slowing convergence under non identical client distributions. Students should contrast cross silo governance against cross device fleet constraints.

Students should check that local data never leaves devices in federated protocols. Students should verify that secure sums match plaintext aggregates exactly. Students should confirm that privacy budgets deplete measurably across rounds. Students should recheck personalization gains against global model baselines per client. Students should examine dropout tolerance thresholds in secure aggregation protocols. Students should test whether robust aggregation conflicts with secure masking requirements. Students should sanity check convergence against centralized training on pooled benchmarks.

Students should apply these mechanisms to a hospital consortium model proposal. They should separate data residency benefits from privacy guarantee claims in regulatory review. They should verify predictions against aggregation leakage audits. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram FedAvg rounds across sampled clients. They should calculate privacy budget composition over stated rounds. Finally, they should explain why locality alone does not prove privacy.

## Key ideas

- Local training exchanges updates instead of raw records.
- Federated averaging weights client deltas by sample counts.
- Secure aggregation reveals only sums to servers.
- Differential privacy budgets compose across rounds.
- Heterogeneity biases global models toward majority clients.

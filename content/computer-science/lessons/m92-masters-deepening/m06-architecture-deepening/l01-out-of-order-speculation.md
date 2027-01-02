# Out of Order Execution and Speculation

Out of order processors execute instructions as operands become ready rather than program order, speculatively assuming branch outcomes and memory dependencies, converting latency stalls into parallel work. This lesson develops reorder buffers preserving in order retirement semantics while execution reorders, branch predictors learning correlated histories reaching high nineties accuracy, and speculation recovery squashing wrong path work through checkpoint rollback. Students finish by explaining why retirement order matters more than execution order, and how speculation windows sized by buffer capacity decide attainable instruction level parallelism.

Programmers expose parallelism compilers cannot always exploit statically through control dependencies and pointer aliasing uncertainty. Hardware scoreboarding tracks operand readiness dynamically, reservation stations issue operations when inputs arrive regardless of program sequence. Reorder buffers hold speculative results until commit, squashing entire windows on branch mispredictions or memory faults. Load store queues disambiguate memory ordering speculatively, replaying dependent loads when aliasing proves predictions wrong. Little's law bounds the committed instruction rate above by window size divided by memory latency, which processors exploit by buffering hundreds of instructions in flight.

Branch prediction reaches accuracy scaling with history lengths and predictor structures. Two level adaptive predictors index tables by correlated global and local histories, perceptron predictors learn weighted history sums resembling neural inference. Return stacks predict subroutine returns separately. Misprediction penalties near fifteen to twenty cycles price accuracy directly into pipeline performance, hard to predict indirect branches through retpoline mitigations after Spectre disclosures treated in security lessons later. Loop exit predictions and confidence estimators gate speculation depth adaptively.

Speculation interacts with security after side-channel disclosures reshaped microarchitecture trust assumptions. Transient execution leaks architectural state through cache timing even when squashed correct path semantics conceal results. Mitigations partition predictor state, fence speculation at boundaries, and disable simultaneous multithreading sharing in sensitive contexts at performance costs quantified per deployment. Verification of speculative semantics through hardware model checking and formal processor verification projects now treat transient execution behavior as specification content. Processor design thus balances parallelism exploitation under adversarial observation models traditional correctness ignored entirely.

Simultaneous multithreading shares core resources among hardware threads. Partitioned fetch and decode stages interleave instruction streams hiding stall latencies one thread exposes, utilization gains tempered by shared cache and bandwidth contention. Resource partitioning policies balancing fairness against throughput decide thread co scheduling quality in cloud deployments. Security boundaries weakened by shared predictors and buffers motivated core disabling recommendations for sensitive tenants, performance security tradeoffs priced per workload class in cloud catalogs.

Students should explain reorder buffer commit ordering preserving sequential semantics. Students should trace reservation station issue on operand readiness out of program order. Students should derive window size bounds against memory latency hiding capacity. Students should analyze branch predictor accuracy priced in misprediction cycles. Students should explain simultaneous multithreading resource sharing gains and contention costs.

Students should check that speculative results squash cleanly on mispredictions. Students should verify that store to load forwarding resolves dependences timely. Students should confirm that predictor tables train on correlated histories adaptively. Students should recheck load queue replays correcting aliasing mistakes. Students should examine transient leakage channels through cache timing measurements. Students should test whether confidence gating improves speculation efficiency. Students should sanity check instructions per cycle against window latency models.

Students should apply these mechanisms to a server processor selection evaluation. They should separate speculation window benefits from mitigations costs in performance forecasts. They should verify predictions against benchmark suites with predictor sensitive workloads. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram reorder buffer allocation commit and squash flows. They should calculate attainable parallelism from window sizes and latencies. Finally, they should explain why retirement order defines correctness.

## Key ideas

- Reservation stations issue operations when operands ready.
- Reorder buffers commit speculatively executed results in order.
- Branch predictors learn correlated histories adaptively.
- Load queues speculate on memory disambiguation outcomes.
- Transient execution leaks through timing side channels.

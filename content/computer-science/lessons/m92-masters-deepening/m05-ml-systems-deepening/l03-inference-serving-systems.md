# Inference Serving Systems

Inference serving systems execute trained models under latency and throughput constraints, batching requests, managing KV caches, and scheduling continuous batches through transformer decoding steps. This lesson develops dynamic batching tradeoffs between latency percentiles and throughput, KV cache paging admitting long context serving on fixed memory, and speculative decoding accelerating autoregressive generation with draft model verification. Students finish by explaining why batching helps throughput while hurting tail latency, and how cache memory becomes the binding serving constraint at scale.

Serving objectives split into latency percentiles for interactive use and throughput per accelerator dollar for batch workloads. Dynamic batching collects requests arriving within short windows into joint forward passes, amortizing weight reads across sequence positions. Continuous batching in language model serving iterates token generation steps admitting new requests per iteration rather than per batch, utilization smoothing against variable output lengths. Admission control sheds load beyond latency budgets preserving tail percentiles for admitted traffic. Autoscaling replicas by queue depth signals reacts slower than burst arrivals, overprovisioning margins priced into serving costs.

KV cache memory dominates long context serving economics. Attention keys and values per token per layer accumulate linearly with sequence length, paging schemes allocating blocks on demand analogous to virtual memory to reduce fragmentation waste. Prefix caching reuses computed KV blocks shared across prompts with common prefixes in chat and retrieval augmentation workloads. Quantized KV caches compress precision at accuracy costs measurable per task. Eviction policies under memory pressure trade recomputation against latency spikes systems monitor through cache hit telemetry.

Speculative decoding drafts tokens with cheap models verifying proposals in parallel through large model forwards. Acceptance rates governed by draft quality determine speedup, verification forwards costing one large pass per block regardless accepted count. Tree attention variants verify branching draft structures increasing acceptance per pass. Distillation trained draft models and self speculative layers inside single models reduce serving fleet complexity. Structured generation constraints guaranteeing JSON validity during decoding add masking overheads grammar engines manage per token.

Disaggregated serving separates prefill from decoding physically. Prompt processing phases saturate compute while token generation phases saturate memory bandwidth, colocation interfering through shared scheduling resources. Disaggregated serving clusters route prefill workers producing KV caches transferred to decode workers generating tokens at memory-optimal batch sizes. Transfer bandwidth for KV state between phases prices the separation, deployments adopting it where interference savings exceed transfer costs at production prompt distributions. Prefill decode ratios then become capacity planning parameters tuned per workload mix.

Students should balance dynamic batching windows against tail latency budgets operationally. Students should trace continuous batching iteration admission in language model serving. Students should explain KV cache paging allocating blocks against fragmentation. Students should derive speculative decoding speedups from draft acceptance rates. Students should explain prefill decode disaggregation separating compute and bandwidth phases.

Students should check that batching windows saturate accelerator utilization measurably. Students should verify that admission control preserves tail latency under overload. Students should confirm that prefix cache hits reduce prefill recomputation. Students should recheck KV quantization accuracy losses per task. Students should examine speculative acceptance rates against draft model quality. Students should test whether grammar masking overheads bound generation throughput. Students should sanity check serving costs against tokens per accelerator hour benchmarks.

Students should apply these mechanisms to a chat service capacity plan. They should separate cache memory constraints from compute constraints in scaling forecasts. They should verify predictions against load test latency distributions. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram continuous batching iterations with admissions and completions. They should calculate KV cache requirements from stated context lengths. Finally, they should explain why cache memory binds long context serving.

## Key ideas

- Batching amortizes weight reads against latency costs.
- Continuous batching admits requests per decoding iteration.
- KV paging manages fragmentation under context growth.
- Prefix reuse skips recomputation for shared prompts.
- Speculative decoding verifies drafts in parallel passes.

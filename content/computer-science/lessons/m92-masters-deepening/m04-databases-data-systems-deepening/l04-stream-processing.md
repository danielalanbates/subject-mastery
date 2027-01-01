# Stream Processing and Complex Event Detection

Stream processors evaluate continuous queries over unbounded event sequences, maintaining windows, joins, and pattern detections whose state grows with event rate and window width. This lesson develops windowing semantics with tumbling, sliding, and session windows over event time against processing time, watermarking that balances completeness against latency in out of order streams, and exactly once state management through checkpointed operator state. Students finish by explaining why late events force a choice between stall and approximate answers, and how pattern queries over event sequences differ from relational joins.

Windowing bounds infinite streams into queryable frames. Tumbling windows partition time into fixed buckets for per interval aggregation, sliding windows advance by smaller steps for continuously updated views, and session windows group bursts separated by inactivity gaps. Event time semantics assign events to windows by their occurrence timestamps rather than arrival, correcting for network delay and buffering skew. Watermarks declare event time progress bounds, releasing window results when completeness likelihood justifies output. Allowed lateness retains expired state to absorb tardy events before final emission, trading memory against correction windows.

State management decides cost and correctness together. Checkpoint barriers snapshot operator state periodically into fault tolerant storage, letting failures restore exactly once output semantics through two phase commit sinks. Changelog streaming replicates state transitions as topics for downstream consumers. Keyed state partitioned by entity keys scales horizontally until hot keys concentrate load asymmetrically. Window state eviction bounds memory for infinite streams while session state grows with the longest session duration the application tolerates. Backpressure propagates from slow operators through credits, shedding or spilling state under overload rather than failing hard.

Complex event processing matches patterns over sequences. Pattern languages express absence within windows, sequences with temporal constraints, and repeated events, compiled into automata consuming streams incrementally. Fraud detection, intrusion response, and manufacturing anomaly rules all instantiate this pattern form. Joins between streams require interval join windows buffering unmatched events, with state sized by window width times arrival rate on each side. Ordering guarantees weaken under parallelism, so deterministic pattern semantics demand event time sequencing per key before automaton evaluation.

Stream table duality organizes derived state elegantly. Every stream can be materialized as a table of latest values per key, and every table update emits a stream of changes, letting engineers incrementally maintain views as compacted logs. Materialized views over event topics support point lookups against stream derived state without separate serving stores, collapsing lambda architectures into kappa streaming pipelines. The duality disciplines design: choose keying and retention per materialized view, then downstream joins become table lookups against maintained state rather than repeated stream scans.

Students should explain tumbling sliding and session window semantics over event time bounds. Students should trace watermark progress releasing window results with bounded lateness. Students should contrast exactly once checkpoint recovery against at least once replay duplication. Students should explain pattern automata matching sequences incrementally over streams. Students should explain stream table duality materializing views as maintained state.

Students should check that event time assignment corrects arrival skew measurably. Students should verify that watermark lag trades completeness against emission latency. Students should confirm that checkpoint restore reproduces operator state exactly. Students should recheck session windows closing after inactivity gaps. Students should examine hot key concentration effects on state parallelism. Students should test whether interval join buffers bound state by window widths. Students should sanity check pattern detections against replayed event logs.

Students should apply these mechanisms to a fraud detection latency redesign. They should separate watermark delay costs from state checkpoint overheads in latency budgets. They should verify predictions against event time lag telemetry. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram watermark advancement through a tumbling window pipeline. They should calculate buffering state from arrival rate and window width. Finally, they should explain why late events force stall or approximation choices.

## Key ideas

- Windows bound infinite streams into queryable frames.
- Event time corrects arrival skew with watermarks.
- Allowed lateness trades memory against correction chances.
- Checkpoints restore exactly once semantics after failure.
- Pattern automata match sequences incrementally without joins.

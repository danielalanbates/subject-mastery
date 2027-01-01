# Streaming Algorithms and Sketching

Streaming algorithms process data in one pass with memory far smaller than the input, maintaining probabilistic sketches that answer frequency, distinct count, and heavy hitter queries approximately. This lesson develops how Count Sketch and Count Min structures estimate frequencies with error scaled to stream length, how HyperLogLog registers estimate distinct elements at kilobyte scale, and how lower bounds prove that exact answers need linear memory. Students finish by explaining why a billion element stream can fit its summary in a kilobyte, and why exact distinct counting is provably impossible in sublinear space.

The streaming model constrains what can be asked. Items arrive in unknown order, memory holds a few counters relative to universe size, and queries come at the end, so summaries must preserve answerable structure without storing the stream. Frequency estimation by hash functions achieves this: Count Sketch assigns each item a random signed bucket contribution, recovering estimates by median over independent tables with error proportional to stream length divided by table width. Count Min Sketch hashes items into minimum counters for point queries with one sided error, trading underestimation avoidance against memory for wide domains. Both structures compose under stream merges used in distributed aggregation.

Distinct counting exploits probabilistic bit patterns. Flajolet Martin registers record the longest run of leading zeros in hashed elements, whose maximum estimates distinct counts through the birthday paradox on hash values. HyperLogLog sharpens the estimator with many small registers and harmonic means, achieving two percent error with kilobyte memory at billion scale cardinalities, which is why production analytics embed it. MinHash sketches estimate set similarity by recording minimal hash values, powering document deduplication and near duplicate detection. Each sketch family inverts a different probabilistic statistic into a count.

Space lower bounds prove sketches are necessary, not merely clever. Exact frequency vector queries over adversarial streams need linearithmic space because summaries must distinguish exponentially many possible frequency vectors, although a single fixed point query needs only one counter. Distinct counting exactness fails similarly: small memory cannot track which of many elements appeared. Approximation error therefore scales gracefully while exactness demands storage proportional to the answer's information content. Systems design accepts sketch error budgets explicitly, monitoring merge behavior and hash quality as operational parameters.

Model variants complicate sketch design in practice. Turnstile streams allow deletions, breaking minimum based structures whose counters cannot decrease safely, while insertion only streams avoid the problem entirely. Sliding window queries expire old items, forcing expiration aware summaries with smooth histogram techniques that blend window sizes. Distributed streams merge sketches from shards periodically, so mergeability under addition becomes a required sketch property alongside accuracy, and linear sketches merge exactly through elementwise addition, while extremal sketches such as HyperLogLog also merge exactly through registerwise maxima, making both families safe for distributed aggregation.

Students should explain streaming model constraints of single pass limited memory query at end. Students should trace Count Sketch signed buckets recovering frequencies by median estimators. Students should contrast Count Min one sided error against Count Sketch two sided error. Students should explain HyperLogLog harmonic register estimation of distinct cardinalities. Students should contrast turnstile deletions against insertion only sketch validity.

Students should check that sketch width controls error proportionally to stream length. Students should verify that independent tables reduce median estimator variance measurably. Students should confirm that register maxima track logarithmic distinct counts. Students should recheck merge operations preserving sketch validity across shards. Students should examine hash independence requirements in sketch collision behavior. Students should test whether counter saturation bounds accuracy in long streams. Students should sanity check cardinality estimates against exact counts on validation samples.

Students should apply these mechanisms to a clickstream analytics redesign. They should separate memory budgets from accuracy requirements in sketch selection. They should verify predictions against sampled exact recounts. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram Count Sketch buckets with signs and medians for a small stream. They should calculate table width needed for a stated absolute error budget. Finally, they should explain why exact distinct counting needs linear space.

## Key ideas

- Streams force summaries far smaller than inputs.
- Signed hash buckets recover frequencies by medians.
- Counter minima answer point queries with one sided error.
- Register maxima estimate distinct counts probabilistically.
- Exact streaming answers provably need large memory.

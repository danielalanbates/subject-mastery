# String Algorithms and Suffix Structures

String algorithms turn text into searchable indexes: suffix arrays and trees organize every suffix of a string so that pattern queries become binary searches, while automata scan streams identifying motifs in linear time. This lesson develops how suffix array construction by induced sorting achieves linearithmic then linear bounds, how the Burrows Wheeler transform compresses text and accelerates matching through backward search, and how KMP failure functions eliminate backtracking during pattern scanning. Students finish by explaining why genome search engines index suffixes instead of scanning reads, and how one transform serves both compression and search.

Suffix arrays store starting positions of all suffixes in lexicographic order, so any pattern's occurrences form a contiguous interval locatable by binary search. Naive construction compares suffixes directly at quadratic cost, while prefix doubling sorts by increasing prefix lengths with counting sort, reaching n log n. SA induced sorting achieves linear time by classifying S and L type suffixes and inducing order from neighbors, the algorithm behind production suffix array construction. LCP arrays recording longest common prefixes between adjacent suffixes answer substring repetition queries and feed suffix tree traversals without expanding memory.

Suffix trees materialize the same information as a trie of suffixes compressed into edges, where each distinct substring corresponds to a path and each pattern search walks characters until mismatch. Suffix automata instead recognize all substrings of a string with linear states, the minimal deterministic automaton recognizing exactly the substrings of the string. Choice among structures trades query types: arrays economize memory, trees expose topology, automata answer substring occurrence existence in linear time. Genome assemblers and search engines pick per workload, often combining suffix arrays with sampled positions for cache efficiency.

The Burrows Wheeler transform sorts rotations of text and emits last characters, grouping equal contexts so runs compress dramatically for repetitive biological sequences. Backward search reconstructs pattern intervals by walking the transform with rank queries, matching reads against reference genomes without expanding an index of all suffixes explicitly. FM index implementations store the transform with sampled suffix positions, powering aligners that map billions of sequencing reads. Compression and search sharing one structure is the transform's distinctive elegance, exploited identically by bzip compression pipelines.

Automaton based scanning handles streaming pattern duties. Knuth Morris Pratt failure links fall back along the pattern prefix function on mismatch, guaranteeing linear time with small memory and no text rewind. Aho Corasick extends the construction to dictionaries of patterns, scanning network traffic against thousands of signatures in one pass. Boyer Moore heuristics skip ahead by bad character and good suffix rules for single pattern searches in large files. Each method attacks a different bottleneck in the same recurring problem family.

Students should explain suffix array intervals locating pattern occurrence ranges by binary search. Students should trace prefix doubling construction reaching n log n with counting sort. Students should contrast suffix tree topology traversal against suffix automaton substring recognition. Students should explain Burrows Wheeler backward search reconstructing pattern intervals from ranks.

Students should check that pattern occurrences occupy contiguous suffix array intervals. Students should verify that induced sorting classifies suffix types before ordering. Students should confirm that failure links scan text without backtracking. Students should recheck backward search intervals narrowing with each pattern character. Students should examine sampled positions trading memory against locate speed. Students should test whether transform runs predict compressibility of repetitive genomes. Students should sanity check automaton state counts against substring distinctness bounds.

Students should apply these mechanisms to a genome alignment pipeline choice. They should separate index memory budgets from query latency requirements in structure selection. They should verify predictions against benchmark mapping speeds. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram suffix array construction rounds by prefix doubling. They should calculate backward search interval updates for a short pattern. Finally, they should explain why indexed search beats scanning for genome scale queries.

## Key ideas

- Suffix order makes pattern occurrences contiguous intervals.
- Induced sorting builds suffix arrays in linear time.
- Automaton failure links scan without backtracking.
- Burrows Wheeler transform unifies compression and search.
- Sampled indexes trade memory against locate speed.

# Dependent Types in Practice

Dependent types let types mention values, so a vector type can carry its length and a function type can promise properties of its results, collapsing the distance between programs and their specifications. This lesson develops how dependent products express specifications like sorted lists and bounded buffers in types, how proof relevance and erasure decide what survives compilation, and where dependent types meet undecidable checking through definitional equality limits. Students finish by explaining why a function can return a proof that its output is sorted, and what price that guarantee charges at runtime and in proof effort.

A dependent product type binds a variable in the domain and uses it in the codomain, so types of later arguments and results depend on earlier values. Vector append has type taking a vector of length m and a vector of length n and returning length m plus n, with arithmetic in types checked by conversion. Sorted list insertion returns a list carrying a sortedness proof, so clients receive the invariant without runtime tests. Equality types indexed by pairs of terms make cast safety and transport principles expressible, with dependent elimination controlling proof relevance during compilation. Specification lives in signatures where conventional languages need separate assertion machinery.

Proof irrelevance and erasure govern runtime cost. Proof components marked irrelevant are erased before execution, so verified algorithms run at the speed of their computational parts. Prop and Type universes in proof assistants separate propositions erased by design from data retained, with extraction producing efficient code from verified developments. The engineering caveat is accidental retention: specifications accidentally placed in computational positions inflate runtime and memory. Discipline about universe placement is therefore a performance decision disguised as logic.

Checking dependent types strains decidability. Definitional equality must decide convertibility of types with embedded computation, terminating for well formed developments through normalization but slowing unpredictably on large proof terms. Universe levels, implicit arguments, and unification heuristics introduce elaboration failure modes unfamiliar to simply typed programmers. Proof assistants mitigate through bidirectional checking and explicit annotations, at the cost of migration effort from conventional languages. Decidable but potentially expensive conversion is the honest price list entry: guarantees strengthen while checking costs grow unpredictably at the margins.

Production proof assistants turned dependent types from theory into infrastructure. CompCert, a C compiler verified in Coq, carries functional correctness proofs through extraction to executable code, catching optimization bugs at rates conventional testing misses. Idris and Agda ecosystems host dependently typed programming with totality checking that rejects partial functions at compile time. Adoption friction concentrates in proof maintenance as specifications evolve, since changing a signature cascades proof obligations through dependent clients, a cost teams budget explicitly when correctness stakes justify it.

Students should construct dependent product signatures expressing length and sortedness invariants. Students should explain proof erasure removing proposition components from compiled code. Students should trace equality transport principles through indexed types safely. Students should contrast decidable but costly conversion checking against simply typed decidability. Students should explain verified compiler extraction as dependent types at production scale.

Students should check that vector append types compute result lengths from inputs. Students should verify that sorted insertion returns invariant carrying lists. Students should confirm that proof erasure leaves runtime behavior unchanged. Students should recheck universe placement effects on extraction size. Students should examine elaboration failures from unification ambiguity. Students should test whether specifications catch bugs conventional types miss. Students should sanity check conversion checking times on large proof terms.

Students should apply these mechanisms to a safety critical library API design. They should separate specification strength benefits from annotation burden costs. They should verify predictions against development and defect records. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram dependent signatures for length indexed vectors. They should calculate erased versus retained components in a verified sorting function. Finally, they should explain why types carrying values need conversion checking.

## Key ideas

- Dependent products let later types mention earlier values.
- Length and sortedness invariants live in signatures.
- Proof erasure removes propositions from compiled code.
- Universe placement decides runtime retention costs.
- Definitional equality keeps checking decidable at unpredictable cost.

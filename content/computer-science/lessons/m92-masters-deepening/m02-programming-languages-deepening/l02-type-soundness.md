# Type Soundness and Progress Preservation

Type soundness is the theorem that well typed programs cannot go wrong: every reachable configuration is either a value or can take another step safely. This lesson develops how progress and preservation lemmas combine into soundness by induction over execution, how canonical forms characterize values by type, and where soundness statements must weaken for effects, casts, and gradual typing. Students finish by explaining why a type error at runtime never arises in sound languages, and what exactly breaks when gradual casts enter the picture.

Progress says well typed expressions are values or reducible. Preservation says reduction preserves typing under the evolving environment and store typing. Induction over transition sequences combines both into soundness: starting well typed, every step lands in a well typed configuration that can proceed or has finished. Canonical forms lemmas invert typing on values, showing functions are closures and pairs are pairs. These three lemmas form the standard proof skeleton every new language feature must extend, with substitution and weakening lemmas as supporting infrastructure.

Soundness failures locate design flaws precisely. Unsafe casts, uninitialized state, and array bounds unchecked by types each void progress or preservation at identifiable proof steps, which is why proof guided language design rejects features mechanically unsound before implementation. Gradual typing inserts runtime casts at typed untyped boundaries, redefining soundness as blame correctness: casts either succeed consistently or blame the component violating its contract. Space and time overheads of cast machinery then become soundness engineering tradeoffs measured in elaborated term size.

Effects stress the canonical proof shape. Mutation extends typing with store well formedness that preservation must maintain across heap updates. Exceptions add stuck states that are acceptable outcomes rather than errors, weakening progress to progress modulo handled exceptions. Concurrency adds interfering threads whose steps preservation must tolerate under race guarantees. Each extension rewrites the soundness statement before reproving it, teaching designers to state guarantees in the vocabulary the extension actually maintains.

Stronger guarantees need stronger proofs. Logical relations define type membership by observable behavior across contexts, proving normalization, consistency, and representation independence that progress preservation alone cannot reach. Normalization theorems show every well typed term reduces to a value, excluding divergence entirely for total languages, a property proof assistants rely on when compiling logic to code. Parametricity from logical relations explains why polymorphic functions cannot inspect their type arguments, secure abstraction enforced by theorem rather than by convention. Proof engineering in assistants such as Coq encodes exactly these relations, making soundness arguments executable artifacts rather than paper claims.

Students should combine progress and preservation by induction into type soundness statements. Students should explain canonical forms inverting value typing structurally. Students should trace preservation obligations across store typing evolution under mutation. Students should contrast gradual blame correctness against classical soundness guarantees. Students should explain logical relations proving normalization beyond progress preservation.

Students should check that well typed non values always admit reduction steps. Students should verify that reduction preserves typing in evolving stores. Students should confirm that canonical forms classify values per type structure. Students should recheck cast blame assignment at gradual boundaries. Students should examine exception states weakening progress statements. Students should test whether unsafe features void specific proof lemmas. Students should sanity check soundness claims against stuck term fuzzing.

Students should apply these mechanisms to a language extension proposal. They should separate proof obligation failures from implementation bugs in unsoundness reports. They should verify predictions against preservation lemma attempts. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram progress preservation induction over a three step execution. They should calculate configurations reachable from a well typed start. Finally, they should explain why soundness proofs guide feature design.

## Key ideas

- Progress guarantees values or further safe steps.
- Preservation keeps typing invariant under reduction.
- Canonical forms invert typing on values.
- Gradual typing replaces soundness with blame correctness.
- Effects rewrite soundness statements before proofs.

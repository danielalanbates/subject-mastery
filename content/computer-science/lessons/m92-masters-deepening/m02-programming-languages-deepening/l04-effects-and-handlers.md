# Effect Systems and Handlers

Effect systems track computational effects in types, declaring which operations a computation may perform, while algebraic effect handlers let those operations be intercepted and reinterpreted by surrounding code. This lesson develops how effect rows and type classes describe capabilities like state, IO, and exceptions compositionally, how handlers resume or abort computations through continuations, and why effect handling restructures program architecture around interpretation. Students finish by explaining why a function type can promise no IO outright, and how a handler turns a generator into a list or a coroutine without rewriting its body.

Effect types annotate computations with operations they may invoke. A function typed with state effect promises to read and write state, and callers handle or permit that effect explicitly. Row polymorphism composes effect sets without enumerating every combination, letting libraries abstract over capabilities. Type class encodings in Haskell achieve similar tracking through dictionary constraints, trading inference complexity for ecosystem maturity. The payoff is architectural honesty: pure computations are provably pure, and effectful boundaries appear in signatures where reviewers look first.

Algebraic effects separate invoking an operation from interpreting it. Performing an effect suspends computation with its continuation captured, and a handler installed dynamically decides how to resume, retry, or discard that continuation. Generators become handlers collecting yielded values, backtracking search becomes handlers reinstating continuations on failure, and mock IO in tests becomes handlers interpreting operations against recorded traces. One computation thus serves many interpretations, inverting hard coded IO libraries. The control operators required are powerful: resuming continuations repeatedly complicates reasoning about linearity and resource safety.

Capability security follows from effect discipline. Handlers intercept effects at trust boundaries, granting sandboxed code only the capabilities its handler interprets. Operating system design experiences the same idea through syscall filtering, where effect signatures become enforced allowlists. Prototyping languages with native handlers validated the design, while mainstream adoption proceeds through libraries emulating effects with monads and structured concurrency primitives. Performance questions persist around continuation capture costs, motivating compiler optimizations for common handler shapes.

Monadic encoding preceded algebraic effects and still shapes their reception. Haskell monads sequence effects through combinator libraries with statically tracked result types, achieving capability separation without handler inversion. Algebraic handlers add interpretability: the same computation runs under production IO, deterministic test doubles, or tracing handlers without source changes. OCaml five adopted effect handlers natively for exactly this flexibility in concurrency libraries, while continuation capture costs motivate optimizations that inline common handler patterns at compile time.

Students should explain effect annotations promising permitted operations compositionally in signatures. Students should trace handler interception suspending computations with captured continuations. Students should contrast generator collection against backtracking search under one handler mechanism. Students should explain capability granting through handler interpretation at trust boundaries. Students should contrast monadic sequencing against handler reinterpretation flexibility.

Students should check that pure functions carry empty effect annotations verifiably. Students should verify that handlers can discard continuations abandoning computations safely. Students should confirm that row composition preserves effect tracking through abstraction. Students should recheck continuation capture costs in handler heavy programs. Students should examine macOS style syscall filtering as capability discipline. Students should test whether mock handlers replace IO in deterministic tests. Students should sanity check effect inference against runtime operation traces.

Students should apply these mechanisms to a library API redesign around effects. They should separate handler flexibility benefits from continuation complexity costs. They should verify predictions against testability and performance records. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram effect performance through initiation, suspension, and handler resumption. They should calculate effect sets composing through three nested functions. Finally, they should explain why handlers invert IO library architecture.

## Key ideas

- Effect types declare permitted operations in signatures.
- Rows compose capabilities without enumerating combinations.
- Handlers suspend computations and reinterpret their operations.
- Continuation capture powers generators and backtracking alike.
- Capability boundaries are enforced by interpretation.

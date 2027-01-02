# Speculative Side Channels and Mitigations

Transient execution side channels leak secrets through microarchitectural state even when architectural rollback discards wrong path results, cache timing observables turning speculation into exfiltration paths. This lesson develops Spectre class branch target poisoning steering speculation toward disclosure gadgets, Meltdown class load bypasses reading supervisor memory transiently, and mitigation layers from lfence barriers through retpolines and microcode updates. Students finish by explaining why correct retirement semantics cannot guarantee confidentiality, and how mitigations trade performance across deployments.

Spectre variant one bounds check speculation tricks conditional branches into out of bounds loads whose cache footprints encode secrets. Variant two poisons branch target buffers redirecting indirect branches into disclosure gadgets residing in victim address spaces. Script engines shipping interpreters for web content made the latter remotely exploitable across browser sandbox boundaries triggering industry emergency response. Meltdown exploits deferred privilege checks during out of order loads, transiently accessing kernel pages whose data reports through cache timing channels before faults retire. Microarchitectural data sampling variants leak buffer contents across security domains through store buffers and fill units observing load values.

Mitigations layer hardware and software extensively. Retpolines replace indirect branches with return sequences untrainable by predictors at call overhead costs. Speculation barriers lfence instructions serialize execution locally scoped by compilers in sensitive code paths. Predictor isolation partitions branch history between security domains with flushes on context switches. Site isolation browsers process per site origins to contain cross origin transient leaks at memory overheads. Microcode updates disable selected optimizations conditionally through IBRS and STIBP controls administrators trade performance against exposure per tenant classes.

Residual risk persists structurally. New transient classes continue disclosure through mechanisms mitigations incompletely cover, speculative store bypass and load value injection variants expanding catalogs. Formal transient execution models and hardware verification efforts now specify leakage semantics processors must satisfy, verification gaps between specification and silicon remaining active research. Cloud providers price mitigations into instance classes, sensitive workloads purchasing dedicated cores without simultaneous multithreading co tenancy. Architecture security thereby joined performance design as co equal constraint rather than patch afterthought.

Hardware verification for transient semantics matured reactively. Formal models trace speculation as nondeterministic architectural extensions leakage monitors check against contract properties vendors publish per processor generation. Hardware trojan and verification gaps between models and silicon continue exploitation research probing undocumented structures telemetry cannot enumerate. Security architecture reviews therefore treat microcode revision levels and stepping identifiers as auditable configuration data in fleet inventories.

Students should trace Spectre bounds check speculation into cache timing disclosure channels. Students should explain branch target poisoning steering indirect speculation across sandboxes. Students should contrast load privilege bypass transient exposure against predictor training attacks. Students should evaluate lfence retpoline mitigation costs against leakage reductions. Students should explain transient execution contract verification against silicon behavior.

Students should check that squashed wrong path loads alter cache state observably. Students should verify that predictor training persists across privilege boundaries without isolation. Students should confirm that barrier instructions serialize speculation locally. Students should recheck site isolation overheads against sandbox escape resistances. Students should examine microcode controls disabling optimizations conditionally. Students should test whether dedicated core tenancy eliminates co resident channels. Students should sanity check residual exposure through transient execution disclosure catalogs.

Students should apply these mechanisms to a cloud tenant isolation review. They should separate hardware mitigation costs from residual variant exposures in risk decisions. They should verify predictions against benchmark suites under mitigation configurations. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram bounds check speculation leaking through cache timing. They should calculate mitigation overheads from stated benchmark configurations. Finally, they should explain why retirement correctness fails confidentiality.

## Key ideas

- Transient execution leaks through microarchitectural timing state.
- Bounds check speculation steers loads out of bounds.
- Predictor poisoning redirects indirect branches maliciously.
- Load privilege bypass exposes supervisor memory transiently.
- Layered mitigations trade performance against residual exposure.

# Synchronous State Machine Design

Synchronous state machine design finite state machines Mealy Moore encodings state reductions assignments hazards races clocking synchronizers metastability. State machines students model traffic controllers protocol sequencers data path controllers state diagrams transition tables output equations. Students must learn FSM design Moore Mealy timing outputs state encodings one hot binary gray minimizations. Synchronous state advanced level is clocked state transition output systems. Clocks sequence states synchronously. Outputs depend states inputs Mealy combinationally Moore registered solely.

Mealy Moore comparisons students analyze output timings input responsiveness states counts hazard glitches combinational paths Moore latencies synchronous outputs. Students should convert Mealy to Moore equivalent states and reverse output timing diagrams cycles. Advanced digital level is FSM model conversions timing analyses. Mealy reacts inputs within cycles same. Moores register outputs cycle delayed registered signals outputs cleanly.

State assignment minimization students apply equivalence reductions unreachable states don't cares one hot sparse binary compact encodings power area speed tradeoffs. Students should minimize state tables Quine McCluskey combinational logic next state functions. Synchronous state machine advanced level is state minimization assignment optimizations. Equivalents merge indistinguishable states. Encodings trade decoders flops speeds power dissipations implementations FPGA.

Synchronizers metastability students design clock domain crossings two flop synchronizers MTBF resolution times async inputs resets debounces. Students should analyze synchronizer failure probabilities setup hold windows metastable resolutions vendors reliability calculations. Advanced digital systems level is asynchronous interface synchronizer reliability designs. Samples straddle edges metastably resolve eventually probabilities minute. Synchronizers contain propagation failures downstream two flops standard practice async inputs.

For practice design FSM traffic protocol controllers encodings minimizations synchronizer crossings clock domains resets. Synchronous State Machine Design at advanced level is clocked transitions outputs encodings metastability systems. Students distinguishing Moore Mealy timings implement controllers sequencers interfaces processors datapaths control units finite machines everywhere digital systems command operations sequences events inputs.

Students should design a traffic-light controller FSM in a seminar exercise. States represent green, yellow, and red phases for two crossing streets. Inputs from vehicle sensors and pedestrian buttons advance the sequence safely. Students should choose Moore outputs for lamp signals so lights change only on clock edges. They should also prove that conflicting greens can never occur. Safety invariants stated as assertions belong in the design report.


Students should conclude by comparing one-hot and binary encodings for the traffic controller. One-hot uses more flops but decodes outputs simply and runs fast. Binary encoding saves registers yet adds decode logic to output paths. Students should state selection criteria tied to their target device. FPGA fabrics favour one-hot, while ASIC flops make binary attractive. Encoding choice is technology-dependent engineering, not dogma.


Students should also analyze reset strategies for synchronous machines during seminar discussion. Asynchronous assert with synchronous deassert prevents recovery timing violations. Students should synchronize reset release into each clock domain separately. Unsynchronized resets cause metastability that simulation rarely reveals. Reset-tree design is reliability design. FPGA initialisation and ASIC power-on circuits deserve explicit comparison.


Students should also verify FSM safety invariants with assertions in simulation. The traffic example should assert never both greens simultaneously. Students should force illegal input combinations in the testbench and confirm safe recovery. Randomized input sequences discover corner cases directed tests miss. Verification effort should scale with safety consequence. Controllers for vehicles deserve proof-grade attention.
 Verification effort should scale with safety consequence, and vehicle controllers deserve proof-grade attention in seminar exercises there too.

Moore and Mealy outputs trade states against timing. A Moore output depends only on the current state, so it changes cleanly on the clock edge but may need an extra state to respond on time. A Mealy output also depends on the present input, so it reacts within the same cycle with fewer states, at the risk of combinational glitches reaching downstream logic. Asynchronous inputs such as push-buttons introduce metastability when they change inside a flip-flop setup window, and a two-flip-flop synchronizer gives the circuit a cycle to resolve. State reduction merges equivalent states before encoding, and one-hot encoding suits FPGA-style logic where simple next-state decoding matters more than flip-flop count.

## Key ideas
- Moore outputs state only registered Mealy outputs states inputs combinational reaction timing classes models distinguish.
- State diagrams transition tables equations next state outputs encodings FSM specifications design formalize.
- Minimization equivalences unreachable merging don't cares states tables logic functions simplify assignments.
- Encodings binary one hot gray sparse compact speeds areas powers decoders flops tradeoffs implementations.
- Synchronizers two flop CDC metastability MTBF resolutions async inputs crossings reliability designs standard practice.

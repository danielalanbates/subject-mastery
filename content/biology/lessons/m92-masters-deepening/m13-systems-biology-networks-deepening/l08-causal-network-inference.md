# Causal Inference in Biological Networks

Correlation networks from omics data are dense with associations, but only causal edges tell engineers where to intervene, and biology offers interventions that statistics alone cannot manufacture. This lesson develops how perturbation screens convert correlation into directed edges, how invariant prediction across environments separates causal parents from correlated passengers, and how confounding by cell state, batch, and lineage mimics regulation. Students finish by explaining why the strongest correlated gene is often the worst drug target, and how a knockout experiment settles arguments that terabytes of observational data leave open.

Observational networks infer edges from coexpression, yet coexpression arises from direct regulation, shared regulation, cell state composition, and technical batch structure in indistinguishable proportions. Two genes correlate because one drives the other, because a third factor drives both, or because samples sort by tissue composition. Causal discovery algorithms exploit conditional independence patterns to prune some false edges, but unmeasured confounders survive every purely observational refinement. The field therefore treats observational networks as hypothesis generators ranked by evidence, not as wiring truth.

Perturbation converts hypotheses into causal claims. CRISPR screens that knock out each regulator and measure downstream expression across thousands of genes produce directed effect estimates under intervention, the gold standard that observational methods approximate. Multiplexed perturbation with single cell readouts scales this to combinations, revealing epistasis that single knockouts miss. Invariant causal prediction adds a second filter: true causal parents predict the target consistently across environments and batches, while passengers fail when conditions change. Edges surviving both intervention and invariance filters carry engineering grade confidence.

Confounding deserves explicit design countermeasures. Cell cycle phase coordinates thousands of genes and masquerades as regulatory modules unless regressed or experimentally synchronized. Batch effects in sequencing correlate with the biological contrasts of interest when cases and controls process separately, a design flaw no algorithm fully repairs. Lineage tracing in developmental systems separates inherited state from inductive regulation, resolving edges that static snapshots confuse. The discipline's working rule is blunt: randomize batches, measure states, perturb candidates, and reserve causal language for edges that survived intervention.

Human genetics supplies a natural instrumental variable design. Mendelian randomization uses inherited variants that raise a molecular trait such as circulating protein levels as instruments, because genotype assignment precedes disease and escapes reverse causation. Variant trait disease associations then estimate causal effects of the trait on disease for drug targets genetics already nominated. Pleiotropy, where one variant affects several traits, violates the instrument assumptions and remains the central caveat, addressed by selecting variants biologically tied to the target gene.

Students should explain why coexpression cannot distinguish direct regulation from shared regulation or composition effects. Students should trace CRISPR perturbation screens converting correlated edges into directed causal estimates. Students should contrast invariant prediction across environments against single condition correlation strength. Students should identify cell cycle and batch confounding mimicking regulatory modules. Students should explain Mendelian randomization instruments separating trait causation from disease correlation.

Students should check that knockout of a true regulator shifts predicted targets directionally. Students should verify that invariant parents predict targets across independent batches. Students should confirm that cell cycle regression dissolves spurious coexpression modules. Students should recheck combinatorial perturbation epistasis against single knockout additivity. Students should examine composition effects in bulk samples mimicking regulation. Students should test whether randomized batch design removes technical correlation structure. Students should sanity check causal edge scores against held out perturbation responses.

Students should apply these mechanisms to a proposed drug target from a coexpression study. They should separate driver evidence from passenger correlation in the nomination. They should verify predictions against perturbation validation data. Finally, they should state which experiment would most improve the diagnosis.

For practice, students should diagram direct, shared, and compositional correlation structures producing identical coexpression. They should calculate edge confidence change after intervention filtering. Finally, they should explain why the strongest correlate is often the worst intervention point.

## Key ideas

- Coexpression mixes direct, shared, and compositional causes.
- Perturbation screens produce directed causal edge estimates.
- Invariance across environments filters passenger genes.
- Cell state and batch confound observational networks.
- Causal language belongs to edges surviving intervention.

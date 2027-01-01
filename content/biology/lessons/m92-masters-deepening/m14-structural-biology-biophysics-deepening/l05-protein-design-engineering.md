# Protein Design and Engineering

Protein design inverts the usual direction of structural biology: instead of solving the structure nature chose, designers specify fold, function, or binding target first and search sequence space for a chain that realizes it. This lesson develops how energy based design scores packing, hydrogen bonding, and solvation to find sequences for target backbones, how diffusion and language models now generate backbones and sequences jointly, and how designed binders and enzymes validate the enterprise experimentally. Students finish by explaining why a designed protein can adopt a fold no natural sequence carries, and why design success rates still humble the field.

Energy based design treats the backbone as scaffold and the sequence as variables. Rosetta style sampling rotates side chains and repacks cores while scoring van der Waals packing, hydrogen bond networks, and burial of polar groups, searching for sequences with deep energy minima at the target fold. Negative design is the subtle half: sequences must be penalized for adopting competing folds, because the lowest energy found for the wrong shape wins by default. Early successes were hyperstable variants of natural folds. The proof of principle arrived with wholly new folds built from idealized helices and sheets that nature had never sampled.

Generative methods changed the search scale. Diffusion models trained on the structure archive generate backbone coordinates conditioned on desired functionality, motif constraints, or binding targets, then inverse folding networks propose sequences with high recovery of those backbones. Functions now designed include defined enzyme active sites placed into novel scaffolds, binders against viral glycoproteins and toxins, and membrane proteins with specified topologies. Experimental validation rates vary sharply by task difficulty: binders succeed often, catalytic rates matching natural enzymes remain rare. The honest metric is function per million designs tested, not structural plausibility in silico.

Design of function confronts physics that structure prediction ignores. An enzyme needs not only binding of transition state but conformational dynamics for product release, electrostatic preorganization that static scoring approximates poorly, and evolvability under selection. Directed evolution after design frequently rescues activity, meaning design supplies a starting point evolution improves. Minibinder programs against pathogens show the pipeline at its best: computational generation, yeast display screening, and structural confirmation within a single research cycle. Each success expands the claim that sequence space is navigable by computation rather than merely sampled by evolution. Display screening remains the experimental bottleneck, since testing millions of generated candidates costs more than generating them, which keeps validation rates the field metric that matters.

Students should explain energy based sequence search over fixed target backbones with side chain repacking. Students should contrast negative design penalizing competing folds against positive design for the target fold. Students should trace diffusion plus inverse folding generation from functional specification to candidate sequences. Students should evaluate design success by functional validation rates rather than structural plausibility.

Students should check that polar burial penalties predict aggregation prone designs. Students should verify that competing fold energies explain misfolded design outcomes. Students should confirm that binder screening yields affinities from generated candidate pools. Students should recheck catalytic rate gaps between designed and natural enzymes. Students should examine dynamics requirements for product release in designed active sites. Students should test whether evolution after design improves function beyond design starting points. Students should sanity check structural confirmations against design models by independent microscopy.

Students should apply these mechanisms to a proposed de novo binder program. They should separate generation quality from screening throughput in expected success. They should verify predictions against display selection yields. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram energy based design search from backbone to validated sequence. They should calculate screening pool size needed for a stated hit rate. Finally, they should explain why negative design decides whether a fold is truly specified.

## Key ideas

- Backbones are specified first, sequences searched against them.
- Negative design eliminates competing folds explicitly.
- Generative models now design backbones and sequences jointly.
- Binders succeed often while catalysis remains hard.
- Evolution after design still rescues many functions.

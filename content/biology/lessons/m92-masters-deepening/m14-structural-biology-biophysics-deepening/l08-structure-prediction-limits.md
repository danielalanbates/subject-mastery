# Structure Prediction and Its Limits

Deep learning structure prediction transformed structural biology when AlphaFold models matched experimental accuracy for most single protein folds, but prediction confidence, disordered regions, complexes, and dynamics expose where the revolution stops. This lesson develops how coevolutionary information and learned geometry priors drive prediction accuracy, how confidence scores should and should not be read, and where experimental methods remain indispensable for complexes, ligands, mutations, and conformational ensembles. Students finish by explaining why a confident model can still be wrong about biology, and which questions prediction cannot answer no matter how accurate the coordinates.

AlphaFold learned two lessons evolution teaches for free. Homologous sequences evolving together leave correlated mutations whose couplings map residue contacts, and the protein structure archive teaches what realistic local geometry looks like at every position. Attention based networks combine coevolutionary couplings with structural priors to predict inter atomic distances and coordinates jointly, trained end to end on experimental structures. Performance at community assessments jumped from modeling exercise to experimental rival for many targets, especially well conserved globular domains. Newer predictors incorporate templates, multiple sequence depth variation, and diffusion refinement that improves side chain placement.

Confidence metrics reward careful reading. Per residue confidence estimates local accuracy well enough to guide domain boundary decisions and disorder inference, since low confidence regions frequently mark genuine flexibility rather than modeling failure. Predicted aligned error estimates positional uncertainty between residue pairs, identifying uncertain domain orientations even when each domain is modeled well. Misreading begins when confidence is treated as accuracy proof: models can be confidently wrong for novel folds, designed sequences unlike natural evolution, and proteins whose function requires partners or ligands absent from prediction inputs.

Limits cluster predictably. Multimeric complexes need interface coevolution that single chain prediction lacks, so assembly accuracy lags monomer accuracy for undersampled pairings. Ligand binding pockets shift with small molecules, ions, and nucleic acids that predictors treat implicitly or ignore. Point mutations that wreck function often barely move predicted structures, because predictors optimize fold plausibility rather than stability differences of a kilocalorie. Conformational ensembles, transient states, and intrinsically disordered behavior require sampling methods prediction pipelines average away by design.

Experimental methods therefore persist with changed roles. Crystallography and cryo electron microscopy validate predictions, resolve complexes and ligands, and capture states prediction misses. Prediction models serve as molecular replacement search models, experiment design priors, and hypothesis generators whose confidence maps direct measurement effort. The archive itself remains the ground truth both fields train consistency against: prediction learned from experiments, and experiments now guided by prediction, in a loop each side keeps honest.

Students should explain coevolutionary couplings mapping residue contacts from correlated mutations. Students should interpret per residue confidence against aligned error for distinct uncertainty questions. Students should contrast monomer prediction accuracy against complex assembly limits. Students should explain mutation stability effects invisible to fold plausibility predictors.

Students should check that low confidence regions enrich for genuine disordered segments. Students should verify that domain orientation errors hide under high per residue confidence. Students should confirm that interface accuracy lags monomer accuracy in complex predictions. Students should recheck ligand pocket shifts against experimental holo structures. Students should examine single mutation stability predictions against calorimetry benchmarks. Students should test whether predicted models succeed as molecular replacement search models. Students should sanity check ensemble needs against functional state records.

Students should apply these mechanisms to a drug discovery target with only a predicted model. They should separate fold confidence from binding site reliability in program risk. They should verify predictions against experimental structure determination plans. Finally, they should state which measurement would most improve the diagnosis.

For practice, students should diagram information flow from sequence alignments and structure archive into predicted coordinates. They should calculate contact prediction gain from alignment depth changes. Finally, they should explain why confident coordinates can still mislead about mechanism.

## Key ideas

- Coevolutionary couplings map contacts across homologs.
- Learned geometry priors fill gaps alignments cannot.
- Confidence estimates local accuracy, not biological truth.
- Complexes, ligands, and mutations expose prediction limits.
- Experiments now validate and extend predictions jointly.

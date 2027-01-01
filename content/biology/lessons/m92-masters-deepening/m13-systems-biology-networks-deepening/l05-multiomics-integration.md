# Multi Omics Integration in Systems Biology

Genome, transcriptome, proteome, and metabolome layers each describe a different slice of cell state, and integration across layers is where causal mechanism emerges from correlation. This lesson develops how each omics layer is measured and what it cannot see alone, how integration strategies from concatenation to network propagation find cross layer drivers, and why proteomic and phosphoproteomic dynamics often contradict transcript levels. Students finish by explaining why an unchanged messenger RNA can hide a transformed proteome, and how a metabolite change can date a pathway failure more precisely than any gene list.

Transcriptional profiling measures potential, reporting which genes are licensed to change. Proteomics measures capacity, reporting which machines actually exist, and protein half lives of hours to days decouple protein levels from messenger fluctuations that last minutes. Phosphoproteomics measures activity, reporting signaling state through modification occupancy on kinase substrates within minutes of stimulation. Metabolomics measures consequence, reporting the chemical flux balance that physiology experiences directly. A pathway can therefore be transcriptionally silent, proteomically present, catalytically inactive, and metabolically decisive all at once.

Integration methods differ in what they assume. Concatenation stacks layers into one matrix and asks for shared factors, which works when layers move together but buries layer specific signals. Network propagation spreads evidence from one layer across protein interaction and metabolic networks to score drivers that no single layer highlights. Causal methods using perturbation data, such as drug response panels combined with omics readouts, separate upstream drivers from downstream echoes. The standard that has emerged is perturbation anchored integration: omics layers measured across many genetic or pharmacologic perturbations, with models scored on predicting held out perturbation responses.

Discordance between layers is information, not error. Messenger down with protein unchanged signals long half life buffering. Transcript stable with phosphorylation transformed signals post translational rewiring. Metabolite accumulation without enzyme change signals substrate supply driven flux. Each discordance pattern points at a regulatory level, which is why multi layer experimental design beats deeper sequencing of any single layer for mechanistic questions. Cancer precision programs now pair genomics with proteomics for exactly this reason: mutation lists alone missed activated pathways that proteomic measurements exposed.

Spatial omics methods add the missing where to the layer stack. Spatial transcriptomics captures RNA with two dimensional position preserved on tissue sections, and imaging mass spectrometry maps metabolites and proteins in the same coordinate frame. Integration in tissue context reveals that layer discordance often follows anatomical boundaries, with signaling activity confined to macrophage rich regions while transcription runs broadly. Regulatory diagnosis that ignores position therefore misassigns drivers that spatial methods localize directly.

Students should contrast potential, capacity, activity, and consequence layers by measurement timing. Students should explain protein half life decoupling proteome levels from messenger fluctuations. Students should compare concatenation against network propagation integration assumptions. Students should interpret discordance patterns as regulatory level diagnoses. Students should explain spatial layer discordance following anatomical boundaries in tissue sections.

Students should check that phosphoproteomic responses precede transcriptional changes after stimulation. Students should verify that long half life proteins buffer messenger declines measurably. Students should confirm that held out perturbation prediction separates causal from correlative integration models. Students should recheck metabolite accumulation against enzyme abundance in discordant pathways. Students should examine driver scores recovered by propagation across interaction networks. Students should test whether normalization controls resolve layer discordance artifacts. Students should sanity check integrated predictions against independent validation cohorts.

Students should apply these mechanisms to a tumor whose mutations fail to explain its drug sensitivity. They should separate pathway activity evidence from genomic potential in the mismatch. They should verify predictions against phosphoproteomic and metabolite records. Finally, they should state which layer measurement would most improve the diagnosis.

For practice, students should diagram the four omics layers with their characteristic timescales. They should calculate protein level change expected from messenger drop given half life. Finally, they should explain why unchanged transcripts can hide a transformed proteome.

## Key ideas

- Transcripts report potential while proteins report capacity.
- Phosphorylation reports activity on minute timescales.
- Metabolites report physiological consequence directly.
- Layer discordance diagnoses the regulatory level involved.
- Perturbation anchored integration separates drivers from echoes.

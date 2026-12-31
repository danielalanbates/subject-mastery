# Biotechnology and Genomics

Nearly everyone with sickle cell disease carries, in their own cells, a gene that could protect them. Before birth, red blood cells use fetal hemoglobin, built from a different globin gene, and fetal hemoglobin does not join sickle fibers. After birth that gene is switched off over the first months of life. In late 2023, regulators in the United Kingdom and then the United States approved the first medicine made with the gene-editing tool CRISPR, which switches it back on. To do that, a tool has to find one short stretch among more than three billion base pairs and change it. How can any tool be that precise?

The answer is a principle you already know: base pairing. A short strand of DNA or RNA pairs firmly only with a stretch that matches it base for base. Almost every tool in modern genetics is built around such a strand, used as an address. Follow it through three tasks: copying a target, reading it, and editing it.

To copy one stretch of DNA, biologists use the polymerase chain reaction, or PCR, invented by Kary Mullis in 1983. The mixture holds the sample, a supply of nucleotides, a heat-tolerant DNA polymerase first found in a bacterium from a Yellowstone hot spring, and two primers, short strands of about twenty bases that match the two ends of the target. Heating close to boiling separates the strands. Cooling lets the primers pair with their matching sites. Warming again lets the polymerase extend each primer, copying the target. Each cycle doubles the number of copies, so thirty cycles turn one molecule into about a billion.

Reading the order of bases is sequencing. The first human genome sequence, finished in 2003, took more than a decade of international work. Machines now read billions of short fragments at once, and computers assemble them by finding where fragments overlap, so a human genome can be read in a day or two. Comparing genomes reveals the variants behind inherited diseases and the shared changes that mark evolutionary history.

Moving genes came before editing them. Bacteria make restriction enzymes that cut DNA at specific short sequences, defending themselves against viruses. Cutting a human gene and a small ring of bacterial DNA, a plasmid, with the same enzyme leaves matching ends, and DNA ligase seals them together. Bacteria carrying such a plasmid make the human protein. In 1982 human insulin made this way became the first medicine from recombinant DNA approved in the United States.

Editing uses another bacterial defense. Bacteria store snippets of viral DNA and make RNA copies that guide a cutting protein, Cas9, to any matching virus. In 2012 Jennifer Doudna and Emmanuelle Charpentier showed that the guide could be redesigned to send Cas9 to any chosen sequence, work recognized by the 2020 Nobel Prize in Chemistry. The guide pairs with twenty bases of the target, and Cas9 also requires a short neighboring signal of three bases, any base followed by two guanines. Then it cuts both strands.

Why twenty bases? Work it out. Step one: each position can hold one of four bases, so the number of different twenty-base sequences is four multiplied by itself twenty times, about one point one trillion. Step two: the human genome has about three point one billion base pairs, and a match can lie on either strand, so there are about six billion twenty-base stretches to search. Step three: if the sequence were random, the expected number of accidental matches to one chosen twenty-base target is six billion divided by one point one trillion, about one in two hundred. So a twenty-base address is almost always unique. Step four, the caveat: real genomes contain repeated sequences, and Cas9 tolerates a mismatch or two, so designers screen each guide by computer for near matches, the source of unwanted cuts.

Here is a check. Suppose a guide paired with only ten bases. About how many matching sites would you expect in the human genome? Answer before going on.

About six thousand. Four multiplied by itself ten times is about a million, and six billion divided by a million is six thousand. Each base added to the address cuts the expected matches by four.

Here is the usual mistake. People picture Cas9 writing the new sequence. Cas9 only cuts. The edit is made by the cell's own repair. A quick repair route rejoins the broken ends and often adds or loses a few bases, which usually disables whatever was cut. A slower route copies a template, so scientists who supply a template with the sequence they want can have it written in.

The sickle cell treatment uses the quick route. Blood stem cells are taken from the patient and edited outside the body. The target is an enhancer, the kind of distant switch from the regulation lesson, that turns on a gene called BCL11A only in developing red cells. The protein from BCL11A is what keeps fetal hemoglobin silenced. Break the enhancer, and red cells make fetal hemoglobin again. The patient then receives strong chemotherapy to clear the bone marrow, with serious risks including infertility, and the edited cells are returned. The edit stays in that patient. Editing an embryo would change every cell, including eggs or sperm, and pass to future generations. In 2018 a researcher in China announced twins born from edited embryos. Scientists condemned the work, and he was later imprisoned.

You can now explain how primers and guides find their targets by pairing, why PCR multiplies copies so fast, and why a twenty-base guide can address one site in a genome.

## Key ideas

- Most genetic tools find their targets by base pairing, using short strands that match one sequence.
- PCR repeats cycles of heating, primer pairing and extension, doubling the target each cycle, so thirty cycles give about a billion copies.
- Restriction enzymes, plasmids and DNA ligase let genes be moved between organisms, as in bacteria making human insulin.
- A CRISPR guide pairs with twenty bases, and four to the twentieth power, about one point one trillion, far exceeds the six billion stretches in a human genome, so the address is usually unique.
- Cas9 only cuts; the cell's repair makes the edit, and the approved sickle cell treatment breaks an enhancer of BCL11A in blood stem cells so fetal hemoglobin returns.

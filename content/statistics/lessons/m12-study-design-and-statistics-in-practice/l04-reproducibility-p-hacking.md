# Reproducibility, p-Hacking, and Preregistration

In August 2015 the journal Science published the work of the Open Science Collaboration, about two hundred seventy researchers who had repeated one hundred studies from three leading psychology journals, all published in 2008. Ninety-seven of the original studies had reported statistically significant results. Only about thirty-six percent of the repetitions did, and their effects were on average about half as large as the originals. How can a field full of honest researchers publish so many findings that do not hold up?

Two words first. A result is reproducible when someone else, given the same data and the same analysis, gets the same numbers. It replicates when a new study, with new data, finds the same effect. The 2015 project tested replication.

Part of the answer is arithmetic, set out in 2005 by John Ioannidis in a paper titled "Why Most Published Research Findings Are False." It is module three's screening-test reasoning, with hypotheses in place of patients. Here is a worked case with made-up numbers.

Step one: the field. Researchers test one thousand hypotheses, and one in ten is actually true. So one hundred are true and nine hundred are false.

Step two: the true effects found. Suppose each study has power of point eight, the chance of detecting a true effect. Then eighty of the hundred true hypotheses give significant results.

Step three: the false alarms. Each false hypothesis still has a one in twenty chance of a significant result at the point zero five level. Nine hundred times one twentieth is forty-five.

Step four: the share that is real. There are eighty plus forty-five, or one hundred twenty-five, significant results, and eighty of them are real. That is sixty-four percent. More than a third of the significant findings are false, even with every study run correctly.

Step five: lower the power. With power of point three five, only thirty-five true effects are found, and the forty-five false alarms remain. Now thirty-five of eighty significant results are real, about forty-four percent.

Step six: add flexible analysis. Suppose loose analysis choices raise each false hypothesis's chance of a significant result from one in twenty to one in five. The false alarms become one hundred eighty, and only thirty-five of two hundred fifteen significant results are real, about sixteen percent.

Step six is not far-fetched. In 2011 Joseph Simmons, Leif Nelson and Uri Simonsohn showed in Psychological Science how easily it happens. With common, undisclosed choices, such as which outcome to report and whether to add participants after peeking, they produced a significant result. It claimed that listening to the Beatles song "When I'm Sixty-Four" made people about a year and a half younger. Their simulations showed that combining a few such choices could push the false positive rate to about sixty percent. Trying analyses until one crosses point zero five is called p-hacking.

Low power also explains why replicated effects shrink. A small study reaches significance only when chance happens to inflate its estimate, so the significant results that get published tend to overstate the true effect. A faithful repetition then finds something smaller.

Selective publication completes the picture. Journals and authors have long favored significant results, so many null results stay in the file drawer. In step six, a reader of the journals would see the two hundred fifteen significant results and almost none of the other seven hundred eighty-five.

The usual mistake is to think false findings come mainly from fraud. Fraud happens, but the larger problem is honest flexibility. Each choice, dropping an outlier, adding a control variable, reporting the outcome that worked, can seem reasonable once the data are in view. The statisticians Andrew Gelman and Eric Loken called this the garden of forking paths: a researcher who runs only one analysis may still have chosen it among many because of the data.

The remedies attack each step. Preregistration means recording, before seeing the data, the hypotheses, the sample size and the planned analysis. It does not forbid exploring; it labels exploration honestly, so that only the planned tests carry their stated error rates. Since 2005, leading medical journals have required clinical trials to be registered before patients are enrolled. Registered reports go further: a journal reviews the plan and agrees to publish whatever the results turn out to be, which keeps null results out of the file drawer. Replication with new data, ideally larger and preregistered, checks whether an effect survives. Meta-analysis combines many studies, giving more weight to the more precise ones. But a meta-analysis inherits the file drawer. If small studies with null results were never published, the combined estimate is too large. A common check plots each study's effect against its precision. Large studies cluster near the true value and small ones scatter widely on both sides, so a missing corner of small, null studies signals selective publication.

Your turn. Go back to step one, but suppose the field tests only well-grounded ideas, so that half of its one thousand hypotheses are true. With power of point eight and the point zero five level, what share of significant results is real? Answer before going on.

Five hundred true hypotheses give four hundred significant results. Five hundred false ones give twenty-five false alarms. So four hundred of four hundred twenty-five significant results are real, about ninety-four percent.

You can now explain why honest research can produce false findings, compute the share of significant results that are real, and say what preregistration, replication and meta-analysis each correct.

## Key ideas

- In 2015 the Open Science Collaboration repeated one hundred psychology studies, and about thirty-six percent of the repetitions were significant, against ninety-seven percent of the originals.
- The share of significant results that are real depends on the share of true hypotheses, the power and the false positive rate, as in a screening test.
- With one hypothesis in ten true, power of point eight and the point zero five level, sixty-four percent of significant results are real, and lower power or flexible analysis cuts that share sharply.
- P-hacking and selective publication raise false positives and inflate published effects, usually through choices that seem reasonable rather than through fraud.
- Preregistration and registered reports fix plans before the data, replication tests effects on new data, and meta-analysis combines studies but inherits any publication bias.

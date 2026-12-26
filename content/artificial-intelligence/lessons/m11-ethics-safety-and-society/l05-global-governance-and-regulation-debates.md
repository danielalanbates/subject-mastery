# Global Governance and Regulation Debates

On the first two days of November 2023, delegations from twenty-eight countries and the European Union met at Bletchley Park in England. They signed a declaration that the most capable AI systems could cause serious, even catastrophic, harm, and that the risks were best handled through international cooperation. The United States and China both signed. Agreement on the words did not produce agreement on rules. Over the following year the signatories went on governing AI in strikingly different ways. Why do governments regulate the same technology so differently, and what tools do they have to choose from?

Part of the answer lies in a problem the technology scholar David Collingridge described in 1980, now called the Collingridge dilemma. Early in a technology's life it is easy to shape, but its harms are hard to foresee. Once the harms are clear, the technology is woven into the economy and hard to change. Every government regulating AI has to bet on how to act under that uncertainty, and different bets produce different systems. AI adds two complications. It is general purpose, so the same model can draft a poem or a phishing email, and it changes faster than laws are usually written.

The main approaches as of the mid-2020s can be compared by what they regulate. The European Union passed a single law covering AI across sectors, entering into force in 2024 with obligations phased in over several years. It sorts uses by risk: a few are banned, uses such as screening job applicants or scoring credit carry heavy duties, and general-purpose models face separate rules. The United States had no comprehensive federal AI law. It relied on existing agencies applying their own laws, on voluntary standards from its national standards institute, and on state laws. Executive orders came and went: one from 2023 was revoked in January 2025. China issued a series of targeted rules: on recommendation algorithms in force from 2022, on synthetic images and video from early 2023, and on generative AI services from August 2023. They require providers to register algorithms with regulators and to keep content in line with state priorities. The United Kingdom chose to have existing regulators apply shared principles, and set up a public institute to test advanced models.

Some governments regulate models directly, by how much computation went into training them. Here is how that works, with made-up models. The lesson on pretraining gave the rule of thumb: training takes about six operations per parameter per training token.

Step one: the threshold. The 2023 United States order required developers to report models trained with more than one hundred million billion billion operations, ten to the twenty-sixth power. The European law uses a line ten times lower, ten million billion billion, as one sign that a general-purpose model may pose systemic risk.

Step two: a mid-sized model. Seventy billion parameters trained on fifteen trillion tokens takes six times seventy billion times fifteen trillion operations, about six point three million billion billion. It falls below both lines.

Step three: a larger model. Four hundred billion parameters on the same fifteen trillion tokens takes about thirty-six million billion billion operations. That is above the European line but below the American one.

Step four: why use such a line? Computation is measurable before a model is released, the developer knows it exactly, and the scaling results of the module on language models tie it to capability. But it is a proxy. Training methods keep improving, so a model below any fixed line can match one that was above it a few years earlier, and a line chosen in one year catches less over time.

Now a check. A model with one trillion parameters is trained on twenty trillion tokens. Is it above the American reporting threshold? Answer before going on.

Yes. Six times one trillion times twenty trillion is about one hundred twenty million billion billion operations, above the line of one hundred million billion billion.

A third lever acts on the inputs. Since October 2022 the United States has restricted exports of the most advanced AI chips, and the tools to make them, to China, on the reasoning that whoever controls computation controls the frontier. Critics argue that such controls speed up rivals' own chip industries.

International efforts rely mostly on agreement rather than enforcement: principles adopted through the Organisation for Economic Co-operation and Development in 2019, a Group of Seven code of conduct for developers in 2023, and a United Nations General Assembly resolution in March 2024. The first legally binding international treaty on AI, from the Council of Europe, opened for signature in September 2024.

The usual mistake is to think AI is unregulated until a law about AI passes. Existing law already applies: data protection, consumer protection, anti-discrimination and product liability. In March 2023 Italy's data protection authority temporarily blocked a popular chatbot under the European data protection law in force since 2018, without any AI-specific statute.

The open debates are real. Supporters of precaution point to irreversible harms and argue that rules made early set healthy norms. Supporters of lighter rules argue that heavy compliance costs entrench the largest firms and push research elsewhere. Openly releasing model weights helps research and competition, but a released model cannot be recalled. And every nation weighs safety against fear of falling behind its rivals.

You can now explain the Collingridge dilemma, compare regulation of uses, models and inputs, compute whether a model crosses a training threshold, and state the main positions in the debate.

## Key ideas

- The Collingridge dilemma says a technology is easy to shape before its harms are known and hard to change once they are clear.
- As of the mid-2020s the European Union regulated AI uses by risk in one law, the United States relied on existing agencies, standards, state laws and executive orders, and China issued targeted rules requiring algorithm registration.
- Training computation is about six operations per parameter per token, so seventy billion parameters on fifteen trillion tokens takes about six point three million billion billion operations.
- Compute thresholds are measurable before release but are proxies that capture fewer capable models as training methods improve.
- Existing data protection, consumer, anti-discrimination and liability law already applies to AI, as Italy's temporary block of a chatbot in 2023 showed.

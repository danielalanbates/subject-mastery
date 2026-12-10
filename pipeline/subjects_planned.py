# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Specs for the 28 planned subjects (catalog status "planned").

Merged into subjects.SUBJECTS at import time. A planned subject has a spec here so the outline and
lesson writers can run, but it is published (catalog status "available") only after every lesson is
written, validated, reviewed and narrated. Structure and topic lists are facts and standard course
order only, never copied text (docs/RELATED_PROJECTS.md).
"""

PLANNED = {
    "logic": {
        "title": "Logic",
        "tagline": "Valid reasoning, fallacies, propositional and predicate logic.",
        "description": "An introduction to valid reasoning. It covers arguments and validity, propositional and "
                       "predicate logic, proof, common fallacies, and the basics of inductive and causal reasoning.",
        "category": "Mathematics & Computing",
        "color": "#5a4a9a",
        "reference": """\
Align scope and order with a standard introductory college logic course. Modules, in order:
Arguments and validity: what an argument is; premises and conclusions; validity versus soundness; deduction versus induction.
Propositional logic: statements and connectives; truth tables; tautologies, contradictions and contingencies; logical equivalence.
Natural deduction: modus ponens; modus tollens; hypothetical and disjunctive syllogism; proofs with assumptions.
Checking arguments: conditional and indirect proof; counterexamples; reductio ad absurdum; checking validity quickly.
Predicate logic: predicates, individuals and domains; universal and existential quantifiers; translating English.
Quantified reasoning: negating quantifiers; proofs with quantifiers; relations and nested quantifiers.
Informal fallacies I: ad hominem; straw man; false dilemma; appeal to ignorance; begging the question.
Informal fallacies II: slippery slope; hasty generalization; equivocation; post hoc; appeals to authority and emotion.
Inductive reasoning and probability: strength of induction; base rates; Bayes' theorem in plain words; sampling.
Causal reasoning: correlation and causation; Mill's methods; controlled comparison; confounding.
Formal systems and their limits: consistency and completeness; the outline of Gödel's incompleteness results.
Capstone: building and evaluating real arguments from news and everyday debate.""",
        "guidance": "Spell logical symbols in words: 'and', 'or', 'if ... then', 'for every', 'there is some', 'not'. "
                    "Build every truth table and proof step by step in plain speech. Use everyday arguments from public "
                    "life as examples, and never use private individuals as the subject of a fallacy example.",
    },
    "artificial-intelligence": {
        "title": "Artificial Intelligence",
        "tagline": "Search, learning, neural networks and the ideas behind modern AI.",
        "description": "A college-level introduction to artificial intelligence. It moves from search and "
                       "logic-based systems through machine learning and neural networks to language models, "
                       "evaluation, and the social questions AI raises.",
        "category": "Mathematics & Computing",
        "color": "#0b5f8a",
        "reference": """\
Align scope and order with a standard introductory college AI course. Modules, in order:
What AI is: definitions; the Turing test; a short history from logic machines to neural networks; the AI effect.
Search and problem solving: state spaces; breadth-first and depth-first search; heuristics and A-star in plain words; game trees and minimax.
Knowledge and logic: knowledge representation; rule-based expert systems; inference; uncertainty and probability.
Machine learning basics: supervised, unsupervised and reinforcement learning; training and test data; overfitting.
Linear models and gradient descent: fitting a line; loss functions; how gradient descent adjusts parameters.
Neural networks: neurons, layers and activation functions; backpropagation explained intuitively.
Deep learning for images and sequences: convolutional networks; recurrent ideas; attention and transformers in outline.
Language models: predicting the next token; embeddings; how training data shapes behavior.
Reinforcement learning: rewards, policies and value; exploration; game-playing successes.
Evaluating AI systems: accuracy, precision and recall; benchmarks and their limits; fairness measures.
Safety, ethics and society: misuse, privacy, labor effects and transparency; governance debates stated fairly.
Capstone: what AI can and cannot do now; open questions; how to keep learning.""",
        "guidance": "Separate what is established from hype and speculation. Date fast-changing claims ('as of the "
                    "mid-2020s'). Describe systems by category, not by product name, and never as endorsements. Explain the "
                    "mathematics in words and keep formulas to simple ideas.",
    },
    "geology": {
        "title": "Geology",
        "tagline": "Rocks, plate tectonics, deep time and the forces that shape the Earth.",
        "description": "An introduction to the solid Earth. It covers minerals and rocks, the rock cycle, deep time, "
                       "plate tectonics, earthquakes and volcanoes, and the surface processes that shape landscapes.",
        "category": "Natural Sciences",
        "color": "#7a5230",
        "reference": """\
Align scope and order with a standard introductory physical geology course. Modules, in order:
Earth as a system: layers of the Earth; crust, mantle and core; evidence from seismic waves.
Minerals: crystal structure; identifying minerals by hardness, luster and streak; common rock-forming minerals.
Igneous rocks: magma and lava; intrusive and extrusive rocks; how cooling rate shapes texture.
Sedimentary rocks: weathering and erosion; lithification; sedimentary structures and environments.
Metamorphic rocks: heat and pressure; foliation; the rock cycle.
Deep time: superposition; relative dating; radiometric dating; the geologic time scale.
Plate tectonics evidence: continental drift; seafloor spreading; magnetic stripes.
Plate boundaries: divergent, convergent and transform boundaries; subduction; mountain building.
Earthquakes: elastic rebound; faults; seismic waves; magnitude and intensity.
Volcanoes: eruption styles; volcanic hazards; hot spots.
Surface processes: rivers, glaciers, wind and coasts; groundwater.
Capstone: reading a landscape as a geologic history; natural hazards and planning.""",
        "guidance": "Write geologic time in words ('about four hundred million years ago'). Describe rocks by feel, color "
                    "and grain so a listener can picture them. Present the consensus on plate tectonics and deep time "
                    "plainly, and say where details are still debated.",
    },
    "environmental-science": {
        "title": "Environmental Science",
        "tagline": "Ecosystems, resources, climate and how human activity shapes the planet.",
        "description": "A survey of how Earth's systems work and how people affect them. It covers ecology, cycles of "
                       "matter, energy and water, biodiversity, pollution, climate science and environmental policy.",
        "category": "Natural Sciences",
        "color": "#2e7d4f",
        "reference": """\
Align scope and order with a standard introductory environmental science course. Modules, in order:
Systems and sustainability: what ecosystems are; energy flow; matter cycling; sustainability as a concept.
Ecology basics: populations, communities and biodiversity; niches and competition; food webs.
Biogeochemical cycles: carbon, nitrogen and water cycles; how humans change them.
Energy resources: fossil fuels, nuclear, hydro, wind and solar; trade-offs and energy return.
Water resources: freshwater supply; groundwater depletion; water quality.
Soil and land use: soil formation; erosion; agriculture and land-use change.
Biodiversity loss: extinction; habitat fragmentation; invasive species; conservation approaches.
Pollution: air pollutants; plastics and chemicals; exposure and dose in general terms.
Climate science: the greenhouse effect; evidence for warming; feedbacks; projections and uncertainty.
Climate impacts and adaptation: sea level, extreme weather and food; mitigation options and costs.
Environmental policy and economics: regulation, markets and taxes; environmental justice; international agreements.
Capstone: weighing environmental choices; individual and collective action.""",
        "guidance": "State the climate science consensus plainly and date projections. Present energy and policy trade-offs "
                    "fairly, naming the costs and benefits of each option. Describe what actions do rather than telling "
                    "listeners how to vote.",
    },
    "medicine-basics": {
        "title": "Medicine Basics",
        "tagline": "How disease works, how doctors diagnose, and how treatments are tested.",
        "description": "A general introduction to disease and medicine. It explains infection, chronic disease and "
                       "genetics, how diagnosis and tests work, how treatments are developed and tested, and how to judge "
                       "medical evidence.",
        "category": "Health & Medicine",
        "color": "#b0303a",
        "reference": """\
Align scope and order with a standard introductory course on disease and medicine for college students. Modules, in order:
What disease is: health and disease; infection, injury, genetics and lifestyle as causes.
Immunity and inflammation: the immune response; why infections differ from one another.
Infectious diseases: bacteria, viruses, fungi and parasites; transmission; antibiotics versus antivirals.
Chronic disease: heart disease, diabetes and cancer in general terms; risk factors versus causes.
Genetics and disease: inherited conditions; genes and environment; screening in general.
How doctors diagnose: history, examination and tests; sensitivity, specificity and false positives.
Imaging and laboratory tests: what scans and blood tests show; interpreting a reference range.
Treatments: drugs, surgery, devices and therapy; how a drug works in general terms.
How treatments are tested: trials, placebo, randomization; phases of drug development.
Medical evidence: systematic reviews; reading headlines critically; the limits of single studies.
Health systems and ethics: informed consent, confidentiality and access; the doctor-patient relationship.
Capstone: thinking clearly about health and when to seek care.""",
        "guidance": "This is education, not medical advice. Describe diseases and treatments in general terms to explain how "
                    "the body and medicine work. Never diagnose, suggest doses, or recommend particular drugs. When symptoms "
                    "come up, say once to see a clinician, and that chest pain, signs of stroke or trouble breathing call "
                    "for emergency services right away. Follow the anatomy rules for abbreviations and numbers.",
    },
    "nutrition": {
        "title": "Nutrition",
        "tagline": "Nutrients, digestion, energy balance and the evidence behind healthy eating.",
        "description": "An introduction to human nutrition. It covers the macronutrients and micronutrients, digestion, "
                       "energy balance, diet patterns, and how to judge nutrition evidence and claims.",
        "category": "Health & Medicine",
        "color": "#7c8a1e",
        "reference": """\
Align scope and order with a standard introductory college nutrition course. Modules, in order:
Nutrients and energy: macronutrients; calories; energy units in plain words.
Carbohydrates: sugars, starches and fiber; glycemic index in context.
Proteins: amino acids; essential amino acids; protein needs in general terms.
Fats: saturated, unsaturated and trans fats; essential fatty acids; cholesterol basics.
Vitamins: fat-soluble and water-soluble vitamins; what they do; deficiency and excess in general.
Minerals and water: calcium, iron, sodium, potassium; hydration.
Digestion and absorption: the gut in order; enzymes; the gut microbiome.
Energy balance: basal metabolic rate; physical activity; why weight change is complicated.
Diet patterns: Mediterranean, low-carbohydrate and plant-forward patterns compared with the evidence.
Reading nutrition evidence: observational studies versus trials; food labels; supplement claims.
Nutrition across life and society: pregnancy, children, older adults; food access and policy.
Capstone: how the evidence fits together; what remains uncertain.""",
        "guidance": "This is education, not individual diet advice. Do not prescribe diets, supplements or doses. Name the "
                    "strength of each kind of evidence and note disagreement. Avoid diet-culture language: no 'good' or "
                    "'bad' foods and no detox claims.",
    },
    "public-health": {
        "title": "Public Health",
        "tagline": "Epidemiology, prevention and the health of whole populations.",
        "description": "An introduction to population health. It covers epidemiology and how it measures disease, "
                       "causation in populations, infectious disease control, vaccines, prevention, and the social "
                       "and policy side of health.",
        "category": "Health & Medicine",
        "color": "#1c6e8c",
        "reference": """\
Align scope and order with a standard introductory public health course. Modules, in order:
What public health is: population health; prevention; history from sanitation to vaccines.
Epidemiology basics: incidence and prevalence; rates and ratios; cohort, case-control and cross-sectional studies.
Measuring health: mortality; life expectancy; disability-adjusted life years; data sources.
Causation in populations: risk factors; the Bradford Hill criteria; confounding and bias.
Infectious disease control: outbreaks; contact tracing; herd immunity in plain terms.
Vaccines: how they work; safety monitoring; the eradication of smallpox.
Chronic disease prevention: tobacco, diet, physical activity and alcohol at the population level.
Environmental health: water, air and the built environment; lead and other exposures.
Social determinants: income, education and housing; health inequities.
Health systems and policy: financing, insurance and health economics in outline.
Emergencies and global health: pandemics; surveillance; international cooperation.
Capstone: evaluating public health claims and policies.""",
        "guidance": "Explain population-level evidence and its limits, and never present a single study as settled. Present "
                    "policy trade-offs fairly, including civil liberty concerns. Describe history accurately and do not blame "
                    "groups of people for disease.",
    },
    "sociology": {
        "title": "Sociology",
        "tagline": "How societies are organized: groups, institutions, culture and change.",
        "description": "An introduction to the study of society. It covers sociological theory and methods, culture, "
                       "socialization, groups and organizations, deviance, stratification, and the major social institutions.",
        "category": "Social Sciences",
        "color": "#8a3b6b",
        "reference": """\
Align scope and order with a standard introductory college sociology course. Modules, in order:
What sociology studies: the sociological imagination; Durkheim, Marx and Weber as founders.
Methods: surveys, interviews, ethnography, experiments and comparative research; research ethics.
Culture: norms, values and symbols; subcultures and counterculture.
Socialization: family, school, peers and media; the formation of the self.
Groups and organizations: primary and secondary groups; bureaucracy; social networks.
Deviance and social control: how definitions of deviance vary; labeling theory.
Stratification: class, status and power; social mobility.
Race and ethnicity: concepts; majority and minority relations; discrimination.
Gender and sexuality: social construction; gender roles across societies.
Family and kinship: changing family forms; work and family.
Religion, education and the economy: institutions as sociological topics.
Capstone: social change; modernization; globalization; social movements.""",
        "guidance": "Describe societies with care for variation, and say when evidence is contested. Present the classical "
                    "theorists fairly and do not caricature any tradition. Avoid stereotypes about any race, gender, religion "
                    "or nation, and explain how social categories are constructed.",
    },
    "political-science": {
        "title": "Political Science",
        "tagline": "Power, government, political systems and how public decisions are made.",
        "description": "An introduction to politics. It covers the state, political systems and constitutions, elections "
                       "and parties, public opinion, political economy, federalism, and international relations.",
        "category": "Social Sciences",
        "color": "#3b4f8a",
        "reference": """\
Align scope and order with a standard introductory college political science course. Modules, in order:
What politics is: power, authority and legitimacy; Hobbes, Locke and Rousseau compared.
The state: sovereignty; the origins and forms of states; the nation-state.
Political systems: democracy, authoritarianism and hybrid regimes; how regimes change.
Constitutions and the rule of law: separation of powers; checks and balances; constitutional design.
Electoral systems: plurality, proportional and mixed systems; their effects on party systems.
Parties and interest groups: party systems; lobbying; collective action.
Public opinion and voting: how people form views; turnout; polling and its limits.
Political economy: the role of government in markets; welfare states compared.
Federalism and local government: how power is divided; subnational politics.
International relations basics: anarchy and power; realism, liberalism and constructivism compared.
Comparative politics and development: state capacity; democratization and its failures.
Capstone: evaluating political claims and institutions fairly.""",
        "guidance": "Present each political tradition in its strongest form and avoid partisan framing. Name real disagreements "
                    "and what evidence bears on them. Do not endorse parties, candidates or policies. Use dated, neutral "
                    "examples from countries and events.",
    },
    "law-basics": {
        "title": "Law Basics",
        "tagline": "How legal systems work: contracts, torts, property, criminal and constitutional law.",
        "description": "A general introduction to law. It covers legal systems and courts, legal reasoning, contracts, torts, "
                       "property, criminal law, constitutional rights, and business and employment law.",
        "category": "Social Sciences",
        "color": "#5c4b2e",
        "reference": """\
Align scope and order with a standard introductory law course for non-lawyers. Modules, in order:
What law is: sources of law (constitutions, statutes, cases, regulations); common law and civil law systems.
Courts and procedure: jurisdiction; trial and appeal; judges and juries; burdens of proof.
Legal reasoning: precedent; statutory interpretation; how lawyers read a case.
Contracts I: offer, acceptance and consideration; formation of a binding agreement.
Contracts II: breach; remedies and defenses; interpreting contracts in general.
Torts: negligence; duty, breach, causation and damages; strict liability in outline.
Property: ownership, possession and easements; real and personal property.
Criminal law: elements of a crime; intent and conduct; defenses; the criminal process.
Constitutional law: the structure of government; fundamental rights; judicial review.
Civil rights and equal protection: discrimination law; free speech in outline.
Business and employment law: agency; business entities; employment rights in general terms.
Capstone: legal thinking and the limits of general information.""",
        "guidance": "This is general information, not legal advice. Say where laws differ by country or by state. Use the United "
                    "States as the default example, with that caveat stated. Explain legal terms when first used. Never invent "
                    "case names or citations; name a case only if it is well known and accurate.",
    },
    "geography": {
        "title": "Geography",
        "tagline": "Places, landscapes, populations and how people and environments interact.",
        "description": "An introduction to geography as a discipline. It covers maps and spatial data, physical systems and "
                       "landforms, population, cities, economic and cultural geography, and human-environment interaction.",
        "category": "Social Sciences",
        "color": "#2a7f62",
        "reference": """\
Align scope and order with a standard introductory college geography course. Modules, in order:
What geography studies: location, place, region and scale; physical and human geography.
Maps and spatial data: map projections; coordinates; reading maps and satellite images.
Earth's physical systems: climate zones; atmospheric and ocean circulation.
Landforms and landscapes: rivers, coasts and mountains; how processes shape them.
Biogeography: where plants and animals live and why; biomes.
Population geography: distribution, density, migration and the demographic transition.
Urban geography: cities; land use; the spread of urban areas.
Economic geography: agriculture, industry and trade; measures of development.
Cultural geography: language, religion and identity across space.
Political geography: borders; states; boundary disputes; resources.
Human-environment interaction: hazards, resources and sustainability.
Capstone: a regional case study that combines the physical and human sides.""",
        "guidance": "Use place names in common English forms and note contested names neutrally. Describe maps and data in "
                    "words. Present border and population questions factually and do not take sides in active disputes.",
    },
    "linguistics": {
        "title": "Linguistics",
        "tagline": "How language works: sounds, words, grammar, meaning and change.",
        "description": "An introduction to the scientific study of language. It covers phonetics and phonology, morphology, "
                       "syntax, semantics and pragmatics, acquisition, variation and change.",
        "category": "Social Sciences",
        "color": "#6b4fa0",
        "reference": """\
Align scope and order with a standard introductory college linguistics course. Modules, in order:
What language is: language versus speech; design features of human language.
Phonetics: how speech sounds are made; consonants and vowels; the International Phonetic Alphabet in outline.
Phonology: sound systems; phonemes and allophones; stress and tone.
Morphology: words and their parts; inflection and derivation.
Syntax I: phrase structure; constituency tests; tree diagrams.
Syntax II: movement; agreement; cross-linguistic variation.
Semantics: meaning of words and sentences; reference; truth conditions.
Pragmatics: implicature; speech acts; context.
Language acquisition: how children learn sounds and words; critical periods; nativist and usage-based views.
Language variation: dialects, sociolects and standardization.
Language change: sound change; grammaticalization; how languages split and merge.
Capstone: how languages are described and why endangered languages matter.""",
        "guidance": "Use examples from many languages, each glossed in plain English. Describe phonetic symbols in words, for "
                    "example 'the sound written with an eng', and explain every technical term when first used. Never claim one "
                    "language is more logical or primitive than another.",
    },
    "accounting": {
        "title": "Accounting",
        "tagline": "Recording, reporting and reading the financial life of a business.",
        "description": "An introduction to financial accounting and its uses. It covers recording transactions, the three "
                       "main financial statements, key judgments such as inventory and depreciation, analysis, and management "
                       "accounting.",
        "category": "Business",
        "color": "#2d5a2d",
        "reference": """\
Align scope and order with a standard introductory college financial accounting course. Modules, in order:
What accounting is: its purpose; users of financial information; the accounting equation.
Recording transactions: debits and credits; journal entries; ledgers.
The trial balance and adjusting entries: accruals and deferrals; depreciation.
The income statement: revenue, expenses and profit; accrual versus cash basis.
The balance sheet: assets, liabilities and equity; working capital.
The statement of cash flows: operating, investing and financing activities.
Inventory and cost of goods sold: methods and their effect on profit.
Receivables and payables: bad debts; estimating uncertain amounts.
Long-lived assets: depreciation methods; disposal; impairment in outline.
Financial statement analysis: ratios for liquidity, profitability and leverage.
Management accounting: cost behavior; break-even analysis; budgeting.
Capstone: reading a company's financial story and what accounts cannot tell you.""",
        "guidance": "Use round, simple numbers spoken in words. Explain debits and credits by their plain meaning, not as "
                    "memorized rules. State that examples are illustrations and not accounting advice, and that standards "
                    "differ (US GAAP and IFRS, in outline).",
    },
    "finance": {
        "title": "Finance",
        "tagline": "Time value of money, risk, markets and how companies and households invest.",
        "description": "An introduction to finance. It covers the time value of money, bonds and interest rates, risk and "
                       "return, diversification, valuation, capital budgeting, financial markets, and personal finance concepts.",
        "category": "Business",
        "color": "#0f6b4f",
        "reference": """\
Align scope and order with a standard introductory college finance course. Modules, in order:
What finance does: saving, borrowing, investing and risk; the role of financial markets.
Time value of money: interest, compounding and present value; annuities.
Interest rates and bonds: how bond prices move with rates; yield to maturity.
Risk and return: expected return; variance and standard deviation; the trade-off.
Diversification: portfolio risk; correlation; why diversification works.
Equity valuation: dividends; price-to-earnings in outline; discounted cash flow.
Capital budgeting: net present value; internal rate of return; payback and its limits.
Corporate finance: capital structure; debt versus equity; cost of capital.
Financial markets and institutions: banks, exchanges and how prices form.
Market efficiency and behavioral finance: evidence, anomalies and bubbles.
Personal finance concepts: budgeting; emergency funds; retirement accounts; inflation; in general terms.
Capstone: thinking about money clearly.""",
        "guidance": "This is education, not investment advice. Do not recommend specific securities, funds or amounts to invest. "
                    "Use round examples and state assumptions, such as interest rates, in words. Explain risk alongside return "
                    "every time.",
    },
    "business-management": {
        "title": "Business Management",
        "tagline": "Strategy, organizations, operations and leading people.",
        "description": "An introduction to management. It covers the functions of management, organizational structure, "
                       "strategy, operations, human resources, leadership, decision making, and organizational change.",
        "category": "Business",
        "color": "#4d5a6b",
        "reference": """\
Align scope and order with a standard introductory college management course. Modules, in order:
What management is: goals; the functions of planning, organizing, leading and controlling.
Organizational structure: functional, divisional and matrix forms; span of control.
Strategy: competitive advantage; Porter's five forces in outline; SWOT and its limits.
Business models and value: how firms earn money; customers and value propositions.
Operations and processes: production, quality and supply chains; lean ideas.
Marketing management in outline: segments, positioning and the marketing mix.
Human resources: hiring; motivation; performance management; theories of motivation.
Leadership: traits, styles and situational leadership; leading teams.
Decision making: data, risk and bias in decisions.
Organizational culture and change: change models; resistance to change.
Ethics, governance and responsibility: stakeholders; compliance.
Capstone: managing an organization as a whole.""",
        "guidance": "Present management theories as models with limits. Use generic or fictional companies in examples, not real "
                    "firms' private data. Avoid promotional language and guru-style claims.",
    },
    "ancient-civilizations": {
        "title": "Ancient Civilizations",
        "tagline": "Mesopotamia, Egypt, Greece, Rome, India and China in depth.",
        "description": "A survey of the major ancient civilizations, from the first cities to the late Roman world, with "
                       "attention to how historians and archaeologists know what they know.",
        "category": "History",
        "color": "#9a6a1f",
        "reference": """\
Align scope and order with a standard introductory college course on the ancient world. Modules, in order:
Why study the ancient world: sources; dating; archaeology; the first cities.
Mesopotamia: Sumer, Akkad and Babylon; writing, law codes and irrigation.
Ancient Egypt: the Nile; pharaohs and the state; religion and burial; Old to New Kingdom.
The Indus Valley civilization: cities, trade and an undeciphered writing system.
Early China: Shang and Zhou; bronze, oracle bones and the Mandate of Heaven.
Ancient Greece: city-states; Athens and Sparta; democracy and philosophy.
The Persian Empire: administration; roads; its contact with Greece.
The Roman Republic: institutions; expansion; crisis and the end of the Republic.
The Roman Empire: emperors; provinces; trade and daily life.
Ancient India beyond the Indus: Vedic culture; the Mauryan empire; Buddhism.
Ancient Americas: Olmec, Maya and Andean civilizations in outline.
Capstone: comparing ancient civilizations; collapse and continuity.""",
        "guidance": "Say how we know what we know: archaeology, inscriptions and later sources. Use 'about' or 'around' for "
                    "uncertain dates, and flag where ancient authors were biased or unreliable. Use common English forms of "
                    "place names and ruler names.",
    },
    "ethics": {
        "title": "Ethics",
        "tagline": "Major moral theories and how they apply to real decisions.",
        "description": "An introduction to moral philosophy. It covers the major ethical theories, how they apply to "
                       "contested questions, and how to reason carefully about moral disagreement.",
        "category": "Humanities",
        "color": "#4f3a7a",
        "reference": """\
Align scope and order with a standard introductory college ethics course. Modules, in order:
What ethics is: moral questions; descriptive versus normative; moral reasoning and intuitions.
Ethical relativism and its challenges; universal moral claims.
Divine command theory and natural law: how each grounds morality.
Kantian ethics: duty; the categorical imperative; respect for persons.
Consequentialism: utilitarianism; Mill and Bentham; the demandingness objection.
Virtue ethics: Aristotle; character and flourishing; virtues in practice.
Contractualism: fairness and justifiable rules.
Applied ethics I: life and death; the main positions on abortion and end-of-life care.
Applied ethics II: animals, the environment and future generations.
Applied ethics III: justice, poverty and distribution; property and rights.
Ethics of technology: privacy, responsibility and autonomy.
Capstone: reasoning through a hard moral case and respecting disagreement.""",
        "guidance": "Present each theory in its strongest form before criticizing it. On contested questions, name the main "
                    "positions and their reasons, and do not tell listeners which to adopt. Treat religious and secular "
                    "traditions with equal respect.",
    },
    "literature": {
        "title": "Literature",
        "tagline": "Reading the great works of world literature and how stories mean.",
        "description": "A guided reading course through major works of world literature, from Homer to the twentieth "
                       "century, with tools for close reading and attention to form, genre and historical context.",
        "category": "Humanities",
        "color": "#7a2e3f",
        "reference": """\
Align scope and order with a standard introductory college survey of world literature. Modules, in order:
What literature is and how to read it: genre, voice and form; close reading.
Epic poetry: Homer's Iliad and Odyssey; oral tradition; heroes and gods.
Greek drama: Sophocles' Oedipus; tragedy and irony; Aristophanes and comedy.
Classical and medieval texts: Virgil's Aeneid; Dante's Divine Comedy in outline.
Renaissance drama: Shakespeare's language and staging; a major tragedy.
The rise of the novel: Cervantes' Don Quixote; Defoe and realism.
Romanticism: poetry of nature and the self; Wordsworth, Keats and Mary Shelley.
Nineteenth-century novels: Austen, Dickens and Tolstoy; social worlds in fiction.
Modernism: Woolf, Joyce and stream of consciousness; the break with realism.
Twentieth-century world literature: postcolonial voices and magic realism.
Poetry across the ages: the sonnet; meter; free verse.
Capstone: how literary works mean and how traditions compare.""",
        "guidance": "Quote only short passages from public-domain works, naming the author and work. Do not closely paraphrase "
                    "modern copyrighted books. Describe competing readings of a text and who has held them.",
    },
    "art-history": {
        "title": "Art History",
        "tagline": "Painting, sculpture and architecture from the caves to the modern era.",
        "description": "A survey of Western and world art and architecture, from prehistory to contemporary movements, "
                       "with tools for looking at works and reading their historical context.",
        "category": "Humanities",
        "color": "#a0456a",
        "reference": """\
Align scope and order with a standard introductory college art history survey. Modules, in order:
How to look at art: form, content and context; the vocabulary of visual analysis.
Prehistoric art: cave painting; figurines; what we can and cannot know.
Ancient Egypt and Mesopotamia: sculpture; monuments; the ideal figure.
Greek art: the architectural orders; Classical sculpture; proportion.
Roman art and architecture: portraiture; engineering; the dome.
Byzantine and medieval art: icons; Gothic cathedrals; manuscript illumination.
Renaissance art: perspective; Leonardo, Michelangelo and Raphael.
Baroque and Dutch painting: light, drama and everyday life.
Neoclassicism, Romanticism and realism: the nineteenth century.
Impressionism and post-impressionism: light, color and the new painting.
Modern and contemporary art: cubism; abstraction; later movements.
Capstone: art, society and the question of what art is.""",
        "guidance": "Images are not shown, so describe works in words a listener can picture: subject, medium, composition, "
                    "color and scale. Name artists and works accurately, with dates as 'about' where uncertain.",
    },
    "music-theory": {
        "title": "Music Theory",
        "tagline": "Notes, scales, harmony, rhythm and form, explained for the ear.",
        "description": "An introduction to the grammar of Western music. It covers pitch, scales and keys, intervals, rhythm, "
                       "chords and harmony, melody, form, and modal and twentieth-century approaches.",
        "category": "Arts",
        "color": "#3a6fa0",
        "reference": """\
Align scope and order with a standard introductory college music theory course. Modules, in order:
Sound and pitch: frequency and octaves; the chromatic scale; enharmonic spellings.
Scales and keys: major and minor scales; key signatures; relative keys.
Intervals: naming and sizing intervals; consonance and dissonance.
Rhythm and meter: note values; time signatures; syncopation.
Chords: triads; inversions; seventh chords in outline.
Harmony and function: tonic, dominant and subdominant; cadences.
Voice leading: smooth motion between chords.
Melody and phrase: motives; phrase structure; period form.
Form: binary, ternary, rondo and sonata form, heard by ear.
Modes and other systems: Dorian, Mixolydian, pentatonic and blues.
Twentieth-century approaches: impressionism; atonality; serial ideas in outline.
Capstone: listening analytically and connecting theory to what you hear.""",
        "guidance": "Music is heard, so use no staff notation or tablature. Name notes in words ('C sharp', 'the fifth "
                    "degree of the scale'). Illustrate with familiar songs and progressions described in words.",
    },
    "rhetoric-and-writing": {
        "title": "Rhetoric & Writing",
        "tagline": "How to argue, persuade and write clearly.",
        "description": "A practical course in argument, persuasion and clear writing. It covers the rhetorical situation, "
                       "classical appeals, structuring arguments, evidence, style, revision and speaking.",
        "category": "Humanities",
        "color": "#5b6b1f",
        "reference": """\
Align scope and order with a standard introductory college writing and rhetoric course. Modules, in order:
What rhetoric is: the rhetorical situation; audience, purpose and context.
Ethos, pathos and logos: credibility, emotion and reasoning.
Classical arrangement: invention, arrangement, style, memory and delivery in outline.
Structuring an argument: claims, evidence and warrants (the Toulmin model).
Evidence and sources: judging sources; citing fairly; avoiding plagiarism.
Clarity and style: sentence structure; cutting clutter; active voice.
Paragraphs and organization: topic sentences; transitions; cohesion.
Writing for different audiences: essays, reports and public writing.
Persuasive writing: counterarguments; concession; framing.
Revision and feedback: drafting and editing as separate tasks.
Speaking and presenting: structure, delivery and listening.
Capstone: writing one complete argument from start to finish.""",
        "guidance": "Give concrete, practical advice with short examples. Do not moralize about any political view, and model "
                    "fair argument by stating the other side well.",
    },
    "latin": {
        "title": "Latin",
        "tagline": "The language of Rome, the church and centuries of scholarship.",
        "description": "An introduction to Latin grammar and reading. It covers pronunciation, the case system, verbs, "
                       "and the subjunctive, with graded reading from public-domain Roman authors.",
        "category": "Languages",
        "color": "#8a2d1f",
        "reference": """\
Align scope and order with a standard introductory college Latin course. Modules, in order:
The alphabet and pronunciation: classical and ecclesiastical pronunciation, described in words.
Nouns and cases: nominative, genitive, dative and accusative; the first declension.
The second declension and adjective agreement.
Present-tense verbs: the four conjugations; personal endings; the verb 'to be'.
Third-declension nouns and their irregular patterns.
Imperfect, future and perfect tenses; reading time in Latin.
Pronouns and demonstratives.
Infinitives, indirect statement and subordinate clauses in outline.
Participles and the ablative absolute.
The subjunctive: purpose and result clauses; conditionals.
Reading Latin: sentence analysis; short passages from Caesar and Cicero, with translation.
Capstone: Latin's legacy in English vocabulary, law and the church.""",
        "guidance": "Write Latin words in ordinary spelling with their English meanings. Describe pronunciation in words, not "
                    "with phonetic symbols. Quote only public-domain Latin texts, with their translations and the author named.",
    },
    "koine-greek": {
        "title": "Koine Greek",
        "tagline": "The Greek of the New Testament and the early church.",
        "description": "An introduction to the Greek of the New Testament. It covers the alphabet, nouns, the verb system, "
                       "participles, and reading from public-domain texts.",
        "category": "Languages",
        "color": "#1f5e8a",
        "reference": """\
Align scope and order with a standard introductory college course in New Testament Greek. Modules, in order:
The alphabet and pronunciation in outline; transliteration explained.
Nouns and the article: first and second declensions.
Present and imperfect tenses; personal endings.
The aorist and future tenses.
Third-declension nouns and adjective agreement.
Pronouns and prepositions.
Middle and passive voices.
Participles: function and common constructions.
The subjunctive and imperative moods.
Clause types: relative clauses; the genitive absolute in outline.
Reading short passages from the Gospel of John, with a word-for-word public-domain translation.
Capstone: how Koine Greek shaped the New Testament; reference tools and translations.""",
        "guidance": "The voice cannot read Greek script aloud, so write Greek words in transliteration with their English "
                    "meaning, and name the letters in words. Keep scripture quotations to the public-domain KJV or WEB, word "
                    "for word. Describe scholarly disagreement on translation neutrally.",
    },
    "biblical-hebrew": {
        "title": "Biblical Hebrew",
        "tagline": "The language of the Hebrew Bible, from alphabet to reading.",
        "description": "An introduction to the Hebrew of the Hebrew Bible. It covers the consonants and vowels, nouns, "
                       "verbs and their stems, and reading from public-domain texts.",
        "category": "Languages",
        "color": "#4f6f2a",
        "reference": """\
Align scope and order with a standard introductory college course in biblical Hebrew. Modules, in order:
The consonants: transliteration; the letters described in words.
Vowels, pointing and syllables: how vowel signs work; reading words aloud.
Nouns: gender, number and the definite article.
Adjectives and noun phrases.
The qal stem: perfect and imperfect in outline.
The verbal stems: niphal, piel and hiphil overview.
Pronouns and suffixes.
Prepositions and the construct chain.
The waw-consecutive and narrative time.
Clause types and word order.
Reading short passages from Genesis 1 in transliteration, with a public-domain translation.
Capstone: how Hebrew grammar helps reading; using lexicons and grammars responsibly.""",
        "guidance": "Transliterate Hebrew words and describe the letters in words; do not use Hebrew script in the spoken text. "
                    "Quote scripture only from the public-domain KJV or WEB, word for word. Present scholarly disagreement on "
                    "grammar and dating neutrally, and respect Jewish and Christian traditions equally.",
    },
    "christian-apologetics": {
        "title": "Christian Apologetics",
        "tagline": "The classic arguments and evidence offered for the Christian faith.",
        "description": "A college-level survey of the arguments Christian thinkers have offered for their faith, presented "
                       "as their advocates would state them, together with the main objections and responses.",
        "category": "Theology & Religion",
        "color": "#2b4a7a",
        "reference": """\
Align scope and order with a standard introductory course in philosophy of religion and Christian apologetics. Modules, in order:
What apologetics is: defending and explaining belief; faith and reason; the role of argument.
Arguments for God's existence: cosmological and teleological arguments, with objections.
The moral argument and the problem of evil: the strongest objections and responses.
The reliability of the New Testament: manuscripts, dating and historical method; what scholars agree on.
The resurrection of Jesus: the main historical arguments, positions and critiques.
Miracles and natural law: Hume's argument and the responses to it.
Science and faith: the conflict thesis in history; contemporary positions.
Religious experience and pluralism: how competing truth claims are evaluated.
Christian ethics and public life: arguments about morality, presented fairly.
Responding to objections: Christian answers to atheism and secular critiques.
Apologetics in history: Augustine, Aquinas, Pascal and Lewis in outline.
Capstone: judging the strength of arguments and charity in disagreement.""",
        "guidance": "Present each argument as its advocates would, then name the strongest objections and responses. Say where "
                    "historians or philosophers disagree. Do not dismiss other faiths or non-believers, and never invent "
                    "quotations. Quote scripture only from the public-domain KJV or WEB, word for word.",
    },
    "world-religions": {
        "title": "World Religions",
        "tagline": "The beliefs, practices and histories of the world's major religions.",
        "description": "A respectful survey of the world's major religious traditions and some of the smaller ones. Each "
                       "is described in its own terms, with its texts, practices, history and internal diversity.",
        "category": "Theology & Religion",
        "color": "#7a6a2a",
        "reference": """\
Align scope and order with a standard introductory college course in world religions. Modules, in order:
What religion is: definitions; beliefs, practices, community and texts; studying religions respectfully.
Hinduism: the Vedas and Upanishads; karma, dharma and devotion; major traditions.
Buddhism: the Four Noble Truths; the Eightfold Path; Theravada, Mahayana and Vajrayana in outline.
Judaism: Torah; covenant; practice; the diaspora and modern movements.
Christianity: core beliefs; the Bible; major traditions East and West.
Islam: the Quran; the Five Pillars; Sunni and Shia; law and ethics.
Sikhism: Guru Nanak; the Guru Granth Sahib; community practice.
Chinese traditions: Confucianism and Daoism; ancestors and harmony.
Indigenous religions: diversity; oral traditions; relationship with land.
Secular worldviews and new religious movements: non-belief and modern trends.
Religion and society: law, politics, gender and art across traditions.
Capstone: comparing religions fairly; what they share and where they differ.""",
        "guidance": "Describe each tradition in its own terms, using the names adherents use, and note internal diversity. Do not "
                    "present any religion as true or false, and avoid caricature. Quote sacred texts only from public-domain "
                    "translations, briefly, with the source named.",
    },
    "engineering-basics": {
        "title": "Engineering Basics",
        "tagline": "Forces, materials, circuits and how engineers design things that work.",
        "description": "An introduction to engineering principles: units and estimation, statics, materials, structures, "
                       "fluids, heat, dynamics, electricity, design and failure analysis.",
        "category": "Engineering & Technology",
        "color": "#4a5a66",
        "reference": """\
Align scope and order with a standard introductory college engineering course. Modules, in order:
What engineering is: design, analysis and constraints; the engineering method; estimates.
Units and dimensional analysis: SI units; conversions; order-of-magnitude estimates.
Statics: forces, moments and equilibrium; free-body diagrams.
Materials: stress, strain and Hooke's law; steel, concrete, wood and composites.
Beams and structures: bending; loads; why bridges and buildings stand.
Fluids: pressure; buoyancy; flow in pipes; pumps in outline.
Heat and energy: heat transfer; efficiency; thermodynamics basics.
Dynamics: Newton's laws; work and energy; vibration in outline.
Electricity basics: charge, current and voltage; Ohm's law.
The design process: requirements; prototypes; testing; failure analysis.
Safety, reliability and risk: factors of safety; famous failures and what they taught.
Capstone: engineering a simple system from requirements to test.""",
        "guidance": "Explain principles, not construction recipes. Do not give instructions for building structures, vehicles or "
                    "devices that could cause injury. Use SI units spoken in words, and round numbers.",
    },
    "electronics": {
        "title": "Electronics",
        "tagline": "Current, voltage, components and the circuits inside every device.",
        "description": "An introduction to electronic circuits: charge, current and voltage, resistors, capacitors and "
                       "inductors, diodes and transistors, amplifiers, digital logic, and signals.",
        "category": "Engineering & Technology",
        "color": "#1e7a6e",
        "reference": """\
Align scope and order with a standard introductory college electronics course. Modules, in order:
Charge, current and voltage: what they are; units; the water analogy and its limits.
Resistance and Ohm's law: resistors; series and parallel circuits.
Kirchhoff's laws: current and voltage rules; analyzing a simple circuit.
Capacitors and inductors: storing energy; charging and discharging in words.
Alternating current: frequency and phase in outline.
Diodes: semiconductors; rectifiers; light-emitting diodes.
Transistors: switching and amplification; the transistor as a valve.
Operational amplifiers: ideal behavior; common circuits in outline.
Digital electronics: logic levels; gates; binary numbers.
Sensors and signals: analog to digital conversion; sampling in outline.
Power electronics and batteries: regulators, chargers and energy storage.
Capstone: how a modern device is built from these parts.""",
        "guidance": "This is general education. Do not give instructions for working on household (mains) electricity or "
                    "high-voltage equipment; say that such work needs a qualified professional. Describe circuits in words, "
                    "and use simple, round component values in examples.",
    },
}

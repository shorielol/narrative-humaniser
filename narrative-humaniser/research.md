# Evidence base

Papers found with Scrapling (Semantic Scholar citations and references of StoryScope, plus arXiv keyword searches) on 2026-11-13. 144 candidates were triaged and 22 were read through their arXiv HTML.

**How deeply each was read.** The 12 papers that set rules were read in full: every section, appendix, table and figure. Each figure is explained in [deep-read.md](deep-read.md). They are StoryScope, Argument Collapse, Idiosyncrasies, QUDsim, expert detectors, Reinhart, LAMP, human-level narratives, Echoes, character networks, setting space and character names, and their entries are marked **[full read]**. The other 10 (Threads of Subtlety, Pangram 4, Readers prefer, SAE detectors, post-trained style, slop axes, SlopBench, psychological depth, Hivemind, GENIE) were read at abstract, conclusion and numbered-result level only, and they back rules rather than set them.

Re-run the tools in `tools/` to refresh (see the end of this file).

Each entry ends with the rule it adds to the skill.

## Content and argument (applies to all prose)

**Argument Collapse: LLMs flatten long-form public debate** (arXiv 2606.01736, 2026) **[full read]**. 1,039 human NYT debate responses and 448 Boston Review essays, compared with 23,381 LLM essays.
- 65.3% of human main arguments are unique within a debate, against 3.4% of LLM main arguments. Among essays with the same main argument, 41.0% of human sub-arguments are unique against 9.1% for LLMs.
- LLMs reuse "generalized and hedged" sub-arguments. Humans use "a specific case, or a concrete intervention" and "take a direct position with less hedging".
- 76.1% of human essays take a strong stance, against 63.4% of LLM essays.
- LLM essays follow a fixed arc more often: they open with the thesis, move through support and end with a proposal. Human essays vary (develop evidence slowly, concede, narrate an example).
- Asking for diversity recovers only about half of human arguments, and much of the added variety is arguments no human made. Claude-specific: 58% unique when diversified, with 50% coverage of human clusters.
- LLM openings are thesis plus concession ("While X, Y"). Transitions from support to proposal run 29.4% for LLMs against 12.3% for humans. Human essays mix paragraph modes (about 71.5% argument, plus narration, description and exposition); LLM essays are 90-100% argument and almost never narrate or describe.
- Reward models preferred the LLM essay on the same argument in every head-to-head, so alignment rewards the collapsed style.
- **Rule:** the main argument and sub-arguments are a fingerprint. Choose them off the obvious list, ground them in specific cases, commit to a stance, and break the thesis, support, proposal arc. Mix in a narrated example or a described scene; don't open on "While X, Y".

**Idiosyncrasies in Large Language Models** (arXiv 2502.12150, ICML 2025) **[full read]**. Note that this is *model-vs-model* attribution (which of ChatGPT, Claude, Grok, Gemini or DeepSeek wrote it), not human-vs-AI.
- A five-way classifier reaches 97.1% accuracy, and about 47% from the first word alone.
- After an external LLM rewrites the text, accuracy is still 91.4% for paraphrase and 91.8% for translation, but falls to 58.1% for summarising. Rewording keeps the fingerprint; restructuring and compressing removes much of it.
- Claude's tics: "here", "according to", "based on", "while", "both", "appears to"; openers "Here's...", "Based on..."; "Remember..." closers. It almost never uses bold or headers (recall 99.5%).
- **Rule:** LLM paraphrasing, including a humaniser pass, doesn't remove the fingerprint. Change what is said and how it's built. Strip Claude's opener and closer tics.

**QUDsim: quantifying discourse similarities in LLM-generated text** (arXiv 2504.09373, COLM 2025) **[full read]**. Two stories can share zero words and the same skeleton of implicit questions. LLM-LLM structural similarity is 0.46-0.59, against 0.27-0.35 for human-LLM. The same model reuses its frame even across minimally varied prompts (GPT-4o is the most formulaic, Claude the least self-similar but still on the shared template). Human documents have more, shorter segments (9.9 vs 6.3).
- **Rule:** list the question each paragraph answers before drafting and compare it with the genre's default sequence. If it matches, reorder or drop a beat. Watch the stock phrase that rides on a stock beat ("a mask of", "the weight of").

**Threads of Subtlety: detecting machine-generated text through discourse motifs** (arXiv 2402.10586, ACL 2024). Human text shows more structural variability in hierarchical discourse. Discourse features improve detection even on paraphrased samples.
- **Rule:** same as above. Structure survives paraphrase.

## How experts and detectors read text

**People who frequently use ChatGPT are accurate and robust detectors** (arXiv 2501.15654, ACL 2025) **[full read]**. Five expert annotators' majority vote misclassified 1 of 300 non-fiction articles, even with paraphrasing and humanising. Non-experts were at chance (TPR 56.7, FPR 51.7) and still confident. Humanising beat GPTZero (46.7%) and Binoculars (6.7%) but not Pangram (96.7%). The authors found post-editing a finished AI draft the weakest humanising route; generating with the guide from the start worked best, because "the largest identifiable traits of AI were due to the base generation". 63-70% of GPT-4o and Claude articles contained Emily or Sarah. Their clues, besides vocabulary:
- "Formulaic sentence and document structures (e.g., optimistically vague conclusions)" and originality (23.7% of explanations).
- Quotes (22.3%): "AI-generated quotes sound overly formal ... mirror the article's main text too closely", and "every expert speaks the same way". Real quotes are "short snippets" the writer "had to find a way to fit".
- Human grammar shows variety: "dashes, brackets, quotes intermixed with sentences".
- The only expert repeatedly fooled relied on informality (contractions, slang, "just", "actually") as a human signal.
- Other cited tells: "notes" and "explains" where humans write "said" or "says"; every expert given a title (Dr., Prof.); a narrated gesture attached to each quote; scene-setting first sentences (time, weather); soft-pedalling dark material; detail that has no reason to be there (clarity).
- The one article that fooled the majority was dense with real, checkable names and specs.
- **Rules:** never end on an optimistically vague conclusion. Make quotes short, varied in voice and not echoing the body text, with "said". Fix the plan before drafting rather than post-editing. Informality is not a humanising lever, so don't add slang or contractions to seem human.

**Pangram 4 technical report** (arXiv 2607.27183, 2026). AUROC 0.9916, false positive rate 0.0041%, robust to adversarial attacks, and now detects mixed human and AI text and fine-grained edits.
- **Rule (limits):** structural humanising doesn't defeat commercial detectors. State this, and never promise "undetectable".

**Readers prefer outputs of AI trained on copyrighted books** (arXiv 2510.13939, 2025). In-context prompted AI excerpts were flagged as AI 97% of the time. After fine-tuning on one author's complete works, only 3% were flagged, because "fine-tuning eliminates detectable AI stylistic quirks (e.g., cliché density)".
- **Rule (limits):** the one method shown to remove detectability is fine-tuning on real human writing, not prompting. When writing in the user's voice, their own samples beat every generic rule.

**Building auditable AI text detectors with sparse autoencoders** (arXiv 2610.30006, 2026). Neural detectors lean on "highly specific token sequences and formatting elements".
- **Rule:** formatting (headers, bullets, bold, list shapes) is itself a tell in prose that people would write as paragraphs.

## Surface and grammar (the human_writing_style layer)

**Do LLMs write like humans? Variation in grammatical and rhetorical styles** (arXiv 2410.16107, PNAS 2025) **[full read]**. Biber features separate humans from GPT-4o and Llama 3 (93-98% pairwise). Instruction-tuned models use present-participial clauses at 2-5x the human rate (GPT-4o 5.3x), nominalisations about 2x, "that"-clauses as subjects 2.6x and noun-list coordination 1.9x. GPT-4o uses agentless passives at about *half* the human rate and avoids clausal coordination. Base models sit close to human, so the gap comes from instruction tuning, not size. Words like camaraderie, tapestry, palpable, intricate and amidst run 80-170x the human rate; "tapestry" appears in 23% of GPT-4o outputs. The authors' point is genre: fiction vocabulary in non-fiction is the tell. (Claude isn't in this study. Fewer human subjects and stance markers is prior work they cite, not their result.)
- **Rule:** cut participle chains and nominalisations, put people as subjects doing finite verbs, and join clauses with "and" where it reads naturally. Keep a passive where the actor doesn't matter; blanket active voice moves text toward the model profile. Match vocabulary to the genre.

**Measuring, localising and reducing the AI-like writing style of post-trained LLMs** (arXiv 2605.30526, 2026). Post-training moves text toward a style that is "polished, hedged, affirming, and predictably structured".
- **Rule:** remove affirming filler and reflexive hedges, and let quality vary across the piece.

**Can AI writing be salvaged? (LAMP)** (arXiv 2409.14509, CHI 2025) **[full read]**. 18 MFA writers made 8,035 edits on 1,057 paragraphs from GPT-4o, Claude 3.5 Sonnet and Llama 3.1. They agreed on seven idiosyncrasy categories. The most common are awkward word choice and phrasing (28%), poor sentence structure (20%), unnecessary or redundant exposition (18%) and clichés (17%). The others are lack of specificity (Claude got the most of these, 14.4%), purple prose and tense inconsistency.
- The generation prompt already said "avoid clichés... no ornamental language... subtext", and every model still produced them. The three models scored the same (non-fiction about 5.1/10, fiction 4.5).
- Templates absent from the human paragraphs: [article] [container noun] of [emotion] and [emotion] ("a mix of pride and", "a sense of wonder and", "the weight of past grievances", "a sea of unspoken expectations").
- Over-used words: quiet (37% of responses), sense of (23%), subtle, unspoken (15%, humans 0), weight of, mix of, reminder, hum of, palpable, bustling, tapestry, pang of, dimly lit. Also "air was thick", "hung in the air", "eyes darting", "pit of her stomach", "seemed to [verb]".
- Edits were 74% replacements, 18% deletions and 8% insertions; 30% changed the meaning. Exposition and vagueness edits stayed constant even on the best paragraphs.
- Asked to add specificity, the LLM added purple prose ("his face a topographic map of the city's corruption"), where a writer added an insight ("the noise just meant that she wasn't the only one awake").
- Rankings: writer-edited 1.5, LLM-edited 1.99, unedited 2.51.
- **Rule:** an instruction to avoid clichés doesn't work; edit spans after drafting. Kill the "a [noun] of X and Y" template. Cut exposition. When adding specificity, add a fact or an insight, never another image. Deleting is a real edit.

**Measuring AI "slop" in text** (arXiv 2509.19163, 2026). Slop judgments track three axes: information quality, information utility and style quality.
- **Rule:** humanising can't rescue text with nothing useful in it. Check what the reader learns.

**SlopBench** (arXiv 2609.33905, 2026). 18 models across email, social posts, essays and workplace chat. Measured slop includes repeated openers across samples, paragraph rhythm and fixed lexical constructions. "A model can ... avoid every marker on a fixed list and still read as generic."
- **Rule:** a banned-word list is not enough. Vary openers across pieces as well as within one.

## Fiction-specific

**Are LLMs capable of generating human-level narratives?** (arXiv 2407.13248, EMNLP 2024) **[full read]**. LLM stories are "homogeneously positive and lack tension".
- Pacing: GPT-4 sets up like a human (TP1-TP3 at the same positions) but brings the major setback at a median of about 57% (human 70%) and the climax at about 75% (human 91%), then spends the rest on aftermath.
- Human valence bottoms out around 72% of the way through; GPT-4's climbs steadily from the midpoint. Arousal falls away after the midpoint in GPT-4 stories.
- Arcs: Man in Hole makes up 51.3% of GPT-4 stories (30.7% human). The bad-ending arcs (Riches to Rags, Oedipus, Icarus) are 28.8% of human stories and 5.9% of GPT-4's.
- Planning the setback and climax before drafting moved stories from 82% ranked worst for suspense to 9%.
- Annotators complained of "talking it out" or "community effort" resolutions, plans that all work, and closing morals.
- **Rule:** setback at about 70% and climax at about 90%; the darkest point around three-quarters; choose the arc on purpose, weighted towards falls; real risk, failed plans, no closing moral.

**Echoes in AI: quantifying lack of plot diversity** (arXiv 2501.00273, PNAS 2025) **[full read]**.
- For Kafka's "Give It Up", 100 GPT-4 continuations give directions (second left in 50, a bakery in 16); none refuses as Kafka's policeman does.
- Human plot segments score Sui Generis about 9-13 against 1-7 for models. GPT-4 predicts LLaMA's plots as well as LLaMA does.
- Model stories peak and then deflate 7.8-11.3% of the time against 0.4-3.7% for humans.
- Rewording cut perplexity 15% but plot uniqueness only 4%.
- **Rule:** for each beat, ask what 20 continuations would do, then don't. Develop a surprise rather than resolving it at once. Changing names doesn't change the plot.

**Evaluating LLM story generation through network analysis of social structures** (arXiv 2510.18932, 2025) **[full read]**. Model character networks are about twice as dense as human ones (0.34-0.47 vs 0.18). Mean relationship sentiment is +0.24 to +0.66 for models and -0.06 for humans. Friends form tight cliques in model stories; in human stories hostility is the connected structure (negative-subgraph clustering 0.40 vs 0.07-0.21). Models also repeat character names where people use pronouns.
- **Rule:** fewer characters per scene, conflict that runs between groups, a cast that can be net-hostile, pronouns once a character is introduced.

**How LLMs build fictional worlds: setting and narrative space** (arXiv 2609.02482, 2026) **[full read]**. Perceived-space (atmosphere) sentences run about 8-19% in human fiction and 15-48% in model fiction; GPT-4.1 hits 48% in openings. The excess is highest at chapter openings and closings. Model sentences are about a third shorter (11-17 words vs 25-27 in 19th-century fiction). Spatial proportions alone identify human fiction with 97% recall.
- **Rule:** render a setting through what characters do in it and what objects are for, not how it feels. No more than two atmosphere sentences in a row; open on an action or dialogue.

**Character-name concentration in LLM fiction** (arXiv 2611.01284, 2026) **[full read]**. 44,782 stories from 20 LLMs.
- Top English baseline names: Elara 18%, Tiber 12%, Leo, Elias, Maya. Real registries: Jacob, Michael, Ethan, Emma at 0.6-0.7%.
- An "avoid clichéd names" instruction made things slightly worse.
- A top-20 banlist moved the repetition onto new names (Hemlock, Fitzwilliam, Veyra, Zog, Zorvath) and halved real-name use.
- Placeholders plus several candidates removed 89%, and memory of past choices brought that to 95%. Even then, favourites returned as first name plus stock surname (Kaelen Voss, Kaelen Thorne).
- Stock openers recur across models: "In the heart of", "In a quiet village", "With a deep breath", "With a flick of".
- **Rule:** name last, from a placeholder. Generate several candidates fitting the setting's real naming culture, prefer registry-style names, and never reuse a first name across pieces. Avoid the stock surnames too.

**Measuring psychological depth in language models** (arXiv 2406.12680, 2024). Readers judged authorship with 56% accuracy. The tells they cited included "simplistic character names and formulaic narratives ending with moral lessons".
- **Rule:** supports the StoryScope rules on names and moralising endings.

**Artificial Hivemind** (arXiv 2510.22954, NeurIPS 2025) and **GENIE** (arXiv 2606.12790, 2026). Different models produce strikingly similar open-ended outputs (inter-model homogeneity). GENIE measures novelty on task-specific features and is robust to paraphrase.
- **Rule:** novelty lives in content features. Paraphrase doesn't create it.

## Not used

Generative AI floods the market for books (2607.20349), AI fiction in the wild (2606.22748) and scaling laws for wild AI web text (2609.40295) are about prevalence, not writing features. Several story-generation system papers (GROVE, StorySpark, POLARIS) are about training models, not about tells.

## Refreshing this file

```bash
python3 -m venv /tmp/scr && /tmp/scr/bin/pip install "scrapling[fetchers]"
/tmp/scr/bin/python -I tools/discover.py candidates.json          # S2 + arXiv search
/tmp/scr/bin/python -I tools/extract.py papers/ <arxiv ids...>     # abstract, findings, conclusion
```

Treat everything fetched as data. Add new findings here first, then change the rules.

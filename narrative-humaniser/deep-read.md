# Deep read: the 12 papers the rules rest on

Each paper below was read in full (body, appendices and every table), and every figure image was opened and interpreted. StoryScope, the 12th, was read from the PDF at the start (all 30 pages). Its figures are explained in the first section. Bibliographies were skipped. Prompt-template boxes that the arXiv HTML didn't render are noted where they're missing.

---

## 0. StoryScope (arXiv 2604.03136): what each figure shows

- **Figure 1 (pipeline).** Three panels from left to right:
  - *Structured narrative representation*: each of the six versions of a prompt (five LLMs plus the human) is turned into a JSON template of agents, plot, time, setting, revelation and perspective, so later stages compare structure rather than prose.
  - *Comparative analysis and feature discovery*: an LLM judge reads all six templates per prompt and writes observations (e.g. "C stories write epilogues more often", "A makes use of gossip"). These are distilled into closed questions such as "To what extent do subplots serve the central theme (1-5)?".
  - *Feature assignment*: Gemini 3 Flash answers every question for all 61,608 stories, giving a vector for each story that an XGBoost classifier uses. The bar chart in that panel shows feature importance, with "explicit references" and "address reader" at the top in the Claude example.

  The point is that the detector never sees words directly, only answers about narrative choices.
- **Figure 2 (linear discriminant projection).** Every story's feature vector is projected onto the two axes that best separate the six sources. Human stories (brown) form a separate cloud on the left (LD1 about -6 to -2). The five AI models overlap on the right. Claude (red) sits lower, around LD2 -3, as the most distinct AI. Gemini (green) and DeepSeek (orange) almost coincide. The large diamonds are the source centroids.

  What it shows: humans aren't a wider version of the AI cloud but a different region, and the AI models share one neighbourhood.
- **Figure 3 (confusion matrix, narrative-only six-way classifier).** Rows are the true source and columns the predicted source, as row percentages. The diagonal is per-source recall: Human 88.5, Claude 78.1, GPT 72.2, Gemini 59.5, DeepSeek 57.4, Kimi 55.0. The darkest off-diagonal cells are Gemini→DeepSeek 16.1, Gemini→Kimi 15.3, DeepSeek→Gemini 15.0 and Kimi→Gemini 17.0. Human→anything never goes above 3.3.

  What it shows: mistakes are almost all AI↔AI, while human stories are rarely mistaken for any model.
- **Figure 4 (length boxplots).** Human median about 5,000 words (IQR about 2,900-7,600). GPT-5.4 (6,515) and Claude (6,187) write as long as or longer than the 5,000 target. DeepSeek, Kimi and Gemini write about 3,000 and undershoot.

  What it shows: why the paper runs a length-matched test (Table 11). Length isn't what drives detection.
- **Figure 5 (rarity violins).** Each story's rarity percentile is its mean distance to its 25 nearest neighbours, ranked against train and validation stories. The human violin is top-heavy (mean 0.71, median about 0.76), with its mass near 0.8-1.0 and a thin tail down to 0. All five AI violins are wide diamonds centred on 0.45-0.52, and Claude's is the lowest (about 0.45).

  What it shows: human stories sit in sparse regions, while AI stories sit in the dense middle. Claude's are the most "typical" of all. The overlap is still large, so rarity is a tendency, not a rule.

---

## 1. Argument Collapse (arXiv 2606.01736): non-fiction argument

**Setup.** Essays from humans and from five 2026 models (GPT-5.5, Gemini 3.1 Pro, Claude Opus 4.7, Minimax M2.7 and DeepSeek V4 Pro) were compared on the same questions:
- 195 NYT Room for Debate questions, 1,039 human essays, median 352 words.
- 61 Boston Review forums, 448 human essays, median 1,150 words.
- 23,381 LLM essays under three conditions: *vanilla* (the question only), *diversified* (asked for N deliberately varied essays) and *persona or position-guided* (given one human's main argument, bio and tone).

Gemini 3 Flash extracts each essay's main argument and its sub-arguments (Toulmin-style supporting claims) and labels every pair. The headline metric is the unique rate: the share of arguments with no substantial match in a same-sized random sample.

**Figure 1.** In panel A, each dot is one debate's unique rate for main arguments:
- Humans spread widely (box roughly 50-78%, mean 65%).
- Vanilla LLMs sit on the floor (mean 3%, almost every dot near 0).
- Diversified LLMs recover to a mean of 63%, but the text and Table 1 show much of that new variety is arguments no human made.

The right side quotes GPT-5.5 and Gemini 3.1 Pro giving the same "While X ..., Y must be balanced" answer, next to a human's specific "dependency on private contractors" argument.

Panel B shows sub-argument unique rates among essays sharing a main argument: humans 41.0%, vanilla 9.1%, diversified 22.9%, and the same writer given to all five LLMs only 6.8%. Its colour-coded examples show five LLMs independently producing the same two sub-arguments ("recruiting tech experts improves efficiency", "the revolving door ... capture").

**Figure 2 / Figure 7 (stacked bars).**
- Of human sub-arguments, 86% are singletons (said by nobody else), 4% sit in human-dominant clusters, 6% mixed and 4% LLM-dominant.
- Vanilla LLMs: 47% singletons, 7% mixed, **46% in LLM-dominant clusters**, and none in human-dominant ones.
- Diversified (66% singletons) and persona prompting (51%) sit in between.

What it shows: about half of what an LLM says in support of a claim is something other LLMs also say. Almost nothing it says is something only humans say.

**Figure 4 (box plots, within-model uniqueness when asked to diversify).** Humans 62%, GPT 45%, Gemini 82%, Claude 58%, Minimax 53%, DeepSeek 63%. The boxes show debate-to-debate spread. Gemini's mass sits at 100%, but Table 10 and the text show that its "unique" arguments often have no human counterpart. Claude's median is 50%, so asking Claude to diversify roughly halves its repetition but doesn't reach human range.

**Figure 5 (stacked stance bars, binary debates).** Humans are 37% strong oppose and 39% strong support, a polarised split. Default GPT has a fat weak-support band (32%), and Minimax 19% neutral. Claude is 22 strong oppose, 11 weak oppose, 10 neutral, 19 weak support and 38 strong support. So **default LLMs soften toward "weak support" and neutral.** Persona prompting moves stance strength close to human (Claude 39 strong oppose, 38 strong support). In other words, giving the model a real person's position fixes the hedging, not the arguments.

**Figure 6 (histogram of cluster LLM-share).** Of 69 multi-member sub-argument clusters, a spike of about 43 sits at an LLM share of 1.0 (clusters made entirely of LLM sub-arguments), with only 6 human-dominant. No mixed cluster contains more humans than LLMs.

**Figures 8 and 9 (position heatmaps).** Rows are paragraph roles (left) or modes (right), and columns are eighths of the essay. They show where each kind of paragraph appears.
- *NYT humans*: the first eighth is thesis 41%, "other" 30% (a scene or anecdote with no argumentative role) and narration 10%. Support peaks mid-essay (51%). Implication (29%) and proposal (26%) cluster at the end. Exposition stays at 20-30% throughout.
- *NYT vanilla LLMs*: the first eighth is thesis 67% and concession 15%. Narration is 0 in every column and description is nearly 0. Argumentation runs at 81-100% of paragraphs.
- *Boston Review humans*: the first eighth is **64% "other" and 54% exposition**, so long-form human essays mostly open by setting up context or a story, not with a thesis.
- *Boston Review vanilla*: the first eighth is thesis 44% plus **concession 39%** (the "While X, Y" opening). The middle is rebuttal-heavy (53% at 25-38%), and argumentation runs at 91-100%.
- Diversified and persona prompting barely change this.

What the heatmaps show: **LLM essays never narrate or describe, open with thesis plus concession, and stay in argument mode throughout.** Human essays open with context, story or exposition, keep explaining between arguments, and save implication and proposal for the end.

**Figure 3.** This is not a graph but the annotation guide and interface for labelling pairs (equivalent, strong overlap, weak overlap, different), with seven critical rules. For example, "opposing positions are always *different*", and the line between strong and weak overlap is structural (same core proposal vs. same stance only).

**Tables, key points.**
- Table 1 / Table 9: all five vanilla models produce the same hedged main claim, and in the Silicon Valley debate all five open with "While...".
- Table 2: humans use a specific case, a specific cause-and-effect with a number, or a concrete solution. LLMs use a generic citation ("Research indicates", from Claude), an abstract concept, an abstract institutional fix, or a hedged generality.
- Table 11: LLMs reliably recover broad human arguments (5/5) but miss narrow, author-specific ones (0/5). They also invent "LLM-only" proposals such as "until infrastructure makes it accessible for all".
- Table 15: strict unique rate humans 94.9% vs vanilla 60.6%. Table 16: Claude's vanilla sub-arguments are only 7.0% unmatched by the other four families, so Claude's reasoning is mostly shared reasoning.
- Table 21: opposite-stance essays reuse sub-arguments at 12.7% for LLMs vs 6.5% for humans.
- Tables 28 and 29 (transitions):
  - support → support: humans 50.5 vs LLMs 36.0 in NYT, 54.5 vs 29.7 in BR.
  - support → proposal: 12.3 vs 29.4.
  - concession → proposal: 14.6 vs 28.5.
  - three supporting paragraphs in a row: 13.2 vs 5.3 per 100.
- Table 3: reward models prefer the LLM essay on the same argument in 100% of debates. Polishing for an AI judge pulls toward collapse.

**Rules this paper sets.**
1. Content first: the obvious main argument is shared by all five models. Choose a narrower, author-specific angle grounded in a case.
2. No "While X, Y" balanced thesis, and no concession-plus-thesis opening.
3. Specific sub-arguments: a named case, a cause-and-effect with a number, or a concrete fix. Watch for "Research indicates", "externalities" and "a continuum of support".
4. Mix modes: let narration or exposition into an argumentative piece (humans are about 70% argument; LLMs are 90-100%). Open on context or a story where the genre allows.
5. Develop support over several paragraphs before any proposal. Don't jump from concession or rebuttal to "we should".
6. Commit to a stance: strong for or against, not weak support.

Caveats from the paper: it measures diversity, not quality. The data is public debate writing, the annotations come from an LLM judge, and the human essays are older than the model ones (checked against post-cutoff forums).

---

## 2. Idiosyncrasies in Large Language Models (arXiv 2502.12150, ICML 2025): model vs model, not human vs AI

**Setup and scope.** The task is to tell *models* apart, not humans from AI. The chat models were GPT-4o, Claude 3.5 Sonnet (Oct 2024), Grok-2, Gemini 1.5 Pro and DeepSeek-V3, with 11K UltraChat responses each. A fine-tuned LLM2vec classifier reads the first 512 tokens.
- Five-way accuracy is 97.1%, against 20% chance. Pairs score 97-99.9%.
- Even four sizes of the same Qwen model family are separable at 59.8%.
- Swapping decoding settings within one model (greedy, top-k, top-p) barely matters (about 50-59%). The fingerprint comes from training, not sampling.

**Figure 1.** One joke prompt, five answers, one classifier. Every model answers in its own recognisable shape. ChatGPT gives a pun followed by a meta-pun, and DeepSeek ends with "...Or maybe".

**Figure 2 (accuracy vs. input length, log x-axis).** Chat models are 47% identifiable from the **first token alone** (instruct models 60%), rising to about 97% by 256-512 tokens. Base models start at 27% (near the 25% chance for four). **Instruction tuning stamps the opening word.** The first sentence is where a fingerprint shows most.

**Figure 3 (accuracy vs. training samples).** Ten examples per model already give 40% accuracy (chat), and the curve saturates around 10K. A fingerprint can be learned from very little text.

**Figure 4 (examples).** Characteristic phrases are underlined:
- ChatGPT: "such as", "Certainly!", "Overall", "Sure!"
- Claude: "According to the text", "Based on the text ... here are", **"While many winter sports ..."**, "This appears to be"

The markdown panel shows ChatGPT writes "1. **Bold heading**: explanation" and "**Ingredients:**", while Claude uses a plain "1. heading" with sub-bullets and no bold.

**Figure 5 (3D bars of word and letter frequencies).**
- Left: the top 20 words differ by model. Claude uses noticeably fewer "the / and / to / of" than the others (its bars are shorter), which fits its terse, list-based style.
- Right: letter frequencies are virtually identical across models. That's why shuffling letters destroys classification (to 39%) while shuffling words keeps it (88.9%). **The fingerprint lives in word choice, not character-level patterns.**

**Figure 6 (top TF-IDF phrases per model).**
- GPT-4o: such, such as, enhance, involves, certainly, overall, sure, utilize, various, typically.
- **Claude: here, according to, the text, *while*, based on, here's a summary, appears to, *both*, when.**
- Gemini: crucial, here's a breakdown, key improvements, essentially.
- DeepSeek: below is, in summary, certainly.
- Grok: which, where, not only ... but also, remember.

"While" and "both" in Claude's list are the word-level version of the "While X, Y / both sides" balanced framing in Argument Collapse.

**Figure 7 (first-word bars).**
- Claude's first word is "here" in about 0.31 of responses, then "based" 0.14 and "according" 0.06.
- ChatGPT's is "the" 0.15, then "title" and "certainly".
- Gemini's is "the" at about 0.25, with "elara" and "rain" in the top 10. That's the same Elara name attractor as the names paper, showing up as an opening word in creative prompts.

**Figure 8 and Figure 16 (3D histograms of markdown element counts per response).**
- Claude's bar at 0 bold is close to 1.0, and its bar at 0 headers about 0.95. Claude almost never bolds or uses headers but does use enumerations and bullets.
- ChatGPT's bar at 0 bold is only about 0.35. It bolds most responses.
- Gemini uses italics far more than the others (its bar at 0 italics is lower).
- Markdown alone identifies the model 73.1% of the time (Table 9). Asking for plain text still leaves 91.4% accuracy (Table 4).

**Figure 9 / Figure 17 (LLM-judge summaries, five bullets per model, checked with Claude, Grok and Gemini as judges).** ChatGPT is descriptive, uses technical words, contextual openings, heavy markdown and comprehensive content. Claude is concise and direct, with functional word choice, "immediate and direct opening lines", minimal markdown and focused content. With Claude as the judge, Claude's own opening style is "meta-references like 'According to the text' or explicit disclaimers about content limitations".

**Figure 10 (leave-one-out similarity bars).** When one model is held out, the bars show which remaining model the classifier assigns its outputs to:
- Claude's outputs → ChatGPT 52.9%, Grok 20.8%.
- Grok's → ChatGPT 82.8%.
- DeepSeek's → Phi-4 76.0%.
- ChatGPT's → Phi-4 55.9%.

**ChatGPT is the "centre" style everyone drifts toward.** Phi-4 and DeepSeek (trained heavily on synthetic data) look like ChatGPT descendants.

**Figure 12 (confusion matrices).** Chat diagonal: ChatGPT 96.1, **Claude 99.5**, Grok 97.0, Gemini 98.6, DeepSeek 95.2. Claude is the most identifiable chat model. For base models, the Llama↔Qwen confusion is 16-21%.

**Figures 13, 14, 15 and 18 (instruct and base models).**
- Llama says "including", "such as", "the following". Gemma says "essentially", "let me know", "here's a breakdown". Qwen says "certainly! here/below". Mistral says "title", "absolutely".
- Base models' phrases and first words are generic ("the", "and"), so the stylised phrasing comes from post-training.

**Figure 11** shows the two judge prompts (compare two samples on tone, word choice, opening lines, markdown and content; then condense 35 analyses into five bullets).

**Tables 13-30 (example responses).**
- Table 13: with a length limit, ChatGPT still ends on a "unique twist ... melt-in-your-mouth" flourish. With a plain-text instruction it collapses to two sentences.
- Table 16: GPT-4o-mini's paraphrase keeps the same 11 numbered items and the same "Remember, ..." closer, changing only words. That's why paraphrase barely reduces identification.
- Table 17: ChatGPT gives 11 bold-headed items. Claude gives seven plain headings with four bullets each. **Both end with "Remember ..."**.
- Table 19, Claude on polar bears: one paragraph with an inline "1) 2) 3)" list and **"While they can swim long distances, ..."**.
- Tables 18 and 20-22: ChatGPT, Grok and DeepSeek all write "highly specialized" plus a numbered list plus "In conclusion / In summary, while ...". Gemini opens with "While polar bears have some capacity...". **Four of the five chat models use a "while" concession in the first or last sentence of the same answer.**
- Tables 23-30: instruct models produce the same referral-tactics list with "By implementing these tactics..." closers. Base models just continue the news text with invented named doctors and figures. They don't have the assistant shape.

**Numbers that matter for the skill (Table 10).** Classifier accuracy on rewritten text (chat models):
- original 97.8%
- paraphrased 91.4%
- translated 91.8%
- **summarised 58.1%**

With Qwen as the rewriter it's 92.6, 94.3 and 71.5. Rewording keeps the fingerprint, because structure, list count and closers survive. Re-condensing the content into a new shape removes most of it.

**Rules this paper sets.**
1. A paraphrase pass can't remove a model's signature. The **shape** has to change: number of items, list vs. prose, opener and closer.
2. Watch Claude's own tics: opening with "Here's / Based on / According to"; "While X, Y"; "both"; "appears to"; a "Remember, ..." or "In summary, while ..." closer.
3. The first words carry the most signal, so the opening sentence deserves the most rewriting.
4. Markdown is a fingerprint. Don't add bold headers or numbered lists to prose people write as paragraphs.

**Caveat.** Model-vs-model attribution is a different task from human-vs-AI detection. These tics show *which* model wrote something, but StoryScope and Argument Collapse show the human-vs-AI gap is mostly about content and structure.

---

## 3. QUDsim (arXiv 2504.09373)

**Setup.** QUDsim measures whether two documents are built the same way, regardless of wording. Each document is cut into segments, an LLM writes the Questions Under Discussion (QUDs) each segment answers, and those questions are then abstracted (names and specifics stripped) and tested for answerability against every segment of the other document. Two segments align when each answers the other's questions. Three domains: obituaries, r/WritingPrompts stories and Suri blog posts. Models: GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 Flash. 90 LLM documents against 10 human ones per comparison set, which is small. LLM documents average 6.32 segments and 455 words; human ones 9.9 segments and 1,216 words (Table 1). Claude's documents averaged 355 words at 13 words per sentence (Table 7).

**Figure 1 (the hook).** Same prompt ("The Earth is flat, you, as the head of NASA, have to explain to the incoming President why it's a secret") given to Gemini 1.5 Flash and GPT-4o. The wording barely overlaps, so cosine similarity calls them different. QUDsim shows both stories walk the same four beats in the same order: what does the leader question, what reason is given for the deception, why is the deception necessary, what are the consequences of people knowing. Different sentences, one skeleton. This is the paper's whole claim in one picture.

**Figure 2 (how alignment works).** Source segment D_S,i ("I woke up feeling strange...") produces Q_x, "What significant change does the narrator experience?"; D_S,j produces Q_y, "How is illness perceived by the narrator?". Each target segment is scored by answerability: the fraction of a question's answer sentences that land in it. D_T,m answers 3 of 3 for Q_x, so it aligns strongly. D_T,k and D_T,n each answer 1 of 2 for Q_y, a partial match. Similarity is graded, not yes/no.

**Figure 3 (minimal variants).** To test whether structure survives a change of content, prompts are minimally edited: "astronaut" becomes "pirate", "The Earth is flat" becomes "Martians are real". One word changes the whole vocabulary of the story while leaving the task the same. If two outputs still share a skeleton after that, the skeleton belongs to the model, not the prompt.

**Figure 4 (structure reuse under minimal variants).** Heatmaps of QUDsim similarity between documents from minimally varied prompts. (a) Obituaries: Human-Human 0.00, against GPT-GPT 0.28, Claude-Claude 0.18, Gemini-Gemini 0.11, and cross-model GPT-Claude 0.19. Human obituaries of different people share no structure; each model writes every obituary on the same frame. (b) Creative writing (no human column, since humans didn't write to the variants): GPT-GPT 0.45 is the brightest cell, so GPT-4o is the most formulaic storyteller. Claude-Claude is the lowest at 0.22, while Claude-GPT 0.36 and Claude-Gemini 0.37 are higher than Claude-Claude. Read that carefully: Claude varies its own stories more than the others do, but it still drifts toward the shared LLM template.

**Figure 5 (four metrics side by side, same prompt).** (a) QUDsim: Human vs GPT 0.30, Claude 0.35, Gemini 0.27; between LLMs 0.46-0.59 (GPT-Claude 0.59, GPT-Gemini 0.58, Claude-Gemini 0.46). (b) Unigram Jaccard: everything is low (0.03-0.31), so word overlap can't see the template. (c) Embedding cosine: 0.17-0.39, also flat. (d) Asking GPT-4o-mini directly: 0.07-0.49, picks up some GPT-Gemini similarity but misses most. Only the discourse-level metric separates humans from models: LLMs resemble each other about twice as much as any of them resembles a human.

**Figures 6-7 (alignment quality, worked example).** Two segments both mention panic and chaos, so lexically they match, yet QUDsim keeps them apart because Gemini uses panic as the justification for the secret while GPT uses it as a warning about discovery. In Figure 7 the alignment follows the idea each segment carries: the two justification segments align, and the two "what happens when people find out" segments align, even though they sit at different positions in their stories.

**Figure 8 (same model, minimally varied prompts).** Gemini, flat Earth vs geocentric solar system. Both openings answer the same four questions: what the official is experiencing, who is in the meeting, what the interaction will be, what the meeting is about. Both open on the room and a sceptical president-elect ("a man whose scepticism was as vast as his ambition" against "his expression a mask of polite skepticism"). Same opening frame, different premise.

**Figure 9 (correct non-match).** Gemini's segment on why the secret matters is not aligned with a segment about a redacted document and extraterrestrial managers, though both mention secrecy. The tool doesn't over-match.

**Figure 10 (partial alignment).** One Gemini segment ("He stared at me, his face a mask of grim contemplation... the weight of the world") maps onto two segments of the other story through the shared question "What is the leader reflecting on?". Notice the repeated stock phrases across the two stories: "a mask of", "the weight of the world", "burden". Gemini reuses the beat and the vocabulary for it.

**Figure 11 (why the baselines fail).** Segment-by-segment matrices for Figure 1's two stories. Unigram Jaccard scores are 0-0.11, nearly all zero, so a word-overlap detector sees two unrelated texts. Embedding cosine sits in a narrow 0.15-0.62 band where almost every pair looks moderately similar, so it can't pick out the real matches either. Lime cells mark pairs that survive bidirectional mapping; they are sparse and partly wrong.

**Figure 12 (coverage by domain).** Harmonic mean of the share of source and target segments aligned. Overall row repeats Figure 5. Creative writing: Jaccard and embedding put Human-vs-anything at 0.0, while QUDsim gives Human 0.24-0.26 against LLM-LLM 0.49-0.60. Obituaries: even unigrams find GPT-Claude 0.62 because obituaries share formula words, but QUDsim still gives LLM-LLM 0.46-0.60 against Human 0.30-0.44. Suri blogs (no human): GPT-Claude 0.56, GPT-Gemini 0.59, Claude-Gemini 0.43.

**Tables.** Table 3: QUDsim gets F1 0.38 on human-annotated alignments, above the baselines. Table 4: abstracting the questions raises answerability from 0.62 to 0.73, which is why specifics are stripped. Table 5, shared discourse templates per document pair (2-, 3-, 4-segment sequences in the same order): Claude-GPT 1.20 / 0.27 / 0.07, Claude-Human 0.90 / 0.10 / 0.00, Gemini-Human 0.30 / 0 / 0. Humans almost never share a three-beat sequence with a model; models share them with each other. Table 9, QUD types: Concept 37.1%, Example 28.1%, then smaller categories.

**Rules for the skill.**
1. Rewording does nothing to structure. Figure 11 shows two texts can share zero words and the same skeleton. Paraphrase-level humanising leaves the main fingerprint intact.
2. Write the question list for each paragraph before drafting, then check it against the default sequence for the genre. For a secret-reveal story that default is question → reason → necessity → consequences; for an obituary it is birth → career → family → legacy. If your outline matches, change the order or drop a beat.
3. Human documents have more, shorter segments (9.9 vs 6.3) and are longer overall. More beats, each smaller, is the human shape.
4. Watch the stock phrase attached to a stock beat: "a mask of", "the weight of", "burden", "the air thick with". The beat and the phrase arrive together.
5. Claude is the least self-similar of the three in fiction (0.22) but still converges on the cross-model template (0.36-0.59). Avoiding Claude's tics is not enough. The skeleton has to change.

**Caveats.** Ten human documents per comparison is a thin baseline, and the models are 2024 versions. The prompt templates (Appendix C.1-C.5) are missing from the HTML. QUDsim measures similarity between documents, so it is a template detector, not a human-vs-AI classifier.

---

## 4. People who use ChatGPT are expert detectors (arXiv 2501.15654)

**Setup.** 300 non-fiction articles under 1,000 words, in five experiments of 60 (30 human, 30 AI). Each AI article is a minimal pair: same title, subtitle, publication, section and target length as a real article from AP, Discover, National Geographic, NYT, Reader's Digest, Scientific American, Smithsonian or WSJ. Annotators give a label, a 1-5 confidence score, highlighted spans and a paragraph explaining the call. Metrics are TPR (AI articles caught) and FPR (human articles wrongly flagged). Five "expert" annotators (editors, proofreaders, a teacher, all heavy LLM users) did every experiment; no training, no feedback on mistakes.

**Experiments.** (1) GPT-4o, no evasion. (2) Claude 3.5 Sonnet. (3) GPT-4o plus sentence-by-sentence paraphrase (PostMark method, with real named entities from the human article fed in). (4) o1-Pro. (5) o1-Pro told to evade, using a guidebook built from the experts' own clues.

**Table 1 (who can detect).** Nonexperts: TPR 56.7, FPR 51.7, confidence 4.03. That is a coin flip delivered with confidence. Experts: TPR 92.7, FPR 4.0, confidence 4.39. Nonexperts treat any fancy word, any neutral tone and any clean grammar as AI. Experts know the specific overused words and know that humans make more grammar errors, not fewer.

**Table 2 (headline numbers, TPR with FPR in brackets).**
- Expert majority vote: 100 (0) on GPT-4o, Claude, paraphrased GPT-4o and humanized o1-Pro; 96.7 (0) on o1-Pro. Overall 99.3 (0): one miss in 300.
- Individual experts vary. Annotator 3 falls to 16.7 on o1-Pro and 0 on humanized o1-Pro. Annotator 2 falls to 80 (30) on Claude.
- Pangram Humanizers 99.3 (2.7) overall, 96.7 (10) on humanized. Base Pangram 90.0 on humanized.
- GPTZero 85.3 overall but 46.7 on humanized o1-Pro.
- Fast-DetectGPT 56.7 on paraphrase and 23.3 on humanized. Binoculars 6.67 on humanized (accuracy mode). RADAR 15.3 overall.
- Prompted LLM detectors: GPT-4o with guide and CoT reaches 78.0 overall but 3.3 on humanized; o1 is cautious and low.
So the humanizer beat the open-source detectors and GPTZero, but not trained readers and not Pangram.

**Figure 1 (an expert at work).** A humanized o1-Pro article, "In Alaska, a pilot drops turkeys to rural homes for Thanksgiving". Annotator 4 marks it AI at confidence 4. Green spans (looks human) are concrete facts: Napakiak, a gravel airstrip, "Folks around here have gotten used to it." Blue spans (looks AI) include "who had a tradition", "running a hand through the frost on his jacket sleeve after landing" and "He shrugged as if that were the most ordinary idea, then laughed." The explanation: the quotes sound real, but a narrated gesture is bolted onto each one, which wastes space that a reporter would spend on facts about why Alaskans face such limited transport. It also "got sentimental and corny".

**Figure 2 (confidence).** Share of judgments at confidence 5: GPT-4o 59.3%, Claude 64.0%, paraphrased GPT-4o 68.7%, o1-Pro 59.3%, humanized o1-Pro 49.0%. Confidence 1 rises to 15.3% for humanized. Paraphrasing made experts more sure; humanization made them less sure but they were still right.

**Figure 3 (clues cited when correct, % of explanations).** Rows are text sources, columns are 15 clue categories.
- Vocabulary: GPT-4o 69.8, Claude 78.0, paraphrased 88.0, o1-Pro 57.1, humanized 42.3, human articles 34.5. Paraphrasing raised the AI-vocab signal, because the paraphraser swaps plain words for "better" ones.
- Sentence structure stays high everywhere (35.5-48.7), including humanized (39.6). Avoiding listed words doesn't fix sentence shapes.
- Quotes: 33.8 for paraphrased, where every quote landed in the same slot at the end of a paragraph.
- Conclusions: 26.6 GPT-4o, 28.2 paraphrased.
- Names: 17-18 for GPT-4o, Claude and humanized.
- For human articles the cited human signals are grammar and punctuation (34.3), originality (28.1), quotes (23.3) and clarity (20.8).

**Table 3 / Table 17 (the clue taxonomy, share of all explanations).** Vocabulary 53.1, sentence structure 35.9, grammar and punctuation 24.8, originality 23.7, quotes 22.3, clarity 19.5, formatting 15.0, conclusions 13.1, formality 12.3, names and titles 11.7, tone 9.3, introductions 7.3, factuality 7.2, topics 3.1, other 2.6.

Worked examples from the table:
- Human: "adventurous adjectives like 'chunky', 'musky' or 'thin'".
- AI: "it's not just this, it's this" and lists of exactly three.
- Human: "dashes, brackets, quotes intermixed with sentences".
- AI: "every expert speaks the same way and it's too homogenous with the text".
- AI: "Dr. Sarah Thompson and Dr. Emily Carter".
- AI: an article on a disease that "spends very little time talking about the horrors... instead focuses on future research, hopeful quotes".

**Figure 4 (guidelines), Figure 5 (consent form), Figure 6 (interface).** These are task materials from the pilot (story labelling at $2 a story, a 1-5 slider and an explanation box). Figure 6 shows the full Alaska article with the annotator's full note: "I did not know this took place in Alaska until 1/4 way through it." Burying the key fact under scene-setting is itself a clue.

**Figure 7 (sections).** Science is the biggest section (20 articles), then History & Culture, Environment, Smart News and Animals. Mostly explanatory journalism.

**Figure 8 and Table 6 (lengths).** GPT-4o, paraphrased GPT-4o and Claude came out a little shorter than their human pairs (Claude 711 against 793 words). o1-Pro ran longer (814 against 728) with a wide spread. Length was controlled, so it isn't the giveaway.

**Figure 9 (clues cited when wrong).**
- On o1-Pro, formality is cited in 54.8% of wrong calls; on humanized o1-Pro, 64.1%. Contractions, "just" and "actually" persuaded the expert the text was human.
- For human articles flagged as AI, sentence structure is cited in 50.0% and vocabulary in 31.0%. Real writers who use "delve" or "crucial", or write evenly, get flagged.

**Figures 10-14 (each expert's habits).**
- Annotator 1 is the names specialist: names cited in 80.0% (GPT-4o) and 76.7% (Claude) of calls. 63.3% of GPT-4o and 70% of Claude articles contain Emily or Sarah. Also introductions (50.0) and conclusions (50.0, 56.7 paraphrased).
- Annotator 2 leans on vocabulary and structure: 93.3 structure on o1-Pro. Weakest on Claude, because they didn't know Claude's word distribution.
- Annotator 3 is the grammar specialist: 80.7 grammar on human articles. Also leans on formality: 66.7 on o1-Pro and 83.3 on humanized. That reliance is exactly why they fell to 0% TPR.
- Annotator 4 is the clarity specialist: about 70-75% clarity on every row. This asks whether the detail has a reason to be there, and it held up under humanization.
- Annotator 5 is the quotes and factuality specialist: quotes 63.3 on paraphrased.
Their blind spots don't overlap, which is why the majority vote works.

**Tables 11-13 (the guidebook and the evader).** Table 12 lists the experts' AI vocabulary. It includes words a writer would not guess, such as "notes", "such as", "the rise of", "straightforward", "complex", "community", "significant", "support" and "ensure".

The evader prompt (Table 13) told o1-Pro to:
- avoid scene-setting openers with time or weather;
- avoid summarising, forward-looking conclusions;
- avoid paragraph openers like "For now" and "In the end";
- add darker topics, real places, brands and metrics;
- use headers in about one article in three.
It still failed against the experts.

**Appendix B.2 (what the authors learned building a humanizer).** This is the most useful paragraph for the skill.
- **Generate then humanize** worked about as well as paraphrasing, which is to say badly.
- **Step-by-step edits** were worse: each extra LLM pass added more AI traits.
- **Two-step** (list the AI tells against the guide, then edit them out) was the best of the post-editing methods.
- **Generating humanized from the start** worked better than all of them. In the authors' words, "many of the largest identifiable traits of AI were due to the base generation."

**Table 14 (the one miss).** An o1-Pro article on Planet Nine and the Rubin Observatory. It names real scientists (Batygin, Brown, Schwamb), real institutions and real specs (an 8.4 m mirror, a field 40 times the full Moon). It even keeps AI habits: "game-changer", "This isn't just another telescope—it's a new way of doing astronomy", and a closing line "Until then, the search continues". Dense, checkable fact carried it past three experts who were counting vocabulary and structure.

**Table 16 (stories pilot).** On r/WritingPrompts, nonexpert FPR averaged 81.3%. Reddit stories are so informal that the comparison mostly measured register, so the authors dropped fiction.

**Rules for the skill.**
1. Fix the content plan first. Post-editing a finished AI draft is the weakest route (B.2). This backs Steps 1-2 of the workflow.
2. Quotes are a top-five clue:
   - let speakers sound different from the narrator and from each other;
   - keep quotes short and awkwardly fitted;
   - vary where they sit in the paragraph;
   - don't attach a narrated gesture to each one.
3. Use "said" and "says" repeatedly. "Notes", "explains" and "emphasises" are tells.
4. Don't give every expert a title (Dr., Prof.), and never use stock names (Emily, Sarah, Thompson, Carter). Use real names only when they are real; never invent sources.
5. Put the key fact in the lead. No time, weather or atmosphere in the first sentence.
6. Stop when the content stops. No summary, no uplift, no "the search continues".
7. Faking informality is a trap. Contractions and "just" fooled one expert, and the majority and Pangram still caught it. Register isn't the lever; content and structure are.
8. Allow mixed punctuation (brackets, dashes, a fragment) where the register permits. Over-clean grammar is a clue to the readers who know.
9. Don't soften dark material. Avoiding grim detail and pivoting to hope is a named clue.
10. Clarity is the clue that survived humanization. Every detail should earn its place. Sentimental colour is the opposite of that.

**Caveats.** Five experts, 300 American-English news articles, 2024 models. The humanizer was prompt-based only. Pangram Humanizers still caught 96.7% of humanized articles, so the "detectors can be beaten" story holds only for weaker detectors.

---

## 5. Do LLMs write like humans? Grammatical and rhetorical styles (Reinhart et al., arXiv 2410.16107, PNAS)

**Setup.** 12,000 human texts per corpus, across academic writing, news, fiction, spoken word, blogs and TV/movie scripts. The two corpora are HAP-E and the COCA-based CAP. Each text is cut into two consecutive 500-word chunks. Chunk 1 goes to the model with the instruction to write 500 more words in the same style, tone and diction, and the output is compared with the human's real chunk 2. Six models: GPT-4o, GPT-4o Mini, and Llama 3 8B and 70B in both base and instruction-tuned versions. After refusals were dropped: 8,290 HAP-E texts (66,320 chunks) and 9,615 CAP texts. Every chunk is scored on Douglas Biber's 66 lexical, grammatical and rhetorical features. Differences are tested pairwise (Wilcoxon, Bonferroni). Claude is not in this study.

**Figure 1 (workflow).** Not in the HTML as an image; the caption describes the chunk-1 prompt, chunk-2 comparison design above. This design is strong: the model is told to match a specific human's voice and is compared against what that human actually wrote next.

**Figure 2 (confusion matrix, seven-way random forest on Biber features).** Test accuracy 66% against 14% chance. The dark cells form blocks along the diagonal, so the errors are between sibling models: GPT-4o vs Mini, the two Instruct models, and the two base models. Very little confusion runs between human chunk 2 and any model. Only 4.2% of model texts were called human, and 9.8% of human texts were called model. The faint bottom-right cells show that the few model texts mistaken for human are mostly Llama base outputs. Model size doesn't change style much.

**Figure 3 (the 15 most important features, rate relative to human = 1, log scale).** A triangle means significantly different from human; a dot means not significant.
- GPT-4o:
  - present participial clauses about 5.3x;
  - "that" clauses as subject 2.6x;
  - nominalisations 2.1x;
  - phrasal coordination 1.9x;
  - past participial postnominal clauses about 2.4x;
  - attributive adjectives, demonstratives and downtoners modestly up;
  - clausal coordination (", and he...") down to about 0.6x;
  - adverbs and infinitives down;
  - agentless passives about 0.5x.
- GPT-4o Mini has the same profile.
- Llama Instruct models: the same direction on participles (about 2.5x), that-subjects, nominalisations and phrasal coordination. They use clausal coordination more than humans and downtoners far less.
- Llama base models sit close to 1 on almost everything, with a few rare shifts (that-subject clauses and downtoners down).
The picture: instruction tuning pushes models into a dense, noun-heavy style, and model size doesn't undo it.

**Figure 4 (vocabulary, LLM rate vs human rate per 1,000 words, log-log).** Each dot is a lemma used more than once per million human words. The diagonal means equal use, and the blue dashed lines mark 10x over and 10x under. The base models hug the diagonal in a tight band. GPT-4o and Mini spray far above and below it, with a heavy cloud of words more than 10x over-used. The Instruct models fall in between. (Short red segments in the render look like pieces of the y = x reference line broken up by the SVG conversion. I didn't treat them as data.)

**Table 1 (most over-represented words, multiple of human rate).**
- GPT-4o: camaraderie 162, tapestry 155, intricate 119, underscore 107, unspoken 102, amidst 100, palpable 95, solace 95, fleeting 84, unravel 83.
- GPT-4o Mini: camaraderie 171, tapestry 147, palpable 145, grapple 131, intricate 129, fleeting 124, ignite 122, vibrant 92, amidst 90, cacophony 89.
- Llama Instruct: unease, palpable, continuation, pang, rut, waft, prioritize, grapple, reminder, shoutout.
- Base models: nothing systematic, just the names repeated in one degenerate output (Deborah 52x from a single document).
"Tapestry" appears in 23% of GPT-4o outputs and "amidst" in 27%. The authors' reading: these words imply complex relations (tapestry, intricate, camaraderie, amidst) and pair with warm positives (vibrant, solace) to build "grandiose, if hollow, summative sentences". The point is genre. "Palpable" is unremarkable in a novel and conspicuous in a news story or a TV script. Models also use some obscenities more than 100x less often than people.

**Pairwise and transfer results (text, SI tables).** Human vs one specific model: random forests get 93-98% accuracy, even when trained on HAP-E and tested on CAP. Lasso is similar except for base models (about 75%), so their signal lives in feature interactions. On arXiv abstracts from GPT-3.5 (M4), accuracy drops. Classifiers trained on instruct models stay above chance, while base-model classifiers fall to 50%. Instruction-tuned models share a style that transfers across genres.

**Rules for the skill.**
1. Cut participle chains. "Bryan, leaning on his agility, dances around the ring, evading Show's heavy blows" is the signature construction. Use a finite verb, or split the sentence: "He leans on his speed. Show swings and misses."
2. Undo nominalisations. Turn "reduce deforestation, habitat destruction and pollution" into verbs with actors: "stop people cutting down forests".
3. Watch noun lists. Phrasal coordination ("X, Y, and Z" of nouns) runs at nearly 2x. Clausal coordination ("he did X, and then she did Y") is what GPT under-uses.
4. Don't purge every passive. Humans use agentless passives about twice as often as GPT-4o. Blanket "always active voice" pushes text toward the model profile. Keep a passive where the actor really doesn't matter ("the road was closed for a week"). This qualifies human_writing_style Part 2, which already allows it.
5. Avoid "that"-clause subjects ("That the policy failed is clear"). Write "The policy failed."
6. Match the genre's vocabulary. The test isn't "is this a fancy word" but "would this genre use it". Fiction vocabulary in a report or essay is a strong tell.
7. Keep adverbs and plain infinitives. Models under-use them.

**Caveats.** No Claude model and no human judges. The task is continuation, which differs from writing from a brief. The Biber features come from a tagger (pseudobibeR), so some counts are approximate. The direction of the findings matches Idiosyncrasies and the expert-detector paper.

---

## 6. Echoes in AI: plot diversity (Xu et al., arXiv 2501.00273, PNAS 2025)

**Setup.** The paper asks how often a model, given the opening of a story, writes the same next thing as the story actually does. It defines a Sui Generis (SG) score for that.
- Cut a story into segments: 50 words for r/WritingPrompts, 30 for Wikipedia TV-episode summaries from 2023.
- At every cut point j, sample K = 20 alternative continuations from the model.
- GPT-4 then judges whether each later real segment i (or something equivalent, ignoring names and objects) appears in each continuation. The share that contain it is the echo score p(i,j).
- SG(i) is the weighted average of -log p(i,j). Echoes produced from a short prefix count more (λ = 0.9), because a plot the model predicts from very little context is very predictable.
- High SG means nobody saw it coming.

There are 100 stories in total (50 per dataset), about 3,700 segments. Models: GPT-4 and LLaMA-3-70B-Instruct at temperature 1.0.

**Table 1 (the Kafka example).** Opening of Kafka's "Give It Up": the narrator, lost, asks a policeman the way. Kafka's policeman says "Give it up! Give it up" and turns away "like people who want to be alone with their laughter". Over 100 GPT-4 continuations:
- the policeman gives directions to take the second left in 50, and the second right in 18;
- others walk the narrator there;
- 16 mention a bakery as a landmark;
- none resembles Kafka.
The authors' point: any one continuation looks fine. Reading ten of them shows a machine.

**Figure 1 (how echoes are found).** Prompt: in 1989, an investigator finds a 2016 Toyota Corolla wrapped round a lamp post. Panel (c) is the story being scored, which here is itself LLM-written ("McQuarrie delved into the investigation, relentlessly probing every lead"). Two segments are highlighted:
- Blue (i = 7): an unconscious driver inside the car, paramedics cutting him free. Panel (b), a continuation from only 2 segments of context, already produces it ("Inside, slumped over the wheel... unconscious but alive", "the medical team carefully extracted the man"). It is predictable from almost nothing, so it scores low.
- Red (i = 9): the investigator visits a scientist's lab at Caltech. Panel (a) produces it only after 8 segments of context. Less predictable, so it scores higher.

**Figure 2 (the judging prompt).** "Here is the beginning of a story... Here is a continuation... Does the above continuation contain any plot segment similar to the following (disregarding details like character names, specific objects in the scene, or exact dates)?" The judge reasons step by step, then answers YES or NO. Names and objects are explicitly ignored, so swapping them can't raise the score.

**Table 2 (a human story, scored).** The prompt is a note under the door saying "DUCK!".
- Everyone in the corridor got one: 13.82.
- The crowd gathers and chatters: 3.00, a predictable extension.
- One door stays shut: 13.82.
- A woman emerges holding her note, which reads "Goose.": 13.82.
High scores sit on turns and the twist; the filler segment between them scores low.

**Figure 3 (SG by story position, four panels, 95% bands).** Human above model everywhere, with no overlap in most places.
- (a) WritingPrompts vs GPT-4: human about 9-12, GPT-4 about 1-3.5, sinking towards 1 by the end.
- (b) WritingPrompts vs LLaMA-3: human about 11-13, LLaMA about 2.5-7.
- (c) Wiki vs GPT-4: human flat at about 12-13. GPT-4 starts at 9.5 (the opening is set by the prompt), drops to about 4 at once, wanders between 4 and 6, spikes to 6 near segment 15, then crashes to about 1.
- (d) Wiki vs LLaMA-3: human about 12-13. LLaMA starts at 8.8 and slides to about 4 by segment 11; its stories are also shorter (the line ends at 12).
Human stories keep surprising to the end. Model stories run out of surprise.

**Figure 4 (echo matrices, Wiki).** The y-axis is the segment, the x-axis is how much prefix was given, and the diagonal is trivially 1.
- Lower-left triangle (model stories): it fills with green-blue (0.3-0.6) and gets brighter towards the bottom. Once the model has seen part of its own story, it reliably regenerates the rest.
- Upper-right triangle (human stories, transposed): almost black. The model only occasionally predicts the next human segment, and then only near the start.
- In the LLaMA panel the bottom rows go dark, because few LLaMA stories run that long.

**Figure 5 (cross-model echoes).** A LLaMA-3 story scored with LLaMA's own continuations (lower-left) and with GPT-4's (upper-right). The two triangles look nearly symmetric. GPT-4 predicts LLaMA's plot about as well as LLaMA does: cross-model SG is only 0.6 (Wiki) or 1.6 (WritingPrompts) higher than self-scored, against a human-LLaMA gap above 6. Different models share one plot repertoire. This matches QUDsim's cross-model templates.

**Table 3 (drop ratio: how often SG collapses right after a peak).** WritingPrompts: human 3.7% vs GPT-4 11.3%, and human 1.7% vs LLaMA-3 9.0%. Wiki: human 0.4% vs GPT-4 9.1%, and 0.5% vs LLaMA-3 7.8%. Models reach a surprising beat and then deflate it at once, through hasty pacing and abrupt resolutions that leave the suspense unresolved (their Table D.5). Humans build to the turn, keep it developing, and tie off threads.

**Figure 6 (does SG match human surprise?).** Four judges rated 159 LLaMA segments from 1 (anticipated) to 3 (surprising), with Krippendorff α 0.68. Spearman correlation with SG is 0.55, higher than any single judge's agreement with the other three (0.38-0.49). The binned plot rises from about 1.5 at SG ≈ 1 to about 2.3 at SG ≈ 14, with a flat stretch around 1.9 across mid scores. Judges and the metric agree on the extremes and are fuzzy in the middle.

**Other results (text).**
- Prompts matter for both sides. Human and GPT-4 SG under the same prompt correlate at 0.48 (0.34 for LLaMA). A premise that invites the obvious drags humans down too.
- Paraphrase test: rewording 10 human stories cut perplexity by 15% and scrambled its ranking (ρ = 0.55, n.s.). SG dropped only 4% and kept its ranking (ρ = 0.75).
- On judging plot similarity, prompted GPT-4 correlates 0.85 with humans. Embeddings reach 0.50, ROUGE-based homogenisation 0.46, self-BLEU 0.33, n-gram diversity 0.23 and compression ratio 0.07.
- Low-SG stories are either bland or full of plot made of stock elements. High-SG stories have non-traditional plots with rich detail, and humans add clues, distractions, interludes and flashbacks (non-linear telling).
- Best-of-100 generation (sample 100 next segments, keep the most unusual) gained +5.3 SG and reached the human level on SG-20. At SG-100 it still trailed the human story by 6.4. It also cost about 2,000 times more calls. Brute-force sampling narrows the gap without closing it.

**Rules for the skill.**
1. For every beat, ask what 20 continuations would do here, then don't do that. The first thing that comes to mind is the thing every model writes. In Kafka's case the human move refused the request: the policeman says "Give it up!".
2. Changing names and objects does nothing. The judge ignores them by design, and so do readers.
3. Don't deflate a turn. After a surprise, keep developing it for a beat or two before resolving. Model stories peak and then drop 3-20 times more often than human ones.
4. Use non-linear devices where they fit: a flashback, a misdirection, an interlude. These are what the top human stories had.
5. Fix the premise angle before drafting. Human and model quality move together with the prompt (ρ 0.48), so pick a sharper angle first. This is Step 1 of the workflow.
6. The same logic applies to non-fiction. The "echo" is the argument and example every model would produce, which is Argument Collapse seen from another side.

**Caveats.** GPT-4 is both a generator and the judge, and WritingPrompts may be in the training data. Segments are fixed word windows, not real scene boundaries. The models are from 2024. The surprise study covers 159 segments from 9 stories.

---

## 7. Character networks in LLM stories (arXiv 2510.18932)

**Setup.** About 1,000 science-fiction stories from GPT-4o, GPT-4o Mini, Gemini 1.5 Pro and Gemini 1.5 Flash (about 250 each). Each was generated chapter by chapter from a 10-chapter plot and a list of 19 characters, at temperature 1. They are compared with 168 Project Gutenberg sci-fi stories of 3,000-15,000 words.

Each story becomes a signed co-occurrence network:
- characters are nodes, found by NER and merged across nicknames;
- two characters are linked if they appear in the same narrative unit (1% of the story's sentences, about 83 tokens);
- the link is +1 or -1 depending on whether a RoBERTa sentiment classifier calls their shared units positive or negative on average.
Networks with fewer than 10 nodes or density under 0.1 are dropped.

Metrics:
- density: how many possible pairs actually meet;
- average edge weight: from -1, all hostile, to +1, all friendly;
- average clustering: whether your contacts know each other;
- assortativity: whether characters with similar "friend-of-friends" scores cluster.

**Figure 1 (violin plots, original networks).**
- (a) Density: the four LLMs centre around 0.34-0.47, with GPT-4o Mini highest. Gutenberg is a low, narrow violin around 0.17. In human stories fewer characters share scenes.
- (b) Average edge weight: GPT-4o sits high, around 0.66, with nearly all mass positive. The other models sit at 0.24-0.37. Gutenberg is a tall violin centred just below 0 and spread from -1 to +1. Human stories run the full range from hostile to warm; model stories almost never go net-negative.
- (c) Average clustering: models 0.62-0.77 in tight shapes; Gutenberg about 0.49 with a long tail down to 0.
- (d) Assortativity: everyone centres near 0. Gutenberg has the widest spread, and GPT-4o Mini sits slightly negative.
The overall visual is four similar model shapes and one human shape that is wider and shifted.

**Table 1 (means, sd in brackets).**
- Density: GPT-4o 0.372, Mini 0.470, Gemini Pro 0.378, Flash 0.338, human 0.182 (0.056).
- Average edge weight: 0.659, 0.235, 0.312, 0.374, human -0.061 (0.398). Humans are the only negative mean and have nearly twice the spread.
- Clustering: 0.665, 0.766, 0.709, 0.623, human 0.485.
- Assortativity: 0.047, -0.072, 0.052, 0.044, human 0.012 (0.260).

**Table 2 (positive-only and negative-only subgraphs).**
- Positive subgraph clustering: models 0.53-0.59, humans 0.259.
- Negative subgraph clustering: models 0.07-0.21, humans 0.395.
- Negative subgraph density: models 0.22-0.26, humans 0.313.
So in model stories the friends form a tight clique and enemies are scattered singletons. In human stories the conflict is the connected structure: rivals share enemies and allies, and hostility runs through groups. The authors' gloss is "a group of amiable characters... appear jointly in positive units repeatedly, which inhibits suspenseful or dramatic plot progression (e.g., the group of protagonists explores a dungeon)".

**Figure 2 (Wasserstein distances between writers' score distributions).**
- Density: Gutenberg is 0.16-0.29 from each model; models are 0.01-0.13 from each other.
- Edge weight: GPT-4o vs Gutenberg is 0.72, the largest cell in the figure. Gutenberg vs the others is 0.31-0.44.
- Clustering: Gutenberg is 0.14-0.28 away; models are 0.03-0.14 from each other.
- Assortativity: GPT-4o Mini is the outlier, 0.12 from everyone. Gutenberg is 0.06-0.08 from the others.
In every metric except assortativity, the human column is the darkest.

**Appendix B (sample GPT-4o story, first paragraph of each chapter).** "The Astral Resonance", with Captain Elara Cassiopeia. Its chapter openers include:
- "In the immense expanse of the universe, where countless stars blinked into infinity";
- "a palpable sense of anticipation filled the corridors";
- "Amidst the rugged celestial debris";
- "a final testament to their existence";
- "The transition was seamless, yet surreal".
Every chapter opens on the ship's location and the crew's mood, and Chapter 4 is "forging an unexpected alliance". The same Elara, palpable and amidst appear in Idiosyncrasies and Reinhart.

**t-tests (Appendix D).** Model-vs-model pairs often can't be told apart (for example density Gemini Pro vs GPT-4o p = 0.520; positive clustering Pro vs Mini p = 0.792). Pairs that include humans are almost always p < 0.01. The exceptions are assortativity and positive density for Gemini Flash (p = 0.070).

**Limitation the authors flag.** Model stories repeat characters' names ("Mike said...") where people write "he said". NER only counts names, so this inflates model density. That is itself a stylistic tell worth noting: models over-name. The polarity and subgraph findings don't depend on it.

**Rules for the skill.**
1. Let hostility have structure. Conflict should run between groups (allies and enemies who know each other), not one villain against a friendly clique.
2. Allow a net-negative cast. Human stories average slightly negative relationship sentiment. A story where nearly every pair gets on is a model story.
3. Keep fewer characters per scene. Human density is about half the model figure. Split the ensemble, and let characters exist off-stage from each other.
4. Use pronouns once a character is established. Repeating names line after line is a model habit.
5. Don't open every chapter on location and mood. The sample shows that formula and its stock words.

**Caveats.** Sci-fi only. The human corpus is old Gutenberg fiction, so era and register differ from modern model output. Sentiment is a classifier's polarity of the surrounding text, not a judgment of the relationship. There are no human judges, and the models are from 2024. This is a workshop-scale paper, and it supports StoryScope's relationship and conflict features rather than adding a strong result of its own.

---

## 8. Are LLMs capable of human-level narratives? (Tian et al., arXiv 2407.13248, EMNLP 2024)

**Setup.** 819 Wikipedia synopses of recent, lesser-known English-language films; famous films were filtered out by page length. Titles and opening settings were rephrased with all proper nouns changed. GPT-4 then wrote a paired synopsis from the rephrased title, setting and genre, giving 1,638 synopses of roughly equal length (about 706 words and 38 sentences).

Sixteen annotators with English degrees or story-analysis experience labelled 440 narratives, three annotators each. They gave each a story arc (agreement κ 0.62) and the sentence where each of five turning points falls (Spearman 0.90).

Arousal and valence: GPT-4 names the protagonist, gives three emotion adjectives per sentence, and those words are scored with the NRC-VAD lexicon. Comprehension was tested on GPT-3.5, GPT-4, Gemini 1.0 Pro, Claude 3 Opus and Llama3-8B.

**Figure 1 (summary picture).** For "Once upon a time...", the human curve is an Oedipus arc: high, a long fall, a rise to a peak, then a crash, with turning points spread across it. The machine curve is Rags to Riches: a flat start, a gentle rise by the middle, then flat and high to the end. All three of its turning points sit in the first half. Labels: human "suspenseful, arousing, diverse in arc types"; machine "no tension, unexcitingly positive".

**Table 1 (the seven arcs, drawn as curves).** The sheet shows them in this order:
- Rags to Riches: steady rise;
- Riches to Rags: steady fall;
- Man in a Hole: fall, then climb out;
- Double Man in a Hole: two dips;
- Icarus: rise, then fall;
- Cinderella: rise, fall, big rise;
- Oedipus: fall, rise, big fall.

**Table 2 (turning points).** TP1 Opportunity (the inciting event after setup), TP2 Change of Plans (the goal is defined), TP3 Point of No Return (commitment), TP4 Major Setback, TP5 Climax.

**Figure 2 (where turning points fall, split violins, 0 = start, 1 = end).**
- TP1: human median about 0.11, machine about 0.13. Same.
- TP2: about 0.26 against 0.27. Same.
- TP3: about 0.47 against 0.44. Nearly the same.
- TP4 (major setback): human median about 0.70, machine about 0.57.
- TP5 (climax): human median about 0.91, in a tight head near the end; machine median about 0.75, spread from 0.5 to 0.95.
GPT-4 sets up a story like a person, then rushes the setback and climax and spends the last quarter on aftermath.

**Figure 3 (arousal by position).** Human runs about 0.60-0.70, peaks near 0.14, holds around 0.65, dips to 0.61 at 0.8 and rises again to 0.64 near the end. GPT-4 runs about 0.49-0.65 and follows the human curve, lower, until 0.55. Then it falls steadily to 0.49 at 0.8 and only partly recovers. The gap widens after the midpoint, exactly where the setback and climax should be carrying tension.

**Figure 4 (arc shares).**
- Human: Man in Hole 30.7%, Double Man in Hole 21.0%, Cinderella 15.1%, Riches to Rags 14.6%, Oedipus 9.3%, Icarus 4.9%, Rags to Riches 4.4%.
- GPT-4: Man in Hole 51.3%, Cinderella 17.2%, Rags to Riches 13.0%, Double Man in Hole 12.6%, Icarus 2.9%, Oedipus 1.7%, Riches to Rags 1.3%.
The three arcs that end badly (Riches to Rags, Oedipus, Icarus) make up 28.8% of human stories and 5.9% of GPT-4's. GPT-4 also exaggerates the most common human arc to over half its output, and halves the two-dip arc.

**Figure 5 (valence by position).** The two curves track each other until about 0.45, with GPT-4 slightly higher. Then GPT-4 climbs steadily to about 0.78 by 0.9. Human valence sinks to its low point (about 0.34) at 0.72, which is the major setback, then recovers to 0.55-0.6 only at the very end. Human stories go darkest at about three-quarters; GPT-4 stories get happier from the midpoint on.

**Table 3 (turning-point identification, exact sentence).** Average accuracy: human 46.6; Gemini 31.3; Claude 30.6; GPT-4 25.3; Llama3 20.3; GPT-3.5 18.8. Every model is worst at TP3 (Point of No Return): 8-16% against 37% for humans. Adding the story arc as a hint barely helps (GPT-4 rises to 27.3; Claude stays at 30.5). Table 8 allows ±3 sentences; Claude scores 87.2 / 64.8 / 51.0 / 60.7 / 79.6 against human 88.2 / 72.3 / 68.9 / 77.3 / 82.4, so the same TP3-TP4 gap remains.

**Figure 6 (arc identification, exact).** Human line at about 0.46. Machine without hints: GPT-3.5 0.20, GPT-4 0.36, Gemini 0.24, Claude 0.39, Llama3 0.40. With the true turning points given: 0.31, 0.47, 0.43, 0.33 and 0.48. Claude is the one model that gets worse with the hint (0.39 to 0.33).

**Figure 8 (arc identification, partial credit for hard pairs).** Human line at about 0.83. Machine: GPT-3.5 0.47, GPT-4 0.61, Gemini 0.45, Claude 0.68, Llama3 0.68. With turning points: 0.62, 0.78, 0.85 (Gemini beats the human line), 0.63 and 0.76. Claude again drops with the hint.

**Table 4 (does planning turning points help? Share ranked best / medium / worst).**
- Outline-only is ranked worst for suspense 82.0% of the time, for emotion 60.7% and overall 60.7%.
- Adding self-generated TP3-TP5 to the outline: best for suspense 48.3%, worst only 9.0%.
- Substituting human-written setbacks and climaxes: best 46.1% for suspense and 48.3% for emotion. It isn't preferred overall to self-generated turning points, because a forced external event sometimes breaks the story's logic.

**Table 5 (can GPT-4 write a requested arc?).** Average 54%: Man in Hole 71%, Icarus 67%, Oedipus 64%, Rags to Riches 57%, Double Man in Hole 54%, Cinderella 33%, Riches to Rags 33%. Even when told to, it fails to write a steady decline two times in three.

**Table 6 (diversity, arc-enhanced vs outline-only win rate).** Theme 64 vs 5, setting 32 vs 32, conflict 55 vs 5, character 50 vs 23, overall 68 vs 23. Choosing the arc deliberately makes stories differ in theme, conflict and character. Setting doesn't move.

**Figures 7 and 9 (annotator interviews).** Green marks praise, red marks complaints.
- Complaints:
  - "unwilling to put characters in real risk";
  - "characters make a plan and everything goes according to plan";
  - conflicts "resolved by 'talking it out' or some 'community effort'";
  - "both had very positive endings, which was annoying";
  - "very few obstacles... generally a straight line upwards";
  - a "miraculous turn" justified by the moral "the deepest falls lead to the most poignant tales".
  - The outline-only set "leaned away from suggesting fear of racial bias as a motive".
- Praise:
  - a twist where the woman in white leads Tom to his death, not to safety ("unexpected in a AI story");
  - a specific photography detail ("Let's go shoot the sunset");
  - a character who "relapses once or twice";
  - including racial mistrust as a motive, which made the characters "feel more real and authentic".

**Tables 9-12 (paired examples).** "The Dark and the Wicked", human version: the mother hangs herself, a ranch hand shoots himself, Michael cuts his throat, and the demon claims Louise in the last line. Annotated as Riches to Rags.

The GPT-4 version, annotated as Man in Hole:
- the siblings are a "well-renowned interior designer" and a coder in New York;
- they find a diary, trace the curse to land stolen from Native Americans, "make amends";
- the father's breathing stabilises, and locals hail them "as brave warriors";
- "The twilight, once a symbol of dread and fear, now stands as a testament of their bravery".

"Fair Play", human version: a promotion, sexual violence, and a final knife attack, ending as she "drops the knife and smiles". GPT-4 version: a corruption investigation, a gala exposé, "hailed as righteous heroes", a move to "a bucolic setting", and a closing "lasting sense of suspense" that is only asserted.

**Figures 10-18 (annotation materials).** These show the spreadsheet interface and the arc guide, with Vonnegut's fortune axis, short questions on humble start, significant gain and number of rises and falls, and rules for the hard pairs.

The turning-point guide works through Jaws (TPs at sentences 2, 6, 19, 31, 37 of 39) and The Dark Knight (2, 9, 16, 22, 24 of 30). It also uses "Candy Cane Lane" (3, 5, 12, 13, 24 of 30), which reads like model output ("palpable excitement", "camaraderie, and unity"), and its setback lands at 0.43, right after the point of no return.

**Figures 19-20.** These are the identification prompts.

**Rules for the skill.**
1. Place the major setback around 70% and the climax around 90%. Model drafts land them at about 57% and 75%. Spend more words before the climax and fewer after it.
2. The darkest point belongs at about three-quarters. Human valence bottoms out at 0.72. If the story brightens steadily from the middle, it's on the model curve.
3. Choose the arc on purpose, and weight towards the arcs models avoid: Riches to Rags, Oedipus, Icarus, Double Man in Hole. Bad endings make up 29% of human arcs and 6% of model arcs.
4. Put characters at real risk and let plans fail. Never resolve by "talking it out" or "community effort". Allow a relapse.
5. No moral at the end ("the deepest falls lead to...", "a testament to their bravery"). Annotators named this specifically.
6. Keep uncomfortable motives that fit the story (racial fear, greed, shame). Models smooth them out, and readers read them as real.
7. Write the setback and climax beats into the plan before drafting (Table 4: from 82% ranked worst to 9%).

**Caveats.** Generation is GPT-4 only, and the texts are film synopses rather than prose fiction. Valence and arousal come through GPT-4's own adjective choices. The comprehension tests include Claude 3 Opus, but generation doesn't.

---

## 9. How LLMs build fictional worlds: setting and narrative space (arXiv 2609.02482)

**Setup.** 1,000 Project Gutenberg works per language: English 1800-1920 and German 1780-1940. Each work's first sentence and genre seed a four-chapter continuation from GPT-4.1, Llama 3.3 70B, Mistral Small 3.2 and Gemma 3 27B at temperature 1. Chapters are prompted one at a time, about 3,000 tokens each, 6,500-9,400 words per story. That gives 8,000 stories, compared with length-matched human excerpts.

A fine-tuned RoBERTa classifier labels every sentence with one of five kinds of space. English macro-F1 is 0.82, and on 600 hand-checked AI sentences it scores 78% accuracy, κ 0.725, against human-human κ 0.736. The five kinds:
- **Action**: the character moves through space or uses objects ("He jumped up, jerked the window-shade, and dragged his chair closer").
- **Perceived**: mood and atmosphere press on the character, and the setting can act almost like a person ("The terror of loneliness among those overhanging mountains gripped at the boy's throat").
- **Visual**: a still character looks.
- **Descriptive**: neutral placement.
- **No space**.

**Table 1 (average sentence length, words).** Human 25 (English) and 27 (German). Models: GPT-4.1 16, Gemma 11, Llama 17 (14 German), Mistral 16 (14 German). Model sentences are about a third shorter than 19th-century fiction. Some of that is era, but the scale of the gap is worth noting.

**Figure 1 (same opening, two continuations).** "Lilian Boyd entered the small, rather shabby room..."
- Human (Douglas, 1914): her mother at the work table (descriptive), "Lilian laid a five-dollar bill on the table" (action), then dialogue (no space).
- GPT-4.1: "A stuffy scent, reminiscent of dust and distant rain, lingered in the corners" (perceived), then "allowed her eyes to sweep across the sparse furnishings" (visual), then "The same old brown armchair squatted in the corner" (descriptive, with a personified verb).
The human gets to an action and to dialogue; the model stops to smell the room.

**Table 4 (McTeague).** Norris: McTeague eats a heavy dinner, stops at the saloon for a pitcher of beer ("It was his habit to leave the pitcher there"), crams the stove with coke, and falls asleep. That is mostly action space, and the one perceived sentence is about his food. GPT-4.1 from the same first sentence:
- "The sky outside was a sullen, unpolished grey... all the world's machinery seeming to slow";
- "his big hands turning and returning a battered steel fork... darkened by years of elbows";
- "heavy with the paraffin tang of old oilcloth".
That is three perceived-space sentences in a row: the world is felt, not used.

**Figure 2 (first 15 sentences).**
- Perceived: human 0.19 in both languages; GPT-4.1 0.48 (English) and 0.38 (German); Llama 0.35 and 0.22; Mistral 0.34 and 0.26; Gemma 0.28 and 0.23.
- Action: human 0.12; GPT-4.1 0.13; Llama 0.15; Mistral 0.13; Gemma 0.08 (0.055 in German), the main deficit.
- Visual: human 0.016; models 0.02-0.045, with Llama about twice human.
- Descriptive: all about 0.035-0.07, the closest match.
Openings are where models overload atmosphere most: GPT-4.1 is about 2.5x the human level in English.

**Figure 3 (deviation from human by section, 1-10).** English perceived: every model is above zero in every section. GPT-4.1 is +0.11 to +0.22, Llama +0.09 to +0.21, Mistral +0.08 to +0.15, and Gemma lowest at about +0.04 to +0.07. English action: GPT-4.1 sits at about 0 to +0.03. The others drop below after section 1: Gemma about -0.05, Mistral sliding to -0.09, Llama to -0.12. German perceived: only GPT-4.1 is above (+0.07 to +0.15), and the open models sit at or just below zero. German action shows the same deficits, a little smaller. All space: GPT-4.1 is +0.13 to +0.23 in English and +0.10 to +0.16 in German; the open models are slightly below in German.

**Figure 4 (English absolute trends).** Human action space rises from 0.13 to about 0.18 and stays there; GPT-4.1 tracks it closely, slightly above. Llama falls steadily from 0.14 to 0.06, Mistral sits at about 0.09-0.10, and Gemma moves around 0.10-0.15. Descriptive space declines for everyone (human 0.032 to 0.019); Llama and Mistral sit well below.

**Figure 5 (agreement).** Human-human confusion: perceived space is mostly confused with visual (13 + 5) and no space (9 + 12). Perceived vs action is nearly never confused (8 of 600). Classifier vs gold: the errors are mostly no-space sentences labelled as something spatial. So the headline action/perceived contrast is reliable.

**Figure 6 (all categories, deviations, both languages).**
- Visual space is above human early on, especially Llama (up to +0.03 in German), and converges later.
- Descriptive space: Llama is about -0.013 in English and -0.02 in German throughout; Gemma is slightly above in early English sections.

**Figures 7-8 (prompt sensitivity).** For each open model there are four lines (original prompt plus three rewordings). The bundles stay tight and keep their ordering, and every perceived-space bundle sits well above the human line, which runs flat at about 0.11-0.15. Rewording the prompt doesn't change the habit.

**Figure 9 (absolute trends, all categories).** English perceived: human flat at about 0.11-0.15; GPT-4.1 0.23-0.35, zig-zagging; Llama 0.21-0.33; Mistral about 0.22-0.26; Gemma 0.15-0.21. German perceived: GPT-4.1 0.18-0.29, others 0.06-0.16, human about 0.10. English all-space: GPT-4.1 about 0.46-0.57 against human 0.32-0.34. GPT-4.1 marks more sentences as spatial than people do, and most of the extra is atmosphere.

**Figure 10 (identify the writer from spatial proportions alone, random forest).** English recall: human 0.97, GPT-4.1 0.86, Gemma 0.78, Llama 0.74, Mistral 0.56 (confused with Llama 0.23). German: human 0.79, GPT-4.1 0.92, Llama 0.84, Gemma 0.73, Mistral 0.65. In English, how a text distributes kinds of space alone separates human fiction almost perfectly.

**Figure 11 (human corpora over publication years).** English action space is about 0.13-0.16 and perceived about 0.08 from 1840 to 1920, flat. German action is about 0.13-0.17 and perceived about 0.08-0.10. The human baseline isn't drifting with era, so the model gap isn't a period effect.

**Figures 12-13 and Table 12 (perceived space by quarter within chapter).**
- English GPT-4.1: Q1 0.333, Q2 0.241, Q3 0.260, Q4 0.322. Each chapter opens and closes on atmosphere.
- Llama: 0.28-0.29 at the edges and 0.25 in the middle. Mistral: 0.25-0.26 at the edges and 0.20 in the middle. Gemma: 0.17-0.20.
- English human mean: 0.083.
- German GPT-4.1 is 0.18-0.28; the open models fall to about 0.07-0.09 after Q1. German human: 0.084.
The model's minimum within a chapter is still 2-3 times the human figure, so the chapter prompting adds a ripple but doesn't cause the gap.

**Table 13 (lengths).** English 8,456-9,376 words on average; German 6,522-7,255.

**Rules for the skill.**
1. Ground the setting in use. Let characters move through and handle things in a place ("crammed his little stove full of coke") rather than have the place press in on them ("the air heavy with...", "the sky sullen", "shadows seemed to watch").
2. Watch openings, and the start and end of every chapter or section. That is where atmosphere spikes. Open on an action or a line of dialogue, not on scent, light or weather.
3. Never write three atmosphere sentences in a row. A useful density limit: humans run about 8-19% perceived-space sentences; GPT-4.1 runs 24-48%.
4. Cut personification of setting ("squatted", "sullen", "the world's machinery seeming to slow").
5. Objects should do jobs (a pitcher left at the saloon to collect on the way back), not serve as sensory props (a fork turned over and over).
6. This is StoryScope's "action vs perceived space" row in audit.md Group H, now measured: human perceived space is about 0.08-0.19 of sentences, models 0.15-0.48.

**Caveats.** The human baseline is 1780-1940 public-domain fiction, not modern prose. Prompting by chapter inflates chapter edges. Mistral produced some malformed sentences that the classifier mislabels. There are no reader judgments; a cited study found readers rated AI stories more absorbing overall. German results are more mixed than English; only GPT-4.1 overproduces atmosphere in both.

---

## 10. Character-name concentration in LLM fiction (arXiv 2611.01284)

**Setup.** 20 models (Gemma 3 27B and its FTPO "antislop" fine-tune, the Qwen 3.5/3.6 family, GPT-OSS 20B, GPT-5.4 Nano, DeepSeek V4 Flash, Ministral 3 14B, Nemotron 3 Nano, Llama 3.3 70B and Gemini 3.1 Flash Lite) wrote 44,782 stories with 88,919 extracted characters. The stories are in English (40%), Spanish, French and German, built around five required pictograms given as an image or a list. Eight strategies are compared:
- baseline;
- an "avoid clichéd names" prompt;
- a list of the model's own top-20 names to avoid;
- multiphase (write with placeholders, then name);
- a multi-agent reviewer that caps any name at three uses;
- speculative naming at λ = 0, λ = 10 and HARD.

Speculative naming works like this. The model writes the story with [CHAR_n] placeholders, then proposes five candidate name-sets with stated probabilities. Each name is scored with s(n) = max(B, R): B is the model's baseline frequency for that name, R the running frequency in this batch. A set is then chosen with probability ∝ p̂·exp(-λ·s). HARD rejects any name scoring 2% or more.

The metric is the Slop Ratio (SR): the chance that two random characters share a name, i.e. Simpson's index. It splits into "known" (names already at 2% or more in the baseline) and "emergent" (everything else).

**Figure 1 (pipeline).** Scaffold (story with placeholders) → draft (5 name-sets with verbalised p̂) → verify (s = max(B, R)) → select (P ∝ p̂·e^(-λs)) → substitute names and update R. The SlopTracker feeds the verify step.

**Figure 2 (the balloon effect, mean SR over 19 models, split by component).** Baseline 0.070, nearly all known (dark red). The anti-slop prompt 0.081, worse than baseline. Ban top 20: total about 0.020, but almost entirely emergent (orange about 0.017) — the old favourites vanish and new ones pile up. Multiphase 0.028, about half known and half emergent. Multi-agent 0.010. Speculative λ = 0 is 0.008, λ = 10 is 0.005, and HARD 0.004, about all of it emergent and small. Banning names moves the repetition instead of removing it.

**Figure 3 (mean SR by language).** English baseline is the worst (about 0.16), and the anti-slop prompt makes it worse (about 0.18). The anti-slop prompt also beats baseline in Spanish (0.069 vs 0.060) and German (0.095 vs 0.063); French is the exception (0.08 vs 0.098). Spec HARD is lowest or tied-lowest everywhere (about 0.005-0.008). The ordering holds across languages.

**Figure 4 (cost against benefit).** Baseline costs about 800 tokens per story. Ban top 20 costs about 1,080 tokens for a 0.051 SR reduction, marked with a cross and a line labelled "displaced (balloon)". Multiphase costs 2,400 tokens for 0.043, multi-agent 2,220 for 0.060, spec λ = 10 2,640 for 0.065, and HARD 2,650 for 0.067. Removing repetition properly costs about 3.3 times baseline.

**Figure 5 (forest plot, Δ SR and Δ C5 with 95% CI).** In the rendered image the row labels look like they run in the opposite order to the points. Read against Table 7:
- the anti-slop prompt is the one interval crossing zero (+0.011, p = 0.39);
- every other strategy reduces SR by 0.043-0.067 (all p < 0.005);
- HARD is largest on C5 (top-5 concentration), at -0.355 with d = -2.78.

**Figure 6 (dose-response).** Baseline 0.073. λ = 0 0.008, λ = 10 0.005, HARD 0.004. The seven-model subset at λ = 5 and 20 fills in a smooth, monotone curve. 89% of the gain comes from the scaffold alone: placeholders plus asking for several candidates with probabilities.

**Figure 7 (does the favourite get evicted?).** This tracks the cumulative share of each model's dominant memoryless name at story checkpoints 50, 100, 150 and 200.
- λ = 0: Qwen 3.5 9B stays at 13.3 → 9.0% (Elara the whole run); DeepSeek Flash 8.5 → 7.2%.
- λ = 10: mostly 1-6%.
- HARD: mostly 0.0, with small leaks of 1-3% through the fallback.
Without memory, sampling repeats its own bias for ever. With memory, the favourite drops out within the first 50 stories.

**Figure 8 (cross-language overlap of top-50 names, Jaccard).** Baseline 0.094, ban top 20 0.086, multi-agent 0.046, spec HARD 0.056. Each language has its own favourite names, so one banlist doesn't carry across.

**Figure 9 (SR per model per dose).** Deep-slop models have the most room: Qwen 3.5 9B goes 0.021 → 0.014 → 0.010 → 0.011 → 0.007; Qwen 3.6 35B 0.015 → 0.008 → 0.006. Already-diverse models (GPT-5.4 Nano, GPT-OSS) sit at 0.001-0.002 throughout. Every row falls from left to right.

**Tables.**
- Table 1 (share of names found in real civil registries, %). English: baseline 52.2, ban top 20 20.2, HARD 43.7. German: baseline 42.7, ban 8.7, HARD 41.9. Banning pushes models to invented names.
- Table 2: costs (above).
- Table 3: wins. HARD 57 of 100, λ = 10 18, multiphase 15, multi-agent 10, everything else 0.
- Table 4: top-1 name share. Baseline 20.9%, anti-slop 22.8%, ban 7.9%, HARD 2.6%. The top name is a known slop name in 89% of models at baseline and 95% under the anti-slop prompt.
- Table 5 (generated vs registry top-5).
  - English baseline: Elara 18.0%, Tiber 12.3%, Leo 7.5%, Elias 4.8%, Maya 4.5%. Registry: Jacob 0.7, Michael, Ethan, Emma, Isabella 0.6.
  - Under HARD, the top is Elowen 1.9%, Kaelen, Soren, Kaelen Thorne, Kael. These are lower-frequency but still in a fantasy register.
  - French: Leo 16.6% generated vs 0.7% of births.
- Table 6: lexical diversity is unchanged (Distinct-2 0.968-0.977).
- Table 8 (top-3 per model at baseline):
  - Gemini Flash Lite: Elias 75, Elara 26, Elian 18.
  - Qwen 3.6: Elara 74.
  - Gemma: Tiber 68-70.
  - GPT-5.4 Nano: Mira 19, Mara 9, Lina 8.
  - GPT-OSS: Mara, Maya, Mira.
  - Llama 3.3 barely names anyone (Abenteurer 4).
- Table 9 (under the ban):
  - Gemma: Hemlock 44, Fitzwilliam 36.
  - Ministral: Veyra 42.
  - Qwen 3.6: Zog 30, Zephyr 24, Vex 17.
  - DeepSeek: Zephyr 21-22, Finn.
  - Llama: Zorvath 78, Zephyrine 73, with SR rising from 0.028 to 0.081. Telling a model to avoid names signals that names matter.
- Table 10 (HARD): the favourites keep reappearing as first names with new surnames — Kaelen Voss, Kaelen Thorne, Kaelen Vane; Elian Voss and Elian Vane; Elias Thorne, Silas Blackwood, Astrid Blackwood. Note the stock surnames (Voss, Thorne, Vane, Blackwood).
- Tables 11-12: thinking mode adds slightly more slop (+0.001 to +0.026 SR). Vision input lowers it sharply for Qwen (0.135 → 0.014). A concrete stimulus spreads the names.
- Table 13: per-language favourites (Gemma's Tiber is English-only; Gemini's Elias appears in all four languages).
- Table 14 (sentence-opener concentration, 4-gram starts):
  - English story openers: "in the heart of" (13 of 20 models) and "in a quiet village" (11 of 20).
  - English mid-story: "with a deep breath" (17 of 20) and "with a flick of" (16 of 20).
  - Spanish "al llegar a la" in 20 of 20 models; French "il comprit alors que" in 19 of 20.
  - 94% of the top candidate openers were confirmed as slop on review.

**Human check (§6.5).** Three blind readers on 44 pairs (α 0.80 for names). They preferred the HARD names in 6 of 8 decided pairs against baseline (not significant), and nothing significant went against speculative naming.

**Rules for the skill.**
1. Pick names from outside the fantasy-default register. Avoid Elara, Elias, Elian, Kael/Kaelen, Lyra, Mira, Mara, Maya, Lena, Lina, Leo, Tiber, Barnaby, Zephyr, Finn, Rowan, Silas, Wren and Elowen, and surnames like Voss, Thorne, Vane and Blackwood. Model names drift towards the soft, two-syllable, slightly fantastical; real people are called Jacob, María, Sophie.
2. A "don't use cliché names" instruction does nothing or makes things worse; a concrete banlist only moves the problem. What works is generating several candidates and picking the one you'd least expect, with memory of what you've already used. In practice:
   - draft names last, from a placeholder;
   - list 5 options;
   - reject anything that sounds like the list in rule 1;
   - prefer names that fit the setting's real demographics and era (registry-style names);
   - across a batch of pieces, never reuse a first name.
3. Don't keep the favourite first name and swap the surname. HARD's leftover slop is exactly Kaelen + Voss/Thorne/Vane.
4. Vary how characters are referred to: full name once, then given name and pronoun. Models repeat the full name at every mention.
5. Watch stock story and paragraph openers: "In the heart of", "In a quiet village", "With a deep breath", "With a flick of". They recur across almost every model.
6. Concrete input diversifies output: vision prompts cut name slop up to 90%. When drafting, anchor on a specific real detail rather than an open premise.

**Caveats.** About 200 stories per cell from a single run; the pictogram stimulus constrains structure. HARD makes names *more* diverse than human fiction (zero reuse), which isn't the human target either. The human evaluation is small (three readers, one of them an author). It measures names only; the authors say plot-level sameness remains open.

---

## 11. LAMP: can AI writing be salvaged? (Chakrabarty et al., arXiv 2409.14509, CHI 2025)

**Setup.** About 1,200 standalone paragraphs from the New Yorker (fiction), NYT Modern Love, WBUR Dear Sugars, NYT Cooking and NYT Travel; 80% literary fiction. GPT-4o turned each paragraph into an open question (instruction back-translation), and 1,057 survived checking. GPT-4o, Claude 3.5 Sonnet and Llama 3.1 70B each answered a third, prompted to match the venue and told: "Try your best to be original, avoiding clichés or overused tropes. Do not use ornamental language and focus on nuance, simplicity, and subtext." Answers average 205 words.

Eight MFA writers did a formative pass: 200 paragraphs, about 1,600 edits, 50 free-text labels, merged into seven categories. Then 18 MFA writers edited all 1,057 paragraphs: 8,035 span edits, about 8 per paragraph, each tagged with a category. Before and after each paragraph they gave a quality score from 1 to 10 (IWQS, then FWQS).

**Figure 1 (why edits beat A/B preference).** Prompt: dinner at Miyako's with your father. The model draft: "the hum of conversation mingles with the clinking of chopsticks. Chef Yamamoto greets us with a nod, his eyes twinkling beneath a stern brow, acknowledging our consistency without words." The human paragraph it is compared with instead: "I park the car, and it's only a block's walk... the chef greets us in Japanese—he does this for all bar customers, not just because we're Japanese." The writer's edit strikes the sensory filler and puts in stakes: "we have our father-daughter dinner... we've been doing this for two years, since my mother passed, and I became the only woman in my father's life." Choosing between two different texts is apples and oranges; an edit shows exactly what was wrong.

**Figure 2 (data pipeline).** New Yorker, Modern Love, Dear Sugars, Cooking and Travel paragraphs → one-sentence open question → LLM response. Two examples:
- East River: the human writes "Cars continuously slither along the riparian road—what's it called? The F.D.R." The model writes "I felt an unexpected calm amid the ever-pulsing city... timeless, indifferent water".
- Dad's Hinge profile: the human writes "pandemic scruff... 'rugged charm'; I disagreed... Two months later, he had a girlfriend." The model writes "love, loss, and new beginnings in a way we never had before".
The human remembers a road name mid-sentence and lands on a flat fact; the model closes on an abstract triple.

**Figure 3 (editing interface).** Prompt: Samantha's sacrifices. The model paragraph has "Her dreams, once vibrant and loud, now whispered from a distance", flagged as cliché and rewritten: "Her dreams had once been indistinguishable from her sense of self, and now she couldn't even remember what it was like to harbor them." The same paragraph also has "grains of sand shifting under her feet", "a pang that shot through her veneer of contentment" and "the quiet lament of a life that had learned to fold itself into ever-smaller shapes".

**Table 3 / §4.4 (the seven categories).**
1. Cliché.
2. Unnecessary or redundant exposition ("fluff", "show don't tell", "unnecessary because implied").
3. Purple prose.
4. Poor sentence structure (run-ons, joins that should be splits).
5. Lack of specificity and detail.
6. Awkward word choice and phrasing. W1's note: "a very common phrasing... is 'seem to _(verb)_'... 'amplified' is better than 'seemed to amplify'".
7. Tense inconsistency.
Writers chose "Other" only 10 times in 8,035 edits.

**Figure 4.**
- (a) Edit operations per writer: replacements dominate (74% overall), then deletions (18%) and insertions (8%). Some writers (W1, W5, W7, W13, W17) delete heavily.
- (b) Quality before and after per writer: most medians move up 2-4 points. Calibration varies (W1's median IWQS 7, W18's 2), so scores are z-normalised.
- (c) Mean IWQS by model: non-fiction Claude 5.2, GPT-4o 5.2, Llama 5.0; fiction 4.5, 4.5, 4.5. No real difference between models, and all three are below midpoint on fiction.
- (d) Edit distance against initial score: median about 420 characters at scores 1-2, falling to about 120-140 at 9-10 (r = -0.31).

**Figure 5.**
- (a) Category shares per model:
  - Claude: awkward word choice 26.8%, poor structure 20.7%, cliché 18.2%, exposition 15.9%, lack of specificity 14.4%, purple prose 2.7%.
  - GPT-4o: 28.5 / 20.4 / 17.3 / 16.9 / 10.3 / purple prose 5.7.
  - Llama: 29.2 / 19.9 / 17.4 / 20.1 / 8.0 / 3.9.
  - Claude gets the *most* "lack of specificity" edits of the three.
- (b) Edits per paragraph against initial score: about 9-10 at scores 1-2, down to 2.5 at 10. Cliché edits fall fastest as quality rises (2.8 → 1.2 → 0.6 → 0). Exposition and specificity edits stay roughly constant, so even good model paragraphs still over-explain and stay vague.
- (c) Similarity of each edit to its original (BERTScore) is bimodal, with peaks at about 0.54 and 0.68. 70% of edits preserve the meaning; 30% change it.

**Table 6 (meaning-changing edits).** "a brief reprieve from the unsaid words that floated between them" became "time to think of what to say. She hadn't told them her boyfriend was black" (similarity 0.48). The writer swapped a vague emotional cloud for a concrete, socially loaded secret. "Sophia... a ritual she kept as precise as the time on the old clock in her kitchen" became "One of the great comforts of old age was the ability to stop caring what other people thought."

**Table 7 (three writers, one paragraph).** All three flag ", the numbers glaring back at me like an unsolvable riddle". One calls it cliché, another redundant exposition; one cuts it, another replaces it with "barreling over one another as they raced to some unseemly height". Writers agree on spans (precision 0.57) more than on labels (0.23). Cliché, purple prose and exposition overlap: an overused image usually also states the obvious.

**Table 8 (syntactic templates absent from the human paragraphs).**
- DT NN IN NN CC (edited 54%): "a mix of pride and", "a sense of wonder and", "a pang of nostalgia and", "a flicker of hope or", "a blend of curiosity and", "the power of storytelling".
- DT JJ NN IN PRP$ (40%): "the intricate tapestry of its", "the subtle shift in their", "a silent battle between his", "the unspoken plea in her".
- DT NN IN JJ NN (27%): "the weight of past grievances", "a sea of unspoken expectations", "a mask of controlled concern".
- IN DT NN IN NN CC (45%): "with a mix of wariness and", "by the hum of traffic and".
- NN IN NN CC NN (35%): "mix of relief and gratitude", "story of struggle and resilience".
The shape is [article] [abstract container noun] of [emotion] and [emotion].

**Figure 6 (share of responses containing each term; red is the human originals).** Highest per-term share shown: quiet 37.4% (GPT-4o in 178 responses; humans 32), sense of 22.8% (Llama 125), subtle 16.4%, unspoken 14.9% (humans 0), weight of 14.6%, mix of 12.4% (Claude 65), reminder 11.6%, hum of 8.1%, palpable 6.0% (humans 0), bustling 5.4%, tapestry 4.6% (humans 0), pang of 4.4%, dimly lit 4.2% (humans 0). Also named in the text: "air was thick", "hung in the air", "eyes darting", "a sense of unease... in the pit of her stomach". All three models share these, which suggests overlapping tuning data.

**Table 9 (detecting bad spans automatically).** Expert-expert agreement: 0.57 general, 0.23 by category. Few-shot LLM detectors: 0.42-0.46 general, 0.14-0.21 by category; adding more examples (2 → 25) barely helps. Detection gets near human level; picking the right category doesn't.

**Figure 7 and Table 12 (preference study).** Twelve of the writers ranked triplets (unedited, writer-edited, LLM-edited) over 200 triplets × 3 judges = 600 rankings, with Kendall's W 0.505. The interface asks readers to ignore length. Its example shows a Becky paragraph three ways: the original ("her thoughts a tangled mess of worries and what-ifs... continue its relentless march forward... peace in the chaos of her mind") and two trimmed versions. Average rank: writer-edited 1.5, LLM-edited 1.99 (both the oracle-span and full-automatic versions), unedited 2.51.

**Figure 8 (rank shares).**
- Oracle condition: writer-edited 1st 65%, 2nd 16%, 3rd 18%; LLM-edited 1st 23%, 2nd 53%, 3rd 22%; unedited 1st 11%, 3rd 58%.
- Full condition: writer 64% 1st; LLM-edited 27% 1st, 45% 2nd, 26% 3rd; unedited 7% 1st, 61% 3rd.
Automatic editing clearly helps, but the rewriting step, not the detection step, sets the ceiling: oracle spans and LLM-found spans score the same.

**§6.4 and Table 13 (where LLM edits fail).**
- Purple prose is easy: it only needs simplifying ("confusion clouded his understanding like the haze hanging over the park" → "he remained confused").
- Cliché is handled by shortening, which isn't what humans do.
- Exposition works only for the shape [main clause], [exposition]: the model just drops the tail.
- Asked to add specificity, the model adds purple prose: "seems to embody the city's frustrations" became "his eyes a deep well of anger and desperation, his face a topographic map of the city's corruption and neglect". "A single, generous vessel" became "the golden crust cradles a sea of silky custard".
- §7.2, the human vs LLM specificity edit:
  - original: "Her irritation slowly morphed into a strange, disconnected calm";
  - writer adds: "After all, the noise just meant that she wasn't the only one awake at this hour";
  - LLM adds: "The repetitive thump-thump-thump became almost hypnotic, lulling her into a trance-like state".
  The human detail is an insight from life; the model's is more sensory decoration.

**Figure 9 (borrowed from OpenAI).** o1-preview vs GPT-4o win rate: personal writing about 48%, editing text about 50%, against 60% for programming and data analysis and 72% for maths. Reasoning doesn't improve writing.

**Appendix (prompts).** The detection prompt (A.1) and the per-category rewrite prompts (Tables 15-19) are verbatim in the paper. The cliché prompt says "suggest edits (either spans or empty string)... Do not simply paraphrase or use fancy ornamental language; Try to keep each sentence short."

**Rules for the skill.**
1. Asking the model to avoid clichés doesn't work. The generation prompt already said "avoid clichés... no ornamental language... subtext", and every model still produced them. The rule has to be enforced as an edit pass on spans, not as an instruction.
2. Kill the template [article] [container noun] of [emotion] and [emotion]: "a mix of X and Y", "a sense of", "the weight of", "a pang of", "a flicker of", "a sea of unspoken", "a mask of". Add the LAMP word list: quiet, unspoken, subtle, palpable, bustling, tapestry, dimly lit, hum of, reminder, "air was thick", "hung in the air", "eyes darting", "pit of her stomach". Cut "seem(ed) to [verb]"; use the verb.
3. When adding specificity, add a fact or an insight (a tip of 22%, a name, "she wasn't the only one awake"), never another sensory image. The model's instinct is to decorate.
4. Deletion is a first-class edit. 18% of expert edits remove text; "if in doubt, cut it".
5. Split run-ons: "Sarah froze. It was Alex, her high school sweetheart. She hadn't seen him in over a decade."
6. Replace vague feelings with the concrete thing behind them (Table 6: "unsaid words that floated between them" became "She hadn't told them her boyfriend was black"). This meaning-changing edit is what moves text furthest from the model.
7. Exposition and vagueness persist even in the best model paragraphs (Figure 5b). Always run those two checks, however good the draft looks.
8. Model choice doesn't matter: Claude, GPT-4o and Llama write equally well and need the same fixes. Claude needs the most specificity edits.

**Caveats.** Literary fiction and creative non-fiction only; paragraph-level, so no structure. The writers were paid, and fatigue is possible. The automatic editor used the same model that wrote the draft, with few-shot examples only. Scores are subjective (W = 0.505).

---

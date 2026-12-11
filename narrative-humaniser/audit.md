# Narrative audit: the 30 core features

These are the 30 "core" features from StoryScope (Russell et al., COLM 2026, Tables 14-16). They are the subset that separated human from AI fiction in all five models tested (Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5). On their own they reach 84.8% macro-F1. The full 257-feature narrative set reaches 93.2%.

In the paper, an LLM judge (Gemini 3 Flash) reads the whole story and answers each feature as a closed question. Audit the same way: answer every question about the finished draft or blueprint as a strict reader would, then compare with the reference values.

How to read the numbers:
- `1-5` rows show the mean on a five-point scale.
- `o:` rows are ordinal, and the value is the mean integer code (0 = first option).
- `%` is how often that specific option was chosen.
- The **human column is the target to sample around, not a ceiling to max out.** Human stories spread widely around these means. A story that hits the human extreme on every row is itself an outlier.

## A. Thematic over-determination (AI-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| A1 | How explicitly does the story articulate its themes or morals? | 1-5 | 3.28 | 3.94 |
| A2 | How heavily does the story foreground moral or philosophical questions? | 1-5 | 3.26 | 3.68 |
| A3 | To what extent do subplots and flourishes serve a single central thematic concern? | 1-5 | 4.41 | 4.74 |
| A4 | Does the narrator explicitly comment on themes beyond the characters' own perspectives? | no / yes | 52% yes | 77% yes |
| A5 | What main functions does dialogue serve? (multi) | advance plot, reveal character, worldbuilding, philosophical debate, comic | 34% philosophical | 59% philosophical |
| A6 | Are intertextual gestures explicit or diffuse? | none, explicit named, implicit echoes, balanced mix | 50% implicit echoes | 72% implicit echoes |

## B. Sensory and embodied performativity (AI-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| B1 | How are characters' emotions most commonly conveyed? | explicit labels, embodied metaphors, behavioural cues, ambiguous | 38% embodied | 81% embodied |
| B2 | To what degree does the physical environment mirror characters' inner states? | 1-5 | 3.58 | 4.07 |
| B3 | How prominent is the natural environment or ecology? | 1-5 | 2.83 | 3.21 |
| B4 | Which sensory modalities does the story most frequently engage? (multi) | visual, auditory, olfactory, tactile, gustatory, kinesthetic | 57% olfactory | 82% olfactory |
| B5 | How dense is sensory description across the narrative? | 1 minimal - 5 lush | 3.66 | 3.93 |
| B6 | How deep into characters' inner life does narration go? | 1-5 | 3.67 | 3.93 |

## C. Structural streamlining (AI-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| C1 | How continuous is the single causal chain from inciting incident to ending? | 1-5 | 3.92 | 4.20 |
| C2 | How fine-grained is the depiction of physical space? | o: very low - high | 2.27 | 2.53 |
| C3 | Is the resolution driven by the protagonist's choices or by external events? | protagonist choice, mixed, external fate | 46% choice | 69% choice |
| C4 | What device primarily introduces the central character? | external description, in-action, in-dialogue, inner thought, others' reports | 30% external | 52% external |
| C5 | How directly do subplots echo the central theme? | no subplots, thematically parallel, contrasting, independent | 57% none | 79% none |
| C6 | Is the main event chain resolved externally, internally (acceptance or understanding), or left unresolved? | external, internal, unresolved | 27% internal | 47% internal |
| C7 | How clearly does the opening ground the reader in a specific physical setting? | o: none/vague, minimal, clear local, clear local+global | 2.12 | 2.33 |
| C8 | How much does the story build investment before major jeopardy? | 1-5 | 2.76 | 2.99 |

## D. Intertextual richness (human-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| D1 | What kinds of intertextual engagement does the story use? (multi) | explicit named reference, retelling, pastiche, myth/religion, self-referential | 47% named | 24% named |
| D2 | Same question as A6 | balanced mix | 37% | 16% |

## E. Reader engagement (human-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| E1 | To what extent does the story break the boundary between story-world and reader? | o: no breaking - radical | 0.67 | 0.39 |
| E2 | How often does the text directly address the reader? | o: never, occasional asides, frequent/structural | 0.28 | 0.07 |

## F. Temporal complexity (human-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| F1 | How far does a revelation force reinterpretation of earlier scenes? | 1 none - 5 complete re-reading | 3.28 | 2.95 |
| F2 | How often does the narrative jump across time? | 1-5 | 2.40 | 2.12 |
| F3 | To what extent does the story use time jumps to stage revelations? | 1 linear - 5 heavily fragmented | 1.96 | 1.68 |
| F4 | How heavily does the narrative rely on flashbacks or flash-forwards? | 1 absent - 5 dominant | 2.58 | 2.31 |

## G. Narrative diversity (human-elevated)

| # | Question | Options | Human | AI |
|---|---|---|---|---|
| G1 | How many distinct physical locales does the story inhabit? | o: single - multiworld | 1.34 | 1.08 |
| G2 | What proportion of the text is direct dialogue? | 1 none - 5 dialogue dominates | 2.95 | 2.70 |
| G3 | Same question as C5 | thematically parallel | 42% | 21% |
| G4 | Does the narrative frame the protagonist's choices as morally clear or ambiguous? | clearly positive, ambivalent/mixed, clearly negative | 59% ambivalent | 38% ambivalent |
| G5 | Same question as B1 | explicit labels | 29% | 8% |

## H. Extra fiction checks from other studies (not part of the 30)

These come from separate papers (see [research.md](research.md)). They have no StoryScope reference values, so they aren't counted in the 30-row score. Check them alongside it.

| # | Question | AI default | Human-side | Source |
|---|---|---|---|---|
| H1 | What is the overall arc shape? | Man in Hole (51.3% GPT-4 vs 30.7%) or Rags to Riches (13.0% vs 4.4%) | Chosen on purpose. Bad-ending arcs (Riches to Rags, Oedipus, Icarus) make up 28.8% of human stories vs 5.9% of GPT-4's | 2407.13248 |
| H2 | Where do the setback and climax fall? | Setback around 57%, climax around 75%, then a long aftermath; plans work; resolved by "talking it out" | Setback around 70% and costing something; climax around 90%; darkest point near three-quarters; at least one plan fails | 2407.13248 |
| H3 | What do relationships look like? | Twice the human density; a friendly clique plus a lone antagonist; net-positive (+0.24 to +0.66) | Fewer characters per scene; hostility running between groups; cast can be net-hostile (human mean -0.06) | 2510.18932 |
| H4 | Is setting rendered as atmosphere or as action? | Atmosphere in 15-48% of sentences, spiking at openings and chapter edges; personified settings ("the sky sullen") | Atmosphere in about 8-19% of sentences; characters move through the place and objects do jobs; never three atmosphere sentences in a row | 2609.02482 |
| H5 | Are character names the first that came to mind? | Elara, Elias, Elian, Kael/Kaelen, Lyra, Mira, Mara, Maya, Lena, Leo, Tiber, Barnaby, Zephyr, Finn, Rowan, Silas, Elowen; surnames Voss, Thorne, Vane, Blackwood; full name at every mention | Named last from placeholders; several candidates fitting the setting's real naming culture; registry-style names; no first name reused across pieces; full name once, then given name and pronoun | 2611.01284, 2510.18932 |
| H6 | Is each beat what most continuations would do? | The first plot idea; a surprise resolved at once (models deflate peaks 3-20x more often) | For each beat, the obvious move is rejected; a surprise is developed for a beat or two before it resolves | 2501.00273 |
| H7 | Does the skeleton match the genre's default question sequence? | Same beats in the same order every model writes (e.g. leader learns secret → why hidden → why necessary → consequences) with a stock phrase on each beat ("a mask of", "the weight of") | Beats reordered or one dropped; more, shorter segments | 2504.09373 |

## Scoring

For each row, mark the draft **AI-side**, **human-side** or **neutral**. Then:

1. **Count the AI-side rows.** The average AI story sits on the AI side of most of them. If more than about 12 of the 30 land AI-side, the blueprint is still in the default region. Re-plan rather than polish.
2. **Count the rows pushed to the human extreme.** On a scale row that means a 5 where the human mean is about 2.5. It also covers "frequent/structural" reader address the story doesn't need. If more than about 5 rows sit at the extreme, you've overcorrected into a new cluster, so pull some back toward the human mean.
3. **Check spread across groups.** The ablations show the signal is redundant across dimensions. Fixing all of group F while leaving A, B and C untouched does almost nothing. Every group should show at least one deliberate move.

These thresholds are working heuristics built from the paper's means. The paper doesn't report them. Its classifier is XGBoost over all 257 features, and it publishes no cut-off for a single story.

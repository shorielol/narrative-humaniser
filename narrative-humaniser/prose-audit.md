# Prose audit: structure and content of non-fiction

Use for essays, coursework, reports, emails and posts. Answer each question about the skeleton or the finished text as a strict outside reader would, and mark it AI-side, human-side or neutral.

The **Basis** column says where each row comes from (paper details in [research.md](research.md)):
- **measured**: a study compared human and LLM non-fiction on this feature.
- **analogy**: translated from StoryScope's fiction results, not measured on non-fiction.

## Content (do these first, because paraphrasing can't fix them)

| # | Question | AI default | Human-side | Basis |
|---|---|---|---|---|
| P13 | Is the main argument or angle the one most writers, or any model, would reach for first? | Yes, the obvious consensus point | A less common angle that's still true and defensible | measured: Argument Collapse (65.3% unique human vs 3.4% LLM), Hivemind |
| P14 | Are the sub-arguments and examples specific cases, or general and hedged points? | Generalised, hedged, could fit any topic. "Specific" detail that is only another image | A named case, a concrete intervention, a cause-and-effect with numbers, an insight from experience | measured: Argument Collapse (41.0% vs 9.1% unique), LAMP (the model adds imagery when asked for specificity) |
| P9 | Does it commit to a position, and admit what that costs? | Safe both-sidesing, softened stance | A strong stance with the cost stated | measured: Argument Collapse (strong stance 76.1% vs 63.4%) |
| P2 | How much space goes to lofty "why this matters" framing? | A lot | Little. The space goes to mechanism and specifics. | analogy (StoryScope A2, A5) and slop "information utility" |

## Structure

| # | Question | AI default | Human-side | Basis |
|---|---|---|---|---|
| P15 | Does it follow a thesis, then support, then proposal arc? | Yes | Starts elsewhere (a case, a concession, a story, slow-building evidence) and doesn't have to end on a proposal | measured: Argument Collapse, QUDsim, discourse motifs |
| P1 | Does the ending restate the takeaway, or close on an optimistically vague conclusion? | Yes | Ends on a fact, a specific consequence or an open tension | measured: expert detectors ("optimistically vague conclusions"); analogy (StoryScope A1, A4) |
| P10 | Is the order strictly chronological, or problem then solution? | Yes | Starts at the result or a moment, backs up, holds the surprising fact for impact | measured: QUDsim; analogy (StoryScope F1-F4) |
| P6 | Is it one clean line with nothing outside it? | Yes | One side case or tangent that earns its place, and one honest loose end | analogy (StoryScope C1, C5) |
| P8 | How long before the actual point? | A runway paragraph first | Within two sentences | analogy (StoryScope C8) |
| P11 | Is paragraph weight even, and is every paragraph the same type? | Even, same shape | One paragraph is clearly the point, and the types vary (number, anecdote, quote, objection) | analogy (Claude escalation fingerprint); SlopBench paragraph rhythm |
| P12 | Does it close by looking ahead ("the future of X")? | Yes | Stays in the present | analogy (Claude epilogue fingerprint) |
| P16 | Is it formatted (headers, bullets, bold) where a person would write paragraphs? | Yes | Paragraphs, with formatting only where the genre expects it | measured: SAE detector features (formatting tokens) |

## Voice and evidence

| # | Question | AI default | Human-side | Basis |
|---|---|---|---|---|
| P3 | Are sources, people, products and places named? | Vague ("experts", "studies show") | Named, dated, placed | measured: expert detectors; analogy (StoryScope D1) |
| P17 | Do quotes sound like different real people? | Formal, all the same voice, echoing the body text, always at the end of a paragraph, each with a narrated gesture, every speaker "Dr." | Short snippets, each in its own voice, sometimes awkwardly fitted, placed in different spots, introduced with "said" | measured: expert detectors (quotes in 22.3% of explanations) |
| P4 | Is reaction or emotion performed through imagery, or stated? | Performed, dramatic | Stated plainly, or shown by what someone did | analogy (StoryScope B1, G5) |
| P5 | Does it open with scene-setting or sensory description? | Yes | Opens on the point, a fact, a quote or a moment | measured: expert detectors (time or weather first sentences); analogy (StoryScope B5, C7); "perceived space" bias |
| P18 | Does it use the model phrase templates? | "a mix of X and Y", "a sense of", "the weight of", "a pang of", "the intricate tapestry of"; participle chains ("..., evading his blows"); nominalisation stacks; "seemed to [verb]"; "notes" or "explains" for "said" | Finite verbs with people as subjects; plain "said"; a passive kept where the actor doesn't matter | measured: LAMP (templates absent from human text), Reinhart (participles 2-5x), expert detectors |
| P19 | Do the opening and closing sentences use a stock move? | "While X, Y" thesis; "Here's" or "Based on" openers; "In the heart of" or "In a world where"; "Remember..." or "Ultimately..." closers | Opens on the first real point and stops when the content stops | measured: Argument Collapse (thesis plus concession), Idiosyncrasies (Claude openers and closers), names paper (stock openers across 13-20 models) |
| P20 | Is every paragraph an argument? | 90-100% argument paragraphs; no narration or description | Some paragraphs narrate an example or describe a scene or object (human essays are about 71.5% argument) | measured: Argument Collapse |

## Scoring

- **AI-side rows: 7 or fewer** of 20 (35%). **P13 and P14 should never be AI-side.** Without them, every other fix is paraphrase, and paraphrase keeps the model's fingerprint (Idiosyncrasies, 2502.12150).
- **Every section** (content, structure, voice and evidence) shows at least one deliberate move.
- **Overcorrection: 3 or fewer** rows pushed to an extreme, such as a contrarian angle that isn't true, a meandering tangent, a timeline that confuses, or reader address in formal register.
- **Don't** use slang, contractions or deliberate errors as a humanising lever. Experts who relied on informality as a human signal were the ones fooled, and fake errors damage the work.

## Academic register

The mark scheme comes first. P1 checks only for moralising and vagueness, not for whether a conclusion exists. For P15 and P10, keep the required section order (RQ, method, analysis, evaluation) and apply the move inside sections, by leading each with its strongest evidence. P13 here means a sharper, narrower angle on the RQ, not a contrarian one. Skip reader address. P16: IAs and EEs use headings by convention, so keep them.

---
name: narrative-humaniser
description: Use when writing, rewriting or humanising any prose (essays, coursework, reports, emails, blog and social posts, cover letters, speeches, stories, novels) so it doesn't read as AI-written at the level of content and structure (which argument or plot, how ideas are ordered, resolved, framed and concluded), not only word choice. Also use when text still feels machine-made after humaniser or human_writing_style, when writing feels tidy, generic or predictable, or when someone mentions StoryScope, AI detection, sounding human or discourse-level AI tells.
---

# Narrative humaniser

## What this is

A humaniser for any text, working on three layers in order:

1. **Content.** Which argument, angle, example, plot or name. This is the layer models share most, and paraphrasing can't change it.
2. **Structure.** What's stated vs implied, the order things come in, how it resolves, where the weight falls.
3. **Surface.** Words, rhythm and punctuation. If a `human_writing_style` skill is installed, apply it while writing, and when rewriting existing text run `humaniser` (or a similar surface-editing skill) last. If neither is installed, do this layer yourself: check the finished text against rows P3, P4 and P17-P19 of [prose-audit.md](prose-audit.md) and the word and template lists in the LAMP entry of [research.md](research.md).

Most humanisers only touch layer 3. The research says layers 1 and 2 carry the signal that survives editing.

## What the research shows

The full evidence, with arXiv ids, is in [research.md](research.md). The core paper is StoryScope (COLM 2026). From 61,608 stories by humans and five LLMs, structural features alone detect AI fiction at 93.2% macro-F1. The findings that shape this skill:

1. **Models agree with each other, not with people.** 65.3% of human main arguments in NYT debates were unique, against 3.4% of LLM ones. LLM sub-arguments are "generalized and hedged", while human ones are specific cases. Plots and names echo across models in the same way.
2. **Paraphrase keeps the fingerprint.** After another LLM paraphrased their text, models could still be told apart 91% of the time; only summarising, which restructures and compresses, dropped that to 58%. Surface editing moved StoryScope's detection only 1.6 points. Two texts can share no words and the same skeleton (QUDsim), and rewording leaves plot uniqueness almost unchanged (Echoes). **So change what is said and how it's built, not only the wording.**
3. **The signal is spread out.** No single dimension matters much on its own (removing any one costs at most 1.2 points), so many things have to move at once.
4. **Human writing is rarer and more varied, not a mirror image.** Most human-AI gaps are moderate. Pushing every feature to the "human" extreme makes a new and equally detectable cluster. Aim for the human spread.
5. **Experts read structure and content.** People who use ChatGPT a lot caught 299 of 300 AI articles, even after humanising. They flagged "optimistically vague conclusions", formulaic structure, unoriginal content and quotes that all sound alike. The one expert who was fooled had trusted informality (contractions, slang) as a human signal.
6. **Telling a model to avoid a tell doesn't work.** LAMP's prompt said "avoid clichés... no ornamental language", and all three models still wrote clichés. An "avoid clichéd names" instruction made name repetition slightly worse, and a banlist only moved it. What worked was planning first, then generating candidates and choosing, then editing spans after drafting. The expert-detector authors found the same: post-editing a finished AI draft was the weakest route.

**Limits, stated plainly.** Commercial detectors (Pangram 4: AUROC 0.99, false positives 0.004%) resist adversarial humanising and detect mixed human-AI text. In-context prompted AI fiction was flagged 97% of the time. The one method shown to cut that to 3% was fine-tuning on a real author's complete works, not any prompting technique. Nothing here makes text undetectable, and never claim it does. Use this to write better and less generic prose. Don't use it to hide AI use where a school, publisher or employer requires disclosure.

## Workflow

### 0. Mode

Pick **fiction**, **general non-fiction** or **academic**. When rewriting, read the whole text first. If you have samples of the user's own writing, they outrank every default in this skill.

### 1. Content: get off the hivemind

List the 3-5 most obvious options for the core choice: the main argument or angle, the key examples, the plot premise, the character names. Those are what every model writes. Choose something outside that list that is **still true and defensible**, and ground it in a specific case (a named event, a concrete intervention, a number). For names, write with placeholders and name last. Generate several candidates that fit the setting's real naming culture, pick a registry-style real name, never the first one, and don't keep a favourite first name with a new surname. Banning names like Elara just moves the model to the next attractor. For fiction, also choose the arc on purpose (falls are under-used) and place the setback around 70% and the climax around 90%.

### 2. Skeleton

Write the piece as a skeleton, or extract it from the existing text. List each section's job in order, how people and sources enter, what's stated vs implied, where the strongest point sits, and how it ends.

### 3. Audit

Use [audit.md](audit.md) for fiction (30 measured rows plus 7 extra checks) or [prose-audit.md](prose-audit.md) for everything else (20 rows). First-instinct skeletons score mostly AI-side. In the tests, fiction scored about 30 of 30 AI-side and a blog post scored 11 of 12.

### 4. Re-plan

Meet the targets in the audit file. In rewrite mode this means really reordering, cutting and adding. If only words change, layers 1 and 2 stay put.

### 5. Write, then audit the output

Write with `human_writing_style` if it's installed, keeping the skeleton open. Drafting tends to sneak back the summary ending, the mood-setting opener and even paragraph weight. Re-run the audit on the finished text, because the judges read text, not plans. Then do a span-editing pass. Find the clichés, the exposition that explains what's already shown, the "a [noun] of X and Y" phrases and the run-ons. Rewrite or delete each one; deleting counts as an edit. Where a span is vague, add a fact or an insight, not another image.

### 6. Rarity check

Ask: "Would five models given this prompt build this piece?" If yes, change something load-bearing, such as the angle, the opening move, the order of reveals or the ending.

## Moves: the finding, then the fiction move, then the non-fiction move

| Finding | Fiction | Non-fiction |
|---|---|---|
| Content converges on the obvious | Discard the first premise. Arcs can fall (riches to rags: 14.6% human vs 1.3% GPT-4). | Take a less common angle. Use named cases over general points. |
| Fixed arc | One anachrony that does real work, with the reveal back-loaded. | Break the thesis, support, proposal arc. Open with a case or a concession, and don't end on a proposal by reflex. |
| Spells out the moral (narrator comments on the theme 77% vs 52%) | Never state the lesson. | No restated takeaway or "optimistically vague" ending. (Academic: keep the required conclusion, just don't moralise.) |
| Vague allusions (named references 24% vs 47%) | Name real books, songs, places, brands. | Name sources, people, years, places. |
| Emotion through the body (81% vs 38%) | Name some feelings plainly. | State reactions plainly. Drop dramatic imagery. |
| Atmosphere over action ("perceived space") | Show setting through what characters do in it. Less lush, less smell. | No scene-setting opener. |
| Single track (no subplot 79% vs 57%) | A secondary character with their own want. | One side case or tangent that earns its place. Keep one loose end. |
| Resolved by the protagonist or by "understanding" | Other people or events resolve or half-resolve it. | End on a fact or a consequence, not "the key is balance". |
| Morally clean and hedged (ambivalent 38% vs 59%; strong stance 63% vs 76%) | Ambiguous choices, left unjudged. | A firm stance with its cost admitted. |
| Dense, positive social networks | Sparser casts, some hostile or one-sided ties. | Quotes in different voices, including one that disagrees. |
| All quotes in one voice | Dialogue that sounds like different people. | Short, real-sounding quote snippets that don't echo your own sentences. |
| Formatting tokens as a tell | n/a | Paragraphs where a person would write paragraphs. |
| Grammar of instruction-tuned models (participle clauses 2-5x, nominalisations 2x) | Characters as subjects with finite verbs. Split participle chains. | People as grammatical subjects, fewer nominalisations and "-ing" tails. Keep a passive where the actor doesn't matter, since GPT-4o under-uses them. |
| Rushed pacing (setback at about 57%, climax at about 75%) | Setback around 70%, climax around 90%, short aftermath. | The strongest evidence late-middle, not first and not in a summary. |
| Essays are all argument (90-100% vs about 71.5%) | n/a | Narrate one example and describe one thing. |
| Model phrase templates | Cut "a mix of X and Y", "the weight of", "a pang of", "the air was thick". | Cut "a sense of", "notes"/"explains" for "said", "seemed to [verb]". |

## Claude's own fingerprints

This skill runs on Claude, the most recognisable of StoryScope's five models.

| Fingerprint | Fiction counter | Non-fiction counter |
|---|---|---|
| **Flat escalation** (strongest single signal) | One event clearly bigger than the rest. Let things go wrong at once. | Uneven weight: one paragraph is clearly the point. |
| Low event-type variety | Mix action, public scenes, accidents, paperwork, comedy. | Mix paragraph types: a number, an anecdote, a quote, an objection. |
| Epilogue or flash-forward ending | End inside the last scene. | No "looking ahead" closer. |
| Reverent toward convention | Push against one genre expectation. | Push back on one received framing. |
| Uniform voice, tidy closure | Let other voices in, and leave something open. | Let a quoted voice disagree. Leave a real tension unresolved. |
| Word-level tics: "Here's" or "Based on" openers, "While X, Y", "both", "appears to", "Remember..." closers | Rarely an issue in fiction. | Open on the point. Take a side instead of "while". Cut the "Remember" sign-off. |
| Most vagueness edits of three models in LAMP | Add a concrete fact or a lived insight, not imagery. | Same. |

Don't stack another model's habits instead: gossip plus a narrator looking back across decades (GPT), an ordeal plot with a bleak setting and heavy flashbacks (Gemini), front-loaded backstory (DeepSeek), or an in-medias-res opening with unlabelled characters (Kimi).

## Academic register

The mark scheme comes first. Keep the RQ, thesis, signposting, conventional headings and conclusion. The content and structure moves still apply: a sharper and narrower angle on the RQ (not a contrarian one), named sources and data, specific cases over general points, uneven paragraph weight that favours the strongest analysis, evaluation that leaves a real limitation open, and a conclusion that doesn't moralise or look ahead. No reader address, slang or dramatic imagery. When writing as the user, match their own samples.

## Red flags

| Thought | Reality |
|---|---|
| "I'll run it through a paraphrase or humaniser pass" | Model fingerprints survive LLM rewriting. Change the content and structure first. |
| "I'll add contractions and slang so it sounds human" | Informality is the clue that fooled the weakest expert. It isn't a humanising lever. |
| "I'll ban Elara and other slop names" | Banlists push the model to the next attractor. Generate several candidates, then choose. |
| "The obvious argument is obvious because it's right" | It's also the one every model writes. Find a true one that's less obvious. |
| "Showing beats telling, so I'll render the feeling physically" | That's the largest single AI gap in StoryScope. |
| "The ending should land the message" | Moralising and vague optimistic endings are the most consistent tell. |
| "Open with a vivid scene to hook the reader" | Atmosphere-first openings are a measured AI bias. |
| "I'll max every human feature" | That's overcorrection and creates a new cluster. Human writing varies around moderate values. |
| "I'll add a typo so it looks human" | Never. It damages the work and fixes nothing structural. |
| "I'll just tell myself to avoid clichés" | That instruction was in LAMP's prompt, and every model still wrote them. Edit spans after drafting. |
| "I'll make it more specific with sensory detail" | That's the model's version of specificity, and it reads as purple prose. Add a fact, a name or an insight. |
| "Always active voice" | GPT-4o uses about half the human rate of agentless passives. Keep one where the actor doesn't matter. |
| "This guarantees it passes detection" | It doesn't. Commercial detectors resist humanising. Say so. |

## Files

- [research.md](research.md) is the evidence base: 22 papers, a finding and a rule for each. 12 were read in full and marked; 10 at abstract and results level.
- [deep-read.md](deep-read.md) is the full read of those 12, figure by figure. Use it when a rule needs checking against the source.
- [audit.md](audit.md) has the fiction audit (30 measured rows plus 7 extra checks).
- [prose-audit.md](prose-audit.md) has the non-fiction audit (20 rows, each marked measured or analogy).
- `tests/` holds the before-and-after records.
- `tools/` holds the Scrapling scripts to refresh the evidence (instructions at the end of research.md).

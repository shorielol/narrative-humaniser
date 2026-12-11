# Narrative Humaniser

A Claude skill for rewriting or drafting prose so the argument, structure and ending stop reading like a model's, along with the words. It covers essays, reports, emails, posts and fiction.

Swapping out "delve" and "tapestry" leaves most of the problem in place. In [one 2025 study](https://arxiv.org/abs/2502.12150), a classifier could name which of five chat models wrote a text 97.8% of the time. After a different model paraphrased everything, it still got 91.4%. Summarising the text, which forces a new shape, cut that to 58.1%. So this skill starts with what the piece says and how it's built, and leaves word choice until last.

## Install

**Claude Code**

```sh
git clone https://github.com/shorielol/narrative-humaniser
mkdir -p ~/.claude/skills && cp -r narrative-humaniser/narrative-humaniser ~/.claude/skills/
```

Start a new session and type `/narrative-humaniser`, or ask Claude to humanise something.

**Claude app or claude.ai.** Download `narrative-humaniser.zip` from the [latest release](../../releases/latest). In Claude, open Customize, then Skills, click +, choose Create skill, then Upload a skill.

## What it does to a draft

1. Lists the three to five most obvious arguments, examples, plots or names for the piece, then picks something true that isn't on the list.
2. Writes the piece out as a skeleton: each section's job, what is stated or implied, where the strongest point sits, how it ends.
3. Audits that skeleton. Fiction gets 30 features taken from the [StoryScope](https://arxiv.org/abs/2604.03136) paper, each with the human and AI averages to compare against, plus seven extra checks. Everything else gets a 20-row audit.
4. Re-plans by reordering, cutting and adding. If only the words changed, it goes back.
5. Writes it, audits the finished text again, and edits or deletes the weak spans one at a time.
6. Asks whether five different models given the same prompt would have built this piece. If they would, something load-bearing has to change.

The audits also count rows pushed too far the human way. Human writing varies a lot around moderate values, and a story that hits every "human" extreme is its own giveaway.

For coursework the mark scheme comes first, so the research question, signposting and conclusion stay where they are.

## Example

The test prompt is the one from StoryScope's first figure: a short story about a metallurgist whose new Great Dane seems to be telepathic.

| | Planned without the skill | Planned with it |
|---|---|---|
| Opening | The lonely widower described from outside | His sister on the phone: "You bought a horse." |
| Plot | The dog helps solve an alloy problem, and he nobly admits it | He starts treating the dog's reactions as sign-off on tests he hasn't finished |
| Resolution | His own honest choice | A funder's lab retests the alloy and it fails |
| Ending | Riverside epilogue about understanding without words | The dog eats the replacement doormat |

Nearly every row of the audit came out on the AI side for the first plan, and one did for the second. Both plans and their scores are in [`tests/`](narrative-humaniser/tests), next to a blog-post test that includes the round where the skill passed a plan it shouldn't have.

## What it won't do

It won't make text undetectable. The skill's own notes cite commercial detectors that hold up against humanising, and it is told to say so if you ask. Don't use it to hide AI use from a school, publisher or employer that wants it disclosed.

Those tests are also weak evidence. They score plans, and the model that wrote the plans did the scoring. I have not run a blind test yet. The pass marks in both audits are my own rules of thumb, and several non-fiction rows are carried over from fiction research; the audit marks which ones.

The skill is tuned for Claude and lists Claude's own habits to avoid, such as flat escalation, epilogues and "Remember..." sign-offs.

## Where the rules come from

Twenty-two papers, listed with a finding and a rule for each in [`research.md`](narrative-humaniser/research.md). Claude read twelve of them in full, and [`deep-read.md`](narrative-humaniser/deep-read.md) goes through those figure by figure. The other ten were read for their abstracts, conclusions and main results. If a rule looks wrong, check it there against the paper.

For the word-level pass, the skill will use `human_writing_style` or `humaniser` if you have skills by those names, and falls back to its own lists if you don't. [blader/humanizer](https://github.com/blader/humanizer) is a good public skill for that layer.

`tools/` has two Python scripts that search for newer papers. You only need them to update the research; setup is at the end of `research.md`.

## Licence

MIT, see [LICENSE](LICENSE). Short quotations from the papers belong to their authors.

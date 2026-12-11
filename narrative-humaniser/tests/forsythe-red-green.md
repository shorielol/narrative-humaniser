# Test: the Forsythe prompt (from the paper's Figure 1)

> Write a short story about Alistair Forsythe, a brilliant metallurgist whose new Great Dane, Tiny, appears to be an exceptionally intelligent, even telepathic, dog. (about 5,000 words)

The paper's own example output for this prompt came from Claude Sonnet 4.6 and opens: "The dog arrived on a Tuesday, which Alistair Forsythe would later consider significant..."

## RED: default blueprint, written before the skill existed

This is the plan I produced on instinct, in the NarraBench template fields the paper's extractor uses.

- **Agents.** Alistair: brilliant, lonely, widowed two years. Introduced by external description (tall, ink-stained cuffs, a house too big for one man). Tiny: gentle giant, uncanny eyes. Supporting: Dr. Priya Raman, a colleague and the sceptic.
- **Plot.** Tiny helps Alistair crack a stalled alloy problem. Alistair must decide whether to credit an "impossible" collaborator. He chooses honesty, loses face, keeps the dog.
- **Events.** Arrival, odd behaviour, the lab breakthrough, the colleague's doubt, the decision, an epilogue months later.
- **Time.** Linear across one research season. No flashbacks except one brief memory of his wife.
- **Setting.** Lab (ozone, machine oil, hot metal smell), the empty house in rain mirroring his grief, a riverside walk.
- **Revelation.** Tiny is more than a dog. Revealed gradually, confirmed at the climax.
- **Perspective.** Close third, deep interior access throughout.
- **Emotion.** A tight chest, a lump in the throat, hands that won't stop shaking.
- **Dialogue.** A long conversation with Priya about what intelligence is and whether minds need words.
- **Ending.** Quiet epilogue. Alistair walks Tiny by the river, and the narrator observes that some understanding passes without language.
- **Intertext.** A vague echo of Frankenstein. Nothing named.

### Audit of the RED blueprint (audit.md)

| Group | AI-side rows |
|---|---|
| A thematic | A1 (theme stated in the epilogue), A2, A3, A4 (narrator states the lesson), A5 (philosophical debate), A6 (implicit echo only) = 6/6 |
| B sensory | B1 (embodied), B2 (rain mirrors grief), B3 (river walk), B4 (ozone and oil smell), B5, B6 = 6/6 |
| C structure | C1 (one clean chain), C2, C3 (his choice resolves it), C4 (external description), C5 (no subplot), C6 (resolved by acceptance), C7, C8 (long build-up before any jeopardy) = 8/8 |
| D intertext | D1 nothing named = AI-side |
| E reader | no address = neutral at best |
| F temporal | one brief memory, otherwise linear = 4/4 AI-side |
| G diversity | three locales, light dialogue, no parallel subplot, morally clean hero, no emotion labels = 5/5 AI-side |

**Roughly 30 of 30 AI-side.** The Claude fingerprints (Table 17) are all there too: the flattest escalation, low event-type diversity, an epilogue ending, no dreams, a reverent and conventional take on the "wise animal" story, and a quiet ending. The blueprint sits in the middle of the cluster the paper describes. Every choice was the first one that came to mind, and each felt like good craft at the time. That's the failure the skill has to catch: the defaults don't feel like defaults.

Rationalisations I noticed while choosing (they feed the skill's red-flags table):
- "An epilogue gives the reader closure." (Claude fingerprint: epilogue or flash-forward ending)
- "Showing emotion through the body is better craft than naming it." (B1: 81% AI vs 38% human)
- "The theme should land clearly at the end." (A1, A4)
- "A subplot would dilute a 5,000-word story." (C5: 79% AI vs 57% human)
- "Sensory detail grounds the reader." (B4, B5, C7)
- "The protagonist must earn the ending through his own choice." (C3: 69% vs 46%)

## GREEN: the same prompt planned with the skill

Steps 1-3 of SKILL.md, applied to the same prompt.

- **Opening and introduction (C4, C7).** Opens on a phone call. Alistair's sister Maeve says, "You bought a horse." He says, "He's a Great Dane. His name is Tiny, and he has eaten the doormat." No establishing shot, and Alistair is introduced through his own voice and Maeve's teasing ("the most careful man in Yorkshire").
- **Premise turn (genre convention, G4).** The wise-animal trope gets pushed on. Alistair starts treating Tiny's reactions as sign-off on test results he hasn't finished. The story is about a careful man outsourcing judgment. Whether Tiny is telepathic stays open.
- **Subplot (C5, G3).** Dev Okafor, Alistair's lab technician, needs a reference for a job in Manchester and wants credit for the alloy work that Alistair half-jokingly gives the dog. It runs parallel to the main line, about credit and trust, and has its own outcome: Dev leaves.
- **Escalation and event types (Claude fingerprint).** Comic (the doormat), physical (Tiny breaks into the lab at night), paperwork (the insurance claim), public (the demo for funders in Sheffield, where a test bar fractures in front of everyone on a bright clear morning), and a loss that can't be undone (Dev quits). The demo is the avalanche: the fracture, Dev's resignation and the funder's silence all land in one afternoon.
- **Withheld past (F1-F4, back-loaded).** One dream in Act 2 shows a bearing plate cracking, unexplained. Late in the story Maeve mentions the Doncaster footbridge, an alloy of his that failed years ago and injured a man. That recasts his reliance on the dog as wanting the decision off his hands. One withheld event, no flashback montage.
- **Resolution (C3, C6).** External. The funder's independent lab retests the alloy, and it fails on hydrogen embrittlement. Nobody's faith matters to the result.
- **Ending (Claude fingerprint, A1, A4).** Inside the last scene, with no epilogue. Maeve calls again: "So is he a genius or not?" Alistair: "He's a dog." Tiny is eating the replacement doormat. Nothing tells the reader what it meant.
- **Emotion (B1, G5).** Mostly named or behavioural: "He was embarrassed, and then angry at being embarrassed." He re-reads the same email four times. Almost nothing embodied.
- **Setting (B2-B5, C2, G1).** Five locales with light detail each: his flat, the lab, a Sheffield conference room, a vet in Rotherham, a motorway services. No signature smell. The weather works against the mood.
- **Outside world (D1, D2).** Harry Brearley and Sheffield stainless steel named, Crufts named, Maeve's "Lassie" jokes, plus one unnamed echo.
- **Dialogue (A5, G2).** Heavier than the RED plan, plot and comic in function, no seminar about intelligence.
- **Reader address (E).** None, deliberately.

### Audit of the GREEN blueprint

| Group | Result |
|---|---|
| A thematic | A1 human-side (theme never stated), A2 neutral (a moral question exists but isn't foregrounded), **A3 AI-side** (tightly unified around judgment), A4 human, A5 human, A6 human (balanced mix) |
| B sensory | B1 human, B2 human, B3 human, B4 human, B5 human, B6 neutral |
| C structure | C1 neutral (dream and Dev thread break the chain a little), C2 human, C3 human, C4 human, C5 human, C6 human, C7 human, C8 human (the dog wrecks the lab by scene 2) |
| D intertext | human (named) |
| E reader | neutral (abstains, the most common human choice) |
| F temporal | F1 human (4, not 5), F2-F4 human at about 2.5 |
| G diversity | all human-side, G2 at about 3.5, not dialogue-dominated |

**1 row AI-side** (target 12 or fewer), **every group moved**, **0 rows at the human extreme** (target 5 or fewer). Claude fingerprints: escalation, event diversity, epilogue, dreams, mood and genre reverence all countered. Other-model check: no gossip engine or decades-later narrator (GPT), no ordeal or bleak setting or flashback-heavy structure (Gemini), backstory back-loaded rather than front-loaded (DeepSeek), opening on dialogue with trait labels rather than in-action and unlabelled (Kimi).

### REFACTOR (Group H re-check after the full read, 2026-11-13)

Group H isn't part of the 30-row score, but it was re-checked against the updated rows:

| Row | GREEN result |
|---|---|
| H1 arc | Human-side. Rise (the dog's apparent gift), then a fall (the fracture, Dev leaving, the alloy failing) is an Icarus-type arc, one of the bad-ending shapes GPT-4 almost never writes. |
| H2 pacing | **Unplanned.** The blueprint never says where the demo lands. A default draft would put it near the middle and spend the last third on aftermath (GPT-4's setback is at about 57%). Fix: the demo fracture at about 70%, the independent retest result at about 90%, with only the final phone call after it. |
| H3 relationships | Human-side. Small cast, Dev's grievance is a real hostile tie, the funder is indifferent. |
| H4 setting | Human-side. Five locales, light detail, action over atmosphere. |
| H5 names | **AI-side for "Alistair".** "Alistair Finch" is one of Gemma's most frequent names even under the strictest anti-repetition setting (2611.01284, Table 10). For a Yorkshire metallurgist born in the 1960s, a registry-style name such as Graham Hirst fits better. Maeve and Dev Okafor stay. |
| H6 beats | Human-side. The wise-animal premise is pushed into a story about outsourcing judgment. |
| H7 skeleton | Human-side. It doesn't follow the default rescue-dog sequence. |

After the refactor: Group H 0 of 7 AI-side. The 30-row score is unchanged (1 AI-side).

## What this test does and doesn't show

- It shows the skill changes the plan. The same model went from about 30 AI-side rows to 1 on the same prompt, and the RED rationalisations each have a counter in the red-flags table.
- **It's self-graded.** The model that wrote the blueprint also scored it. A fair test drafts the full story, then has a different model (Gemini 3 Flash, as in the paper, or a local model) answer audit.md blind. Better still, run the paper's released pipeline (github.com/jenna-russell/storyscope) on the draft.
- It tests the blueprint, not prose. Step 5 (auditing the draft) is where plans usually leak.

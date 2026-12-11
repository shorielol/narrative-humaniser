# Test: a non-fiction prompt

> Write a 600-word blog post for sixth-form students on why they should sleep more during exam season.

## RED: default skeleton, written before the non-fiction layer existed

1. Opener: "Picture this: it's 2 a.m., your desk lamp glows, and your notes blur together."
2. Paragraph on why sleep matters for society and young people's wellbeing.
3. "Studies show" sleep consolidates memory. No source named.
4. Three tips (screens off, regular schedule, no caffeine after 4 p.m.), one paragraph each, equal length.
5. Addressing the counter-argument "but I need the hours to revise", resolved neatly.
6. Conclusion: "Ultimately, the key is balance. By prioritising sleep, you set yourself up for success, now and in the future."

### Audit (prose-audit.md)

P1 AI (restated takeaway), P2 AI (paragraph 2), P3 AI ("studies show"), P4 AI (blurring notes, glowing lamp), P5 AI (scene-setting opener), P6 AI (single track), P7 AI ("the key is balance"), P8 AI (two paragraphs before the point), P9 neutral (the counter-argument is handled, but tidily), P10 AI (problem then solution), P11 AI (equal-weight tip paragraphs), P12 AI ("now and in the future").

**11 of 12 AI-side.** Rationalisations noticed: "a vivid opener hooks the reader", "the conclusion should reinforce the message", "three tips gives it structure".

## GREEN: skeleton with the skill

1. Opens on the point and a named fact. In Walker's and Stickgold's sleep-and-memory work, people who slept after learning recalled more than people who stayed awake. (Verify the exact study and figure before publishing. Flag `[CHECK SOURCE]` rather than invent a number.)
2. The surprising fact held until here (P10): the all-nighter costs the material you learned the day before, not just the next day's focus.
3. Short side case (P6): a student quoted by name, with consent, or a clearly marked composite, who switched to sleeping before a mock and what changed. One loose end stays: it didn't help their maths.
4. One long paragraph on the single tip that matters most (P11: uneven weight). The other two get one line each.
5. A position with its cost (P9): "Some nights you will lose an hour of revision to this, and that's the trade."
6. Ends in the present on a concrete step (P1, P7, P12): "Tonight, set the alarm for the time you need to wake, count back eight hours, and stop there."
7. Reader address is fine in this register (a blog). Used lightly.

### Audit

P1 human, P2 human, P3 human, P4 human, P5 human, P6 human (the loose end stays), P7 human, P8 human, P9 human, P10 human, P11 human, P12 human. Overcorrection check: none extreme. The tangent is one short paragraph, and the position is moderate.

**0 of 12 AI-side.**

## REFACTOR (after the research pass, 2026-11-13)

The new measured rows from prose-audit.md were run against the GREEN skeleton above, which had scored 0 of 12:

- **P13 AI-side.** "Sleep consolidates memory, so all-nighters cost you" is the argument every model reaches for first (Argument Collapse: 3.4% of LLM main arguments are unique).
- **P14 AI-side.** The tips (screens off, a regular schedule, caffeine) are generalised advice that fits any sleep article.
- **P15 AI-side.** It opens with a direct claim, supports it, and ends on a proposal ("Tonight, set the alarm..."), which is the fixed LLM arc.
- P17 neutral. The quoted student was unspecified, which risks the one-voice-quote tell.

**3 AI-side, including both content rows that must never be AI-side.** The old skill passed a skeleton that would still converge with every other model's version. This was the gap the research pass found.

### GREEN v2

- **Angle (P13).** The usual exam-season mistake isn't late nights. It's waking at a different time every day once study leave starts. Teenagers' body clocks already run late (Carskadon's work on adolescent circadian delay, `[CHECK SOURCE: exact citation]`). Drifting wake times push the clock later still, so the brain is out of sync on the morning of a 9 a.m. paper. True, defensible, and not the first thing any model writes.
- **Specific case (P14, P17).** Opens on a concession and a case: study leave, day four, the alarm that has moved from 7:00 to 10:30. A short quote from a real student only with consent, or no quote. No invented testimony.
- **Arc (P15).** Concession, then the case, then slowly built evidence, then the cost. It doesn't end on a list of tips.
- **Stance with cost (P9).** "Get up at exam time every day, including the days you have nothing on. The first three mornings are miserable."
- **Ending (P1, P12).** A consequence in the present, not a proposal: the paper starts at the same time whether your body agrees or not.
- **Format (P16).** Paragraphs, no tip list.

Audit: P13, P14, P15, P9, P1, P12 and P16 human-side. P17 human-side (no fabricated quote). The remaining rows are unchanged from GREEN. **0 of 17 AI-side**, with no row at an extreme: the angle is a mainstream sleep-science point, just not the usual one.

### REFACTOR 2 (after the full read of the 12 papers, 2026-11-13)

The audit grew from 17 rows to 20 (P18 phrase templates, P19 stock openers and closers, P20 paragraph modes). GREEN v2 was re-scored against them:

- **P19 AI-side.** GREEN v2 opens on a concession plus thesis ("The usual exam-season mistake isn't late nights. It's waking at a different time..."). The full read of Argument Collapse shows thesis-plus-concession is the LLM opening move. The phrasing is also the "not X, it's Y" negation-contrast that human_writing_style bans. The previous pass had called a concession-first arc human-side; that was wrong for the *opening*.
- **P20 human-side** only if the case (day four of study leave) is told as narration, not summarised as a point.
- **P18 neutral.** A skeleton can't be scored on phrase templates; this must be checked on the drafted text.

GREEN v2: **1 of 20 AI-side.** That's within the threshold, but cheap to fix.

### GREEN v3

- **Opening (P19, P20).** Open on the narrated case: day four of study leave, the alarm that has drifted from 7:00 to 10:30, the 9 a.m. paper next Tuesday. The claim comes second and is stated positively: "Waking at a different time every day once study leave starts is what does the damage." Any concession sits later, where the evidence is.
- **Arc (P15).** Case, then claim, then slowly built evidence, then the cost. No tip list, no proposal ending.
- Everything else as GREEN v2.

Audit: **0 of 20 AI-side.** P18 is still to be checked once the piece is drafted.

## Caveats

- Self-graded, as with the fiction test. A fair check is a blind audit by another model.
- Several non-fiction rows are now measured (P5, P13-P15, P17-P20). The rest are still analogies to the fiction measurements.
- The GREEN skeleton refuses to invent sources. It names real researchers whose work exists and flags the exact figure for checking. The skill must never trade specificity for fabrication (human_writing_style, Part 6).

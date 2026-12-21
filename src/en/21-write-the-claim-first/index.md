<!-- status: review -->
<!-- evidence: M -->
<!-- lab: labs/21-write-the-claim-first/NO_CODE.md -->

# Chapter 21 — Write the Claim Before the Run

> **Thesis**: "The matrix runs" is an engineering check, not a falsifiable claim, and every acceptance bullet the companion's first M4 pass carried was an engineering check — the dry run printed its arms, and the live two-arm matrix ran — and it spent {{num:m4_s1_minutes}} minutes on a flat axis whose flatness a committed baseline had already made computable, bought a failure cause instead of a conclusion, and lacked the one page that would have named the flat-result sentence in advance — `{{num:plan_claim_flat}}`, never `{{num:plan_claim_never}}`.
>
> **Deliverable**: a one-page pre-registration for one arm pair, with the stop rule and the flat-result sentence filled in before the run.

## What this chapter is about

Ask whether an experiment is ready to run and the answer arrives in one breath: the matrix runs. Every arm produced a row per attempt, every row parsed, the report rendered. That is a real check and worth having, because most experiments fail on exactly that. It is also not the check that decides whether the minutes were worth spending: it would pass just as cleanly on a corpus that cannot answer the question, and when the chart comes back flat it leaves the sentence to be written afterwards, by whoever is holding the chart.

Two kinds of statement live in a run's ticket. An engineering check is a claim about your program: the code did what you built it to do. A falsifiable claim is a statement about the world, with a named observation that would make it false. The first has a command that prints PASS or FAIL, so it is the one written into the ticket and used to close a milestone. The second is a sentence, so it stays in someone's head — and a sentence kept in a head is rewritten the moment the table arrives. The companion project found this out on its first M4 pass and wrote the lesson into its own plan.

The chapter is about the page it did not have: the two kinds of check (Point 1), what M4's minutes bought (Point 2), the nine elements of a pre-registration (Point 3), and the two flat-result sentences written before the data (Point 4). The exercise is paper (Point 5), and the last point is the failure all of this prevents (Point 6). There is no program here: the artifact is a page written before the run, and `labs/21-write-the-claim-first/NO_CODE.md` holds its skeleton.

- [ ] Engineering check, falsifiable claim
- [ ] The M4 lesson: the answer was on the desk
- [ ] The one page: nine elements
- [ ] The flat-result sentence, written in advance
- [ ] The exercise: fill the page, and the stop rule
- [ ] Counter-example: a flat chart becomes a claim about the world

### Point 1 · Engineering check, falsifiable claim

Side by side, the two kinds of statement differ in the third row, not the first:

| | Engineering check | Falsifiable claim |
|---|---|---|
| What it says | the matrix runs: every arm produced a row per attempt, every row parsed, the report rendered | on this corpus, with this grader and this budget, arm A solves at least k more tasks than arm B, at cost c |
| What would make it false | a crash, an unparsed row, a missing field, a non-zero exit | an observation: the paired test lands in the null region, the interval covers zero, a task that should disagree does not |
| When it is enough | before the run, to know the code path works | when the decision in front of you has a wrong answer available to it |

"The matrix runs" answers only the first row of the middle column: it says the code path executed, and it cannot be false about the world because it says nothing about the world — a virtue in a smoke test, a defect in an acceptance criterion. A sentence becomes falsifiable when you can name the observation that would kill it, which is why that column's second row lists possible results rather than possible errors.

The asymmetry has a practical consequence. An engineering check is cheap to satisfy and cheap to defend: run the command, paste the exit code, close the ticket. A falsifiable claim costs attention before the data — you have to imagine the outcome you do not want and say what you will write if it arrives. That is the work this chapter asks for, and it is skipped because nothing fails when you skip it.

**Named failure mode — the criterion that can only pass.** Symptom: the milestone's done-line is "the matrix runs" or "the report renders", both of which print PASS on any corpus including one with no resolving power, and the flat chart is entered in the log as a finding. The fix is to write the ticket with two criteria — the engineering one as a command with an exit code, the claim one as a sentence with an observation that would kill it — and to let only the second close the entry as evidence.

### Point 2 · The M4 lesson: the answer was on the desk

The companion's account of M4 is in `PLAN.md`, under "What M4 taught, and what it changed". The first pass was a matrix: two arms, `flash` and `local`, twelve tasks, two repetitions each. Its acceptance criterion was settled before the run and it was the engineering one — the matrix ran. The pass took {{num:m4_s1_minutes}} minutes. It also carried a silent `max_steps` override, discovered later, which voided its numbers and cost the headroom task its `step_limit` stop — chapter 1 tells that half.

While it ran, the answer was already on disk. The corpus's committed baseline recorded the reference configuration solving all but one of its tasks, in every repetition; chapter 1 shows how to use that table without quoting an absolute rate from it. Two competent arms that solve the same tasks every time can disagree only on the one task with headroom, and one disagreeing task at two repetitions cannot produce a significant split. Thirty seconds with the baseline and the floor from Point 4 would have said so — a fact about the corpus, computable before anyone spent a minute.

The pass happened anyway, and this is not an argument that it should not have. It bought one fact a baseline cannot give: how the failures ended. Every failed attempt was `step_limit` or `error`, and none was a wrong fix. A solved count calls that task the hardest one; the failure cause says it was the only task with headroom and nobody finished it. That is worth the minutes, and it is not a conclusion about which model is better — which is what a two-arm matrix is usually run to get.

Here is the companion's second lesson, quoted verbatim from `PLAN.md`; the italics are the plan's own, and the rest of this chapter unpacks it:

```
2. **The acceptance criterion measured the wrong thing.** "The matrix runs" is an engineering check. What
   M4 needed was a falsifiable claim registered *before* the data, in the spirit of TinyCode's abandonment
   condition: *if two arms agree on ten or more of twelve tasks, the corpus has no resolving power, and the
   entry records "corpus insufficient" — never "models equivalent"*. Omitting that is how a flat chart turns
   into a claim about the world.
```

Read the shape of what it asks for: not an instruction to be careful, but a conditional with a number in it — two arms agreeing on ten or more of twelve tasks — and a prescribed record that has to use specific words. Both halves can be checked by a reader who was not in the room: the first against the table, the second against the entry. And its model is not a statistical procedure but an abandonment condition, the rule in a benchmark like TinyCode that says when a run is no longer worth continuing — which is something a smoke test cannot say at all.

**Named failure mode — the verdict written after the table.** Symptom: the entry's conclusion sentence is drafted in the same sitting as the table it summarizes, and it reads "the two models are comparable" or "no difference was observed". The fix is to move that sentence earlier: write both branches of the verdict into the page before the run, so a flat chart selects a sentence instead of inspiring one.

### Point 3 · The one page: nine elements

A pre-registration is one page, not a protocol document. Its job is to remove the degrees of freedom a charitable reader would otherwise spend on you — what you would have written had the numbers come out the other way. Nine fields do that work.

| Element | What a reader gets from it |
|---|---|
| Claim, in both directions | the two verdict sentences, written before the data: one for a significant test, one for a flat one |
| Arms | which configuration is which — model route, harness, and the field nobody overrode |
| Corpus, version, expected discordance | the task set, its commit, its size, and how many tasks you expect to disagree; the last forces the resolving-power arithmetic before spending |
| Budget | timeout per attempt, reps, max steps, token cap — the pin on the cell that makes the score belong to one configuration |
| Grader | whether a command decides the outcome or a judge does, because a judge's error is part of the measurement |
| Statistic and unit | the paired task-level contrast and its test; the unit is the task, so repetitions do not add evidence |
| Stop rule | the reading at which the run stops, phrased as a sentence about the corpus |
| What would refute | the observation that makes the claim false, named before the data arrives |
| Signed and dated | that the page predates the data, so the flat-result sentence was not chosen afterwards |

Most of these are bookkeeping. Two are not. **Expected discordance** is where the exercise pays for itself: not a guess, but the arithmetic from Point 4 run against your own baseline — and writing it down is the moment you learn whether the corpus has enough headroom to see the difference you are asking about. **Statistic and unit** stops a familiar mistake: the paired test resamples tasks, so a page that names the unit as the task cannot later be defended by raising repetitions from two to four, which sharpens each task's verdict and adds not one unit of evidence.

Put the page where the report will go — `prereg.md` beside the report directory — and let the report cite it by date. The companion did not have this page; the paragraph quoted above is what it wrote one run too late, which is the usual order and the one this chapter tries to reverse.

**Named failure mode — a pre-registration with one branch.** Symptom: the claim line reads "arm A will solve more tasks than arm B" and nothing is written for the case where the test is not significant, so the flat table gets whatever sentence is standing nearby. The fix is to fill the claim field with both branches, as the exercise's skeleton does, so the flat outcome is one of two sentences you already wrote down.

### Point 4 · The flat-result sentence, written in advance

A non-significant paired test supports exactly one reading, and it is about your design: this many tasks, at this budget, with this grader, could not separate these arms. It does not support "the models are equivalent". Those are two sentences with different subjects — one about the measurement, one about the world — and only the first is readable from a p-value that failed to be small.

How far the first sentence reaches is arithmetic. On twelve tasks an all-one-way split has to reach {{num:mcnemar_min_discordant}} discordant tasks before exact McNemar drops below 0.05; at six the two-sided value is {{num:mcnemar_p6}}. The re-measured M4 report sits well under that floor — three discordant tasks against a floor of {{num:mcnemar_min_discordant}}: {{num:m4_s2_flash_solved}} against {{num:m4_s2_local_solved}}, paired p = {{num:m4_paired_p}}. The m7 pairing crosses vendors on a larger corpus and shows the same shape from the other side — {{num:m7_p}}, with the requirement printed beside the verdict, because exact McNemar needs {{num:m7_needed}} discordant tasks before a one-way split reaches the threshold. A tool that prints the requirement next to the verdict is telling you which sentence the verdict licenses.

| Sentence | Its subject | What would make it false | Readable from a non-significant test |
|---|---|---|---|
| `{{num:plan_claim_flat}}` | the corpus and the design | a larger or harder corpus that does separate the same arms | yes — it restates what the test printed |
| `{{num:plan_claim_never}}` | the models | one task, in any corpus, where they differ — or one cost axis where they diverge | no — it needs a margin declared in advance and a test built to detect equivalence |

The second sentence is not a stronger version of the first; it is a different experiment. To say two models are equivalent you must first say equivalent to what margin, and then run a test built for that question, because absence of evidence is a fact about your sample while near-equality is a claim about a tolerance. A flat chart cannot supply the margin after the fact, which is why the companion's rule is a word-for-word requirement on the entry rather than a taste for modest language. `{{num:plan_claim_flat}}` is the sentence the test paid for; `{{num:plan_claim_never}}` is the sentence it does not license.

**Named failure mode — a withheld floor.** Symptom: a paired report prints a verdict of "indistinguishable" and a p-value, and never how many discordant tasks a significant split would have needed. The fix is to print the floor beside the verdict, as the companion's paired report does; a reader who cannot see the floor cannot tell a design with no power from a world with no difference.

### Point 5 · The exercise: fill the page, and the stop rule

This chapter has no program. The exercise is a page, and its skeleton is `labs/21-write-the-claim-first/NO_CODE.md`: copy it and fill it in for one arm pair of your own, or for the companion's M4 pair, `flash` against `local`, now that you know what happened to it. Three things count as done: a verdict sentence for a flat result written before the data, a corpus size and budget filled in rather than left as placeholders, and one sentence naming what would refute the claim.

Of the nine fields, the one that changes behaviour is the stop rule. The other eight describe the run; the stop rule decides when you stop paying for it. Before the run the rule is arithmetic you already have — two arms agreeing on ten or more of twelve tasks means no resolving power — and it says do not spend the {{num:m4_s1_minutes}} minutes. After the run it is a sentence already written, and it says the entry closes with the corpus as its subject. Without a rule the system still has a stopping condition, but it belongs to the harness — a timeout per attempt and a token cap, both conditions on single attempts, not on the question. A matrix can run every task to completion after the answer has stopped changing, and it will.

The field easiest to skip and costliest to leave empty is "what would refute". If no observation could make the claim false, you have written an engineering check in the grammar of a claim, and the tell is that every possible outcome is compatible with it. Naming the refuting observation is also what keeps the two branches honest: a claim that arm A solves more tasks has a flat branch only if the test could have come out significant — the same computation as the expected-discordance field.

**Named failure mode — the budget, not the question, ends the run.** Symptom: the only stop conditions in the configuration are a timeout per attempt and a token cap, the matrix runs to the last task, and a result already flat at task four is entered as a finding. The fix is to write the reading at which the corpus runs out of resolving power into the page before the run, and to make the entry's sentence depend on it.

### Point 6 · Counter-example: a flat chart becomes a claim about the world

The counter-example is the one this chapter is named for. Its first two links are on record: an acceptance criterion that says "the matrix runs", and a chart that comes back flat. The plan names the third link itself, as the thing its own omission would produce — omitting the registered claim is how a flat chart turns into a claim about the world — and that is the sentence the chain below is written to prevent. Nothing in such a chain is a lie: the runs happened, the rows parsed, the test was computed and the interval printed. The false step is the sentence attached to the chart, and it survives review because the chart is honest all the way down. The subject of a flat chart is the measurement; the sentence quietly changes the subject to the models.

**Named failure mode — a flat chart becomes a claim about the world.** Symptom: the acceptance criterion says "the matrix runs", and when the chart comes back flat the entry says the models are equivalent while the corpus, the grader and the budget are never named again. The fix is to write the stop condition and the flat-result sentence before the run, so that a flat chart selects a sentence about the corpus instead of inventing one about the models.

What a flat chart does license is narrow enough to say in one sentence: on these tasks, with this grader, at this budget, this test could not separate these arms. Chapter 27 separates the three ways a table can be flat — a corpus that cannot see, models that genuinely agree on the axes measured, and a run that was never an experiment — because the sentence is the same in all three and the next action is not. Writing the sentence first does not tell you which one you have; it makes sure you find out before you file the claim.

What this chapter does not prove: that a pre-registration makes a result right. It rules out one failure — the verdict chosen after the table — and it does not raise the corpus's resolving power, which stays chapter 23's arithmetic ({{num:mcnemar_min_discordant}} discordant tasks at n = 12).

## Self-check

1. Turn "the matrix runs" into a falsifiable claim: name the observation that would make it false, and the sentence you would write if the paired test came back flat.
2. A paired test on twelve tasks returns p = 0.4 with two discordant tasks. Which sentence in Point 4 is licensed, and what would you have to declare in advance before the other sentence could be tested at all?
3. Why does writing the stop rule down change what the run costs, when the same arithmetic was already computable from the baseline?

## How this chapter connects

Chapter 22 takes the page's arms and budget fields forward: a run over several arms is a matrix, not a point, and the design question is how the cells are laid out. The discipline this page compresses onto one side of A4 is chapter 9's design of experiments; the floor in Point 4 and the reason a p-value cannot carry the second sentence are chapter 10's testing and power; the ledger the entry is closed in, and the rule that a milestone's done-line is a claim rather than a command, is chapter 25; and the three kinds of flat that a flat-result sentence has to name are separated in chapter 27.

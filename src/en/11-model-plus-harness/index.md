<!-- status: done -->
<!-- evidence: R -->
<!-- lab: none -->

# Chapter 11 — An Agent Is a Model Plus a Harness

> **Thesis**: The same model re-run under a different harness drifted by a median of {{num:ev_drift_median}} and by as much as {{num:ev_drift_max}} across {{num:ev_pairs}} same-model pairs, so the object a leaderboard row scored was never the model alone — it was a model plus a harness, and a score quoted without its harness is a score about neither.
>
> **Deliverable**: the eight parts of a harness with the one question each answers, the magnitudes that show how far a score moves with them, and the rule for what you may still say about a row once the harness is named.

## What this chapter is about

You have read a leaderboard the way the table invites you to read it: down the rows, one model per row, one score in the last column. Row A reads higher than row B, so you write down that model A is better than model B. The inference feels like arithmetic — same benchmark, two numbers, compare them — and this chapter is about why the measurement does not support it.

The number in that row was not produced by a model. It was produced by a program: a model in the middle of a loop that decides what it sees, what it may do, and what it may try again. Change that program and leave the model's weights untouched, and the score moves — not by a rounding error but by more than most of the gaps leaderboards argue about. So the first job of this chapter is to name that program and its parts; the second is to put a number on how far the score moves when only the program changes, with the scope of that number attached every time it is quoted.

The evidence is literature, not a run of ours — the chapter carries `R` in its header for that reason. Every magnitude below is a statement about particular leaderboard pairs on particular benchmarks, published in 2026, and each one carries a scope that travels with it. The central source is Synopticon Research's [*The Harness Moves the Score*](https://synopticonresearch.com/articles/harness-effect/) (2026)[^synopticon-harness], which collected leaderboard entries naming the same model and measured how far apart their scores sat. Kapoor et al. (2024)[^ai-agents-that-matter] made the neighbouring argument: an agent's headline number hides the design choices that produced it, and a number printed without them is one nobody can reproduce.

- [ ] A row names a model; the object is a model plus a harness
- [ ] Same model, different harness: the drift measurement
- [ ] The extreme single case: one model, two scaffolds
- [ ] How much of the score the harness owns
- [ ] The mechanism: failures handed back in a usable form
- [ ] The counter-example, and the sentence you may not write

### Point 1 · A row names a model; the object is a model plus a harness

A leaderboard row has two visible fields and a hidden third. The visible ones are a model name and a score. The hidden one is the harness: everything that turned the first into the second. When you compare two rows of the same leaderboard you are comparing two configurations, not two models, unless the table states that the harness was held fixed — and a table rarely does, because the harness is usually a footnote, a tooltip, or the name of whoever submitted. A harness is not an adjective on the side of the model. It is the part of the measurement that decides what the model sees, what it may do, and what it is allowed to try again.

To talk about it without hand-waving, the companion's outline fixes the harness at eight parts. The second column is the question an evaluator asks about each part — not a rhetorical question, the one a metric on that part would answer:

| Part of the harness | The ability question it answers |
| --- | --- |
| 1. Agent loop / control flow | Single-turn ReAct, plan-and-execute, or branch and backtrack? |
| 2. Context management | What is compacted or retrieved into the window, and what is lost when it is? |
| 3. Tool surface | How many tools, at what granularity, and can the model act on the error text they return? |
| 4. Execution sandbox | Is each task isolated, snapshotted and reset before the next one? |
| 5. Error handling / self-correction | When an action fails, is the failure handed back in a usable form, and is a retry possible? |
| 6. Built-in verification | Does the harness check the answer before submitting it? |
| 7. Permissions / human-in-the-loop | Which actions require approval, and where does the run stop and wait? |
| 8. Observability | Can a later reader reconstruct the decision chain from the trace? |

{{figure:7}}

Figure 7 sets the eight parts out side by side, each with the question it answers. Not every scaffold implements all eight, and the parts interact: a loop that never replans makes a rich tool surface useless. But the list turns "the harness" into something you can point at — when your score moves after a change, or disagrees with someone else's on the same task set, these are the questions to ask first.

**Named failure mode — the invisible column.** Symptom: a comparison table has a column for the model and a column for the score and no column for the harness, so the two rows differ in two things at once and the write-up credits the difference to the model. The fix is to look for the harness where the table keeps it — the paper's methods section, the leaderboard's submission form, the tooltip — and if there is none, to write "harness unstated" beside the row instead of a comparison.

### Point 2 · Same model, different harness: the drift measurement

The study this chapter rests on did the obvious thing that leaderboards make possible: it found entries that named the same model and compared their scores. After normalising version strings it was left with {{num:ev_pairs}} pairs whose model was identical, spread across nine agentic benchmarks. Across those pairs the score drifted by a median of {{num:ev_drift_median}}, and one pair moved by {{num:ev_drift_max}}. The companion's evidence register records the study's findings with their scope attached, quoted verbatim:

```
| Finding | Magnitude | Scope | Source |
| --- | --- | --- | --- |
| Score drift across harnesses, same model | **15.6pp median, 48pp max** | 64 same-model pairs (identical after normalising version strings), across 9 agentic benchmarks | Synopticon, *The Harness Moves the Score*, 2026 |
| Extreme single case | 42% vs 78% | CORE-Bench Hard, one model (Opus 4.5), CORE-Agent vs Claude Code | HAL leaderboard update |
| Harness share of the score | **30–50%** | 36 pairs of "purpose-built scaffold vs generic agent"; 34/36 favour the specialist. Both on-diagonal points are the converged Online-Mind2Web | HAL (GAIA / SWE-bench Mini / τ-bench Airline / CORE-Bench Hard / ScienceAgentBench) |
```

Read the middle column against the right one, because that pairing is the whole discipline of this chapter. A pair was kept only when the two entries named the same model and differed in nothing else the study could see: entries that differed in reasoning effort, in how many samples were drawn, or in which skills were toggled on were dropped from the set. What is left in the gap is neither the weights nor the sampling settings. It is the framework and the way it is wired: the harness. The claim is load-bearing only in that form — it says nothing about a general "harness effect", it says that in this pair set, where the model was matched, the score still moved by these amounts.

It also says what kind of evidence this is: published entries, not an experiment. Nobody randomised the harness or pre-registered the pairs. A drift that size is enough to show the object is a pair; it is not a causal decomposition, and it cannot say which of the eight parts produced a given gap.

**Named failure mode — the drift as a universal constant.** Symptom: "the harness is worth about fifteen points" appears in a slide or a proposal with no benchmark, no pair count and no date, and someone proposes adding it to their own score. The fix is to quote the magnitude with its scope in the same sentence — these pairs, those nine benchmarks, that study — and to use it as evidence that harness variation is large, never as a correction to apply.

### Point 3 · The extreme single case: one model, two scaffolds

At the far end of that distribution sits a pair worth staring at. One model, Opus 4.5; one benchmark family, CORE-Bench Hard; two harnesses, CORE-Agent and Claude Code. Under one the model scored {{num:ev_extreme_low}}. Under the other it scored {{num:ev_extreme_high}}. The weights were the same in both entries; the number nearly doubled.

What the case is: an existence proof. It shows the top of the drift distribution is not a rounding difference — a change of scaffold can take a score from just under half to just over three quarters on a task family where the model is identical. It is the pair that closes the question "does the harness matter at all", and it closes it against anyone who was treating the harness as a footnote.

What it is not: a typical magnitude, and not an explanation. The median is the typical magnitude, and this case is one pair above it. And nothing in the pair says which of the eight parts moved the score. The table in Point 1 can nominate suspects — a tool surface whose error text the model can use, a loop that lets a failed step be retried, a verification pass before submit — but a nomination is not a measurement; isolating a part needs an ablation in the sense of chapter 9. One thing the pair settles in advance: a system prompt, a tool description and a retry policy are harness parts, so a pair labelled "same model" is a harness comparison by construction.

**Named failure mode — the extreme as the average.** Symptom: the {{num:ev_extreme_low}} against {{num:ev_extreme_high}} pair is quoted as "the harness nearly doubles the score", and then used as an expectation for someone else's result. The fix is to quote it as the far end of a distribution whose middle is around fifteen points: evidence that a swap can double a score on one task family, not an expectation for any other.

### Point 4 · How much of the score the harness owns

The study asked the complementary question. Instead of pairing one model across two harnesses, it paired one benchmark across two kinds of harness: a scaffold built for that benchmark against a generic agent driven at the same task. On those pairs the harness's share of the score was {{num:ev_share_range}}, and the purpose-built side won {{num:ev_specialist}} of them.

| What was compared | Pairs | Result | Benchmarks |
| --- | --- | --- | --- |
| Purpose-built scaffold against a generic agent | the paired set | the specialist takes {{num:ev_specialist}} | GAIA, SWE-bench Mini, τ-bench Airline, CORE-Bench Hard, ScienceAgentBench |
| Share of the score the harness holds | the same pairs | {{num:ev_share_range}} | the same |
| Pairs that did not favour the specialist | the remainder | on the diagonal — no difference — both the converged Online-Mind2Web | Online-Mind2Web |

Two readings pull in opposite directions. On the one hand, a specialist scaffold usually beats a generic agent, across the five benchmarks in scope: if you care about a task family, the scaffold built for it is the safer bet. On the other, the pairs that did not go the specialist's way did not go the other way either — they sat on the diagonal, both on the converged Online-Mind2Web, where the two harnesses scored the same. Three rows with a scope each, not a slogan.

The share needs the same care as the drift. A "share of the score" is not a variance component: chapter 7 decomposed variance into model, harness, task and repetition and asked which term the fluctuation sits in. This number was not produced that way. It is the study's estimate, over these pairs, of how much of the score the harness accounts for. So when you quote it, name what it is a share of: that comparison set, on those benchmarks, against a generic baseline. Where the source does not define what was decomposed, the honest reading is that a substantial fraction of a leaderboard number can move with the scaffold.

**Named failure mode — a share with no denominator.** Symptom: "the harness is thirty to fifty percent of the score" is quoted as if a score could be corrected by that fraction, and nobody can say what the share is a share of. The fix is to require the denominator before repeating it: which pairs, which benchmarks, compared against what — and to say "in that comparison set" when the share comes from someone else's.

### Point 5 · The mechanism: failures handed back in a usable form

If the model does the thinking, why does the program around it move the score so much? A matched-trajectory analysis (Li, Zhou and Teng, 2026)[^finding-the-right-fit] examined the same models inside several harnesses and reports a narrow mechanism: models initiate almost all repairs themselves. The model notices that the command failed and proposes the next attempt without being told to. What separates harnesses is whether they hand the failure back in a form the model can use.

That sounds small until you write down what "a form it can use" contains. The exit code, the file and line, the failing assertion, the stderr the tool actually printed, the state the sandbox is left in, and a way to try again — all of these are inputs to the model's next step. A harness that turns a stack trace into the word "error", drops the failing test name, or refuses a retry has not changed the model; it has changed the evidence the model reasons from. And a harness that does the opposite improves what looks like "model capability" while leaving the weights exactly as they were. Two consequences follow. The analysis points at parts three and five of the Point 1 table — the tool surface and the error path — with part six, verification, the same loop pointed at the model's own answer. And the effect is an interaction, not a constant: the same analysis reports that lean scaffolds suit strong models while guided scaffolds suit models that often emit malformed tool calls. A harness that helps one model can cost another, which is the subject of chapter 15.

This is also why the drift of Point 2 should not be read as a universal offset. A harness is a function from the model's failures to the model's next input; how much that is worth depends on which model sits at the end of it.

**Named failure mode — blaming the model for a repair it never saw.** Symptom: the same step fails three times in a row, the trace shows a one-line stderr and no retry in between, and the write-up records the task as beyond the model. The fix is to read the failure as the model received it: if the harness dropped the location, the failing assertion or the retry, you measured your feedback path; hand the failure back in a usable form and re-run before you attribute anything to the model.

### Point 6 · The counter-example, and the sentence you may not write

Two counter-examples keep this chapter from turning into a motto.

The first is in its own table. The specialist does not always win: in the extreme pair of Point 3 the generic agent, Claude Code, beat the purpose-built scaffold on the same model. "A purpose-built scaffold beats a generic agent" is a base rate — {{num:ev_specialist}} in the study — not a law. A reader who had taken the base rate as advice would have predicted that pair backwards.

The second keeps the thesis honest from the other side. If the harness were everything, the model would carry no signal, and the study would not need to match models to form its pairs. It matched them precisely because the weights still set where the scaffold starts. A share of {{num:ev_share_range}} is a share: the rest is the model, the task family and the budget, each of which the preface asks you to name. So the claim of this chapter is not that the harness matters more than the model. It is that the score is a property of the pair, and that the pair is the smallest object that can be measured.

Which leaves the practical question: what may you still say about a row? You may say "under CORE-Agent, on CORE-Bench Hard, at this budget, this model scored {{num:ev_extreme_low}}; under Claude Code it scored {{num:ev_extreme_high}}" — a statement about configurations, which is what was measured. You may not say "this is a {{num:ev_extreme_high}} model", because no harness produced that object. When you have to talk about a model alone, the sentence has to be scoped to the harness that produced the number, and the budget is part of that scope: a scaffold that is given more wall-clock time is a different configuration, not a better one.

**Named failure mode — reading a single leaderboard row as model capability.** Symptom: one harness's score is quoted as an attribute of the model — "this model is at {{num:ev_extreme_high}} on CORE-Bench Hard" — the harness name is missing, and the sentence then survives into a slide and a comparison against a different harness. The fix is to name the triple the number was measured under — model, task family, budget — and the harness that produced it, or to scope the claim to the harness you read it from.

## Self-check

1. A colleague says "model A beat model B by twelve points on the leaderboard". Name what you have to find out before you can repeat that sentence, and which of it the eight-part table in Point 1 covers.
2. The median drift is {{num:ev_drift_median}} and the largest pair is {{num:ev_drift_max}}. Explain why the second number supports the thesis and is still not an estimate of what will happen in your harness.
3. A run fails the same step three times and the trace shows a bare "error". Before you write that the model could not solve the task, what do you look at, and why?

## How this chapter connects

Chapter 12 turns the object into an experiment design: a score belongs to a configuration, and a configuration is what you write down before the run — model, harness, task family, budget. Chapter 15 takes the interaction further and shows a ranking reversing when the harness changes, which is what "fit, not ability" means. The same question one level out — what a published table licenses you to say when you did not run it — belongs to chapter 30.

[^synopticon-harness]: Synopticon Research (2026, May 11). The Harness Moves the Score. <https://synopticonresearch.com/articles/harness-effect/>
[^ai-agents-that-matter]: Kapoor, S., Stroebl, B., Siegel, Z. S., et al. (2024). AI Agents That Matter. arXiv:2407.01502. <https://arxiv.org/abs/2407.01502>
[^finding-the-right-fit]: Li, Y., Zhou, Y., & Teng, Y. L. (2026). Finding the Right Fit: Model-Harness Interactions across Agent Tasks. arXiv:2610.00917. <https://arxiv.org/abs/2610.00917>

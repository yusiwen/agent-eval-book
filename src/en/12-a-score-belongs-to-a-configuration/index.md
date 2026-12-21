<!-- status: done -->
<!-- evidence: R -->
<!-- lab: none -->

# Chapter 12 — A Score Belongs to a Configuration

> **Thesis**: A score is a function of four inputs, `score = f(Model, Harness, Task, Environment)`, and the formula is refutable: produce one model whose score is constant across every harness and this chapter is wrong. On one model pair and one benchmark the same comparison reads {{num:ev_rank_up}} under one harness and {{num:ev_rank_down}} under another, so the sign of the difference belongs to the pair, not to either model.
>
> **Deliverable**: the four-input reading of any leaderboard row, the experiment size that makes a model claim falsifiable, and the scope sentence you will write beside every literature magnitude you quote.

## What this chapter is about

A leaderboard row says: model X, 68%. Three words and a number, and nearly every reader finishes the sentence the same way — X is that good. The row contains a model's name, so the score looks like a property of the model. This chapter is about the rest of what was in the row: the scaffold that drove the model, the tasks it was given, and the environment it ran in. None of those words are in the sentence, and chapter 7 already measured which axis carries the spread: the harness at {{num:var_harness_share}}, the task at {{num:var_task_share}}, with the model a rounding error at {{num:var_model_share}}.

The way out is to stop reading a score as a property and start reading it as an output. Write the sentence as a function. A score is what a configuration returns; the configuration is four inputs; nothing in the score is attributed to a variable until the other three are held fixed and printed beside it. That sentence is short enough to fit in a report row, and it is also a scientific claim, because a claim about four inputs can be checked by varying them.

This chapter does three things with the claim. It writes the four inputs down and says what each one changes. It describes the experiment that is large enough to make a statement about a model falsifiable — not a row, a matrix — and it reads the published results of one such matrix. Then it takes the sharpest consequence, a ranking that reverses when the harness changes, and follows it to the vendor's-own-harness expectation, to cost, and to the sentence a reader is entitled to write about a number taken from someone else's leaderboard.

- [ ] A score is a function of four inputs
- [ ] The experiment that makes a model claim falsifiable
- [ ] The reversal: one pair, two harnesses, two signs
- [ ] A vendor's own harness is not reliably best
- [ ] Cost does not track score
- [ ] Read the single point as a configuration

### Point 1 · A score is a function of four inputs

Write the function out and name each slot. `score = f(Model, Harness, Task, Environment)` is the book's thesis in one line, and the four inputs partition everything that reached the agent before the grader ran. Model is the weights and the policy that picks the next token. Harness is the scaffold around it: the tool loop, the prompt template, the context handling, the path by which a failure comes back to be repaired. Task is the item, its prompt and its grader. Environment is the budget and the room: wall-clock, step and token caps, container image, tool versions, network.

| Input | What it is in the equation | What changes when you change it |
|---|---|---|
| Model | the weights and the sampling policy | which proposals get made, and which of them are repairs worth keeping |
| Harness | the scaffold, loop, template and repair path | whether a failure returns as usable feedback, and how many chances a task gets |
| Task | the item, its prompt and its grader | how hard the counted unit is, and what the unit is |
| Environment | caps on wall-clock, steps and tokens; container; tool versions | how much of the model's ability the score is allowed to see |

{{figure:8}}

Figure 8 draws the formula as four inputs feeding one score. Read the table as a list of things that can move a score without anyone changing the model. That is the whole claim, and it is why the formula is testable: each row predicts a direction of effect, and a run that varies one row while holding the other three is a test of it. The claim is falsified — not weakened, falsified — by a model whose score is identical under every harness, on every task, in every environment. Nobody has produced that model; the evidence in this chapter is what happened when people looked. Chapter 11 built the same point from the anatomy of an agent; this chapter makes it an equation and asks what an experiment has to contain before the equation can fail.

A corollary catches most real reports. If the four inputs are all free to vary, then a score is a property of a four-tuple, and any comparison that changes two inputs at once measures the pair, not either variable. That is not a nicety of wording; it drives the design in Point 2 and the reversal in Point 3.

**Named failure mode — quoting a model score with no harness in the same clause.** Symptom: a report row reads `model X — 68%`, the configuration column is a different page or a footnote, and a reader who copies the number into a comparison has silently promoted a four-tuple to a model. The fix is mechanical and costs one clause: the number is quoted with the configuration that produced it — model, harness version, task set and budget — or it is not quoted at all. A scoreboard that cannot print the configuration beside the score is reporting an advertisement.

### Point 2 · The experiment that makes a model claim falsifiable

A model claim needs a matrix. Hold the tasks and the environment fixed, vary the harness and the model together, and you get a grid whose rows are harnesses and whose columns are models; a model's column can then be compared inside each row, and the comparison can disagree across rows, which is exactly the event the formula predicts and a one-harness design cannot see. The published instance this chapter quotes is Li et al. (2026)[^finding-the-right-fit], *Finding the Right Fit* (arXiv:2610.00917), and it is worth reading the three rows of its summary the way a table of claims should be read — each magnitude with its scope.

```
| Finding | Magnitude | Scope | Source |
| --- | --- | --- | --- |
| Model ranking **reverses** across harnesses | +7.94pp / −30.16pp | Terminal-Bench 4, one model pair, OpenHands vs PI | *Finding the Right Fit: Model–Harness Interactions*, arXiv 2610.00917 |
| Experiment size | 66 configurations = 4 harnesses (OpenHands / DeepSeek Harness / PI / openJiuwen) × 5 models, plus 2 native pairings; 6,204 scored trajectories | 3 benchmarks (TUA-Bench / ALE-CLI / Terminal-Bench 4) | as above |
| A vendor's own harness is not reliably best | Counter-examples of 1.14–7.94pp; Codex never gave its own model its highest score | as above | as above |
```

Do the arithmetic, because it is the part a reader can check. Four harnesses times five models is twenty pairings, and the two native pairings bring the count to twenty-two; carried over three benchmarks that is {{num:ev_configs}} configurations, which is the number the paper reports. The {{num:ev_trajectories}} scored trajectories divide evenly across them — ninety-four attempts per configuration on average, every one of which is a graded record rather than a summary line. That division is not incidental. It is the difference between an experiment and a demonstration: each cell of the grid has enough attempts behind it to be a cell and not a rumour, and the grid is wide enough that a single row of it would have been misleading.

What makes this falsifiable is that the grid can produce an answer the model-only reading forbids. If a score belonged to a model, then the ordering of the columns would be the same in every row, up to sampling noise; the study's job was to find out how often it is not. Three benchmarks, {{num:ev_configs}} configurations and {{num:ev_trajectories}} trajectories are not a large sample by the standards of a leaderboard; they are the smallest thing that lets a ranking be wrong.

**Named failure mode — one harness per model.** Symptom: the comparison table has a row per model and each model was run in the harness its own vendor ships, so the harness varies whenever the model does; the winner is then the winner of a mix of two effects and neither can be isolated afterwards. The fix is to run every model in every harness you intend to compare — the grid of this point — and to treat the native pairing as one column of the grid rather than as the protocol. Chapter 22 makes the same requirement for the result: it is a matrix of settings, not a point.

### Point 3 · The reversal: one pair, two harnesses, two signs

Here is the consequence in one number pair. Take two models, one benchmark, one task set, one grader version, and run the pair under two harnesses. On Terminal-Bench 4, in one harness the difference reads {{num:ev_rank_up}} and in the other it reads {{num:ev_rank_down}} (the pair is OpenHands vs PI). The sign flips; the gap moves from eight points in one direction to thirty in the other. Same models, same tasks, same environment caps; only the scaffold differs, and the scaffold decides which model is ahead and by how much.

The second reading is the one that matters for the thesis. In one row, model A is ahead by a comfortable margin and B is badly behind; in the other row the ordering has flipped and B is ahead by a wider margin still. A reader who saw only the second row would name B the winner; a reader who saw only the first would name A — two reports of one pair, disagreeing. Both would be quoting a real measurement of the same pair. When a comparison reverses its sign across the axis you did not think you were varying, the sign is not a property of either model; it is a property of the pair. Chapter 15 takes the mechanism — evaluation is fit, not ability — and asks what a harness is fitted to.

This is also the answer to a familiar complaint that two labs disagree about two models. They are not necessarily measuring badly, and no error analysis of their intervals will reconcile them. They ran different harnesses. The right report is not a single sign but a per-harness sign and its range, printed with the harness names; a number averaged over harnesses is an average over configurations that may not exist.

**Named failure mode — averaging a reversal into a tie.** Symptom: two reports disagree on the direction, a summary says the comparison is inconclusive or averages the two effects, and the averaged figure sits beside a claim about model quality. The fix is to refuse the average. Report the sign in each harness, name the harness, and let the disagreement stand — a sign that flips is a finding about the harness axis, not an error to be smoothed.

### Point 4 · A vendor's own harness is not reliably best

The expectation that needs testing next is the one with the most institutional weight behind it: a vendor builds the model and the harness together, so the vendor's harness should be the fair test of its own model, maybe even the best one. On this grid the expectation fails in both directions. The counter-examples run from {{num:ev_vendor_counter}}, and Codex never gave its own model its highest score, which is the sharper of the two facts: a native pairing is not merely beaten elsewhere, it fails to reach the top for its own model at all.

Why would that happen? Because the native pairing is still a pairing. A harness is tuned at some point in time against some version of a model and some family of tasks; the tuning does not survive contact with other models and other tasks. The failure is informative in the other direction too: if a vendor's own harness is not reliably the best, then "which harness is fair" has no institutional answer and only an empirical one. The best harness for a given model is a measurement you have to take, not a provenance you can look up.

**Named failure mode — assuming the vendor's harness is the neutral choice.** Symptom: the protocol section justifies a single harness by saying it is the vendor's own, and the columns of the table are read as a ranking of models on that basis alone. The fix is to treat the native pairing as one cell of the matrix and to report what it scored against the others; if it is the best you will have measured that, and if it is not the counter-example is the result.

### Point 5 · Cost does not track score

The last expectation to check is cost. The intuition is that the expensive configuration is the thorough one — it runs more steps, spends more tokens, calls more tools — and therefore that spending is evidence of capability. The same grid reports the opposite direction: the same model scored higher under a lean harness at under a quarter of the cost. Cheap was better, for that model, on those tasks; chapter 17 takes up cost properly, as part of the score and a Pareto front rather than a footnote.

The mechanism is worth having in your head, because it makes the finding less surprising than it looks. In matched trajectories the models initiated almost all the repairs themselves, and what differed between harnesses was whether a failure was handed back in a usable form. A lean scaffold suits a model that reads an error and fixes it; a guided one helps a model that often emits malformed tool calls. Neither harness is better in the abstract, and the expensive one is not doing more work — it is doing more handing-back. Cost is then a property of the configuration, not a proxy for ability, and it moves in the opposite direction often enough to change a decision.

**Named failure mode — reading cost as a proxy for quality.** Symptom: a comparison omits the cost column because "they ran under the same budget", or an expensive configuration is assumed to be the careful one and a cheap one the sloppy one. The fix is to print score and cost in the same row for the same configuration, and to refuse any argument that ranks configurations by what they spent.

### Point 6 · Read the single point as a configuration

The counter-example this chapter is built around is the single-point leaderboard cell read as "model A beats model B". It is wrong in a way that has nothing to do with statistics: the cell is a value of `f` at one point in a four-dimensional space, and a comparison between two such values at two different points does not evaluate the model term. The falsifiable reading is the formula itself — for each cell, ask which of the four inputs differed between the two numbers, and if more than one did, do not call the difference a model.

That gives a procedure short enough to run on someone else's table. Name the four inputs for both cells. Check whether the harness is the same, and if it is not, quote the sign per harness and stop there. Check whether the environment caps — wall-clock, steps, tokens — are the same, because a budget change alone closes gaps of tens of points. Print cost beside score. And write the scope sentence: these magnitudes are for those benchmarks, those harness and model versions, and those budgets; they show that the formula is necessary, they are not a baseline for the reader's system, and their job ends where your own matrix begins.

**Named failure mode — reading a leaderboard row as a property of a model.** Symptom: a number is quoted as "model A is better than model B" with no harness, budget or task list in the sentence, and the uncertainty discussion then works on an interval that cannot contain the harness effect at all. The fix is the formula: the sentence names the configuration, and the claim about the model is the claim you have measured across at least two harnesses, or it is deferred.

## Self-check

1. Write the thesis as a function. What observation would falsify it, and why is that observation hard to produce by accident?
2. Four harnesses and five models, plus two native pairings, on three benchmarks: how many configurations does that grid hold, and what does one row of it fail to show?
3. A report says model A beats model B by seven points. What do you ask about the harness, the environment caps, and the cost before repeating the claim?

## How this chapter connects

Chapter 15 takes the reversal and asks what it is a fit between: the harness is fitted to a model and a task family, which is why the same pair changes sign across scaffolds. Chapter 13 starts on the other end of the same configuration — one attempt, recorded in a vocabulary that keeps model, harness, task and environment apart.

[^finding-the-right-fit]: Li, Y., Zhou, Y., & Teng, Y. L. (2026). Finding the Right Fit: Model-Harness Interactions across Agent Tasks. arXiv:2610.00917. <https://arxiv.org/abs/2610.00917>

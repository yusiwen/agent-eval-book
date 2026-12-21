<!-- status: done -->
<!-- evidence: R -->
<!-- lab: none -->

# Chapter 15 — Why Rankings Reverse: Evaluation Is Fit, Not Ability

> **Thesis**: "Model A beats model B" is missing the condition that makes it true: the same pair can lead by {{num:ev_rank_up}} under one harness and trail by {{num:ev_rank_down}} under another. The ordering belongs to the pair, not to either model alone; evaluating a harness is evaluating fit, and any "this harness scores X" claim must carry the triple — model, task family, budget.
>
> **Deliverable**: A three-column sorting table for capability, ranking and fit claims, and a reporting habit: for every score or ordering, name the pair and the triple, or report the interaction instead of a ranking.

## What this chapter is about

Two leaderboards disagree about which model is better. One puts model A ahead; the other puts model B ahead. Neither table is lying and neither is broken. On the first benchmark family, in the first harness, with the first budget, A did better; on the other, B did. The disagreement is not a scandal to be resolved by finding the "real" ranking. It is a measurement result, and reading it correctly means giving up the idea that a ranking of models is a property of models alone.

That sentence is easy to agree with in the abstract and hard to use in practice, because rankings arrive stripped of their conditions: "A beats B"; "this harness scores X". The conditions that produced the number sit in an appendix or nowhere. This chapter is about closing that gap.

The working example is a published study of model–harness interactions: Li et al. (2026)[^finding-the-right-fit], *Finding the Right Fit* (arXiv:2610.00917), which ran a matrix of harnesses and models across three task benchmarks and measured what happened to the ordering when the harness changed. A second source, Synopticon Research's 2026 review *The Harness Moves the Score*[^synopticon-harness], documents the same phenomenon in same-model harness pairs collected from public leaderboards. Neither source is about this book's companion project; both are statements about the benchmarks they examined, which is the first thing to keep attached to every number below.

- [ ] Three claims, not one
- [ ] The reversal: one pair, two signs
- [ ] The mechanism of fit
- [ ] It is not a vendor's marketing effect
- [ ] Seeing the interaction takes a matrix
- [ ] The counter-example: a ranking without its triple

### Point 1 · Three claims, not one

English uses one sentence shape for three different claims. "The model can do this" is a capability claim: a statement about what the model is able to accomplish. "Model A beats model B" is a ranking claim: a comparison between two models. "This pair works well here" is a fit claim: a statement about a particular model inside a particular harness, on a particular kind of task, under a particular budget. They feel like one sentence because the same numeric difference can be evidence for any of them if you do not look at what varies.

| Claim | What would falsify it | What evidence supports it |
|---|---|---|
| **Capability**: "the model can do this" | a clean failure on that kind of task with a harness known to be adequate — usable tools, enough budget, feedback the model can act on | success across unrelated harnesses and a direct-prompting control, so the ability is not riding on one scaffold |
| **Ranking**: "A beats B" | the order reversing under another harness or another task family, or a paired interval that includes zero | a paired comparison on a fixed corpus, with the harness, task family and budget stated, and an uncertainty interval |
| **Fit**: "this pair works well here" | swapping either member of the pair — another model in the same harness, or the same model in another harness — and the advantage disappearing | the interaction measured in a harness-by-model matrix: the same pair scored in more than one harness on the same task family |

The rows are not three strengths of the same statement. They have different subjects. A capability claim is about a model under a range of conditions; a ranking claim is about two models in a condition; a fit claim is about the condition itself. When a report gives you one number and no conditions, the report has not made the capability claim it sounds like it made. It has made a fit measurement, and you are supplying the rest from imagination.

This is why the book keeps asking for the triple. A harness score is not a property of the harness the way mass is a property of a stone; it is the result of a model, on a task family, under a budget. Shorten it to "this harness scores X" and the sentence loses all three. Chapter 12 makes the ownership point formally: a score belongs to a configuration. This chapter draws the consequence: a ranking belongs to a configuration too, and the configuration changes the ordering.

The point is not that one benchmark is wrong; the thing called "the model's score" was never the model's alone.

**Named failure mode — reading a fit measurement as a capability claim.** Symptom: a single-harness result is quoted as "this model can do X" or "this model cannot do Y", with no second harness in sight and no mention of the budget. The fix is to ask which pair produced the number and which triple it belongs to. If the sentence is meant to be about capability, the evidence has to survive a change of harness or isolate the model by design; one harness cannot tell you that.

### Point 2 · The reversal: one pair, two signs

The sharpest evidence that a ranking is not a capability ranking is not a smaller gap. It is a change of sign. In the comparison reported by Li et al. (2026) on Terminal-Bench 4, one model pair was measured under two harnesses, OpenHands and PI. In one harness the pair read {{num:ev_rank_up}}: the first model led by that much. In the other harness the same pair read {{num:ev_rank_down}}: the first model trailed by that much. Same benchmark, same pair of models, same task family; only the harness changed.

The sign belongs to the pair. There is no fact of the matter about whether the first model is "better than" the second in the abstract; there is a fact about the two of them inside OpenHands or inside PI on this benchmark. Change the harness and the fact changes sign. That is not noise around a true ordering. Noise would make the margin wobble while keeping its direction; a sign change says the ordering itself was a property of the condition. Figure 10 shows the same pair under the two harnesses: the sign flips while the benchmark and the task family stay fixed.

{{figure:10}}

| Reading of the same model pair | Value |
|---|---|
| Under one harness | {{num:ev_rank_up}} |
| Under the other harness | {{num:ev_rank_down}} |

Two habits hide this. Averaging the two readings yields a number that describes neither harness and never occurred in a run; with opposite signs, the mean is an artefact of which harnesses you included. Treating the lower reading as the anomaly and the higher one as the truth is the second habit. Both are measurements of the pair; their difference is the finding.

The reversal does not say the two models are equal, and it does not say harness choice makes model choice irrelevant. A model still has to be able to do the task. It says that on this task family, at this budget, the ordering of two models is not stable across harnesses, so "A beats B" is incomplete. The missing part is not a caveat; it is the condition that determines the sign.

**Named failure mode — averaging a sign flip into a ranking.** Symptom: two harness results disagree in direction, and the analyst reports their mean, or calls the lower reading an outlier, so a single ranking survives. The fix is to print the result per harness and report the interaction. When the signs differ, the reversal is the result; a pooled number erases it.

### Point 3 · The mechanism of fit

A reversal needs a mechanism, or it is just unexplained variance. Li et al. examined matched trajectories and located the mechanism in error handling and self-repair. The companion's OUTLINE calls this the micro-mechanism behind its fifth harness part, error handling and self-correction; section 2 of that document states it in the block below. It is quoted in the companion's own words because the sentence is the shortest precise statement of what "fit" means:

```
> **The micro-mechanism behind #5**: models initiate almost all repairs themselves; what separates harnesses
> is **whether they hand failures back in a form the model can use**.
> Lean scaffolds suit strong models; guided scaffolds suit models that often emit malformed tool calls. That
> is what "fit" means.
```

Unpack it in the order the processes happen. The model writes a tool call or a command; something goes wrong — a malformed argument, a nonzero exit, a missing file. The model does not need the harness to think of the repair; it almost always initiates the correction itself. What it needs from the harness is the failure in a form it can use: which argument was rejected, what the allowed form is, what the command printed, what state the world is in. A harness that returns a raw traceback, an empty error, or a validation message with the offending field removed has not made the model less capable. It has handed the model a failure it cannot turn into the next action; a structured rejection naming the field is a repair instruction.

That is why the best scaffold is not one thing. A strong model can read a plain error and change its plan; a lean scaffold suits it because every extra rule is overhead it does not need. A model that often emits malformed tool calls needs a guided scaffold — schema validation, retry policy, structured corrections — because the form of the failure is what keeps it inside the tool surface. The same harness can therefore be excellent for one model and poor for another. Fit is the match between what the model tends to get wrong and what the harness's feedback form is good at returning.

This also makes the intuition that "the harness helps the model" too simple. The harness is not a teacher that adds ability; it is an environment that decides how much of the next action is informed by the consequences of the last one. Two harnesses can run the same model on the same task with the same budget and differ in whether a failed attempt becomes a repair or a loop.

**Named failure mode — diagnosing the model when the harness swallowed the signal.** Symptom: a trajectory shows a failed call, the agent repeats the same call, and the report classes it as "the model cannot recover" or "the model cannot use the tool", while the message returned to the model was empty, truncated, or named no actionable field. The fix is to read the feedback the model actually received before blaming the model, then test the failure under a harness that returns the error in usable form. If the same model recovers there, the failure belonged to the pair, not to the model alone.

### Point 4 · It is not a vendor's marketing effect

The obvious objection is that "harness matters" is a story vendors tell about their own scaffolds, and that a vendor's harness wins for its own model because it was tuned on it. If that were all, the reversal would be a home-advantage effect, and a buyer could simply pick the native harness and ignore the rest. The evidence from the same study cuts against that story in two places.

| Suspicion | What the evidence shows |
|---|---|
| A vendor's own harness should win for its own model | Not reliably. Across the study there were counter-examples spanning {{num:ev_vendor_counter}} where a model's own vendor harness was not the best; Codex never gave its own model its highest score; and for most of the models tested, the best harness changed with the benchmark. |
| A better score is bought with more compute or more scaffold | Cost does not track score. The same model scored higher under a lean harness at under a quarter of the cost. |

The first row is the direct test of home advantage. If a native harness were reliably the best place for its own model, the counter-examples would be absent and the best harness would stay put. Neither holds. The fact that the best harness changes with the benchmark also means the interaction is not just model-versus-harness; it is model-versus-harness-versus-task-family. A vendor's harness can be the right fit on one task family and the wrong fit on another.

The second row removes the escape hatch that more guidance must be better. If the guided, heavier scaffolds always scored higher, fit would reduce to "buy the most elaborate harness". They do not: a lean scaffold let the same model score higher at under a quarter of the cost, which is what the mechanism in Point 3 predicts for a model that does not need the guidance. Cost is therefore not a tie-breaker applied after the ranking; it is part of the configuration in which the score was earned.

**Named failure mode — explaining the interaction away as home advantage.** Symptom: when a third-party harness beats a vendor's own, the result is doubted or explained as a benchmark artefact; when the native harness loses, it is called an anomaly; and the native harness is chosen by default because it "ought" to favour its model. The fix is to run the alternatives and report them, and to check both claims above: whether the vendor's harness actually won, and whether a leaner harness won more cheaply. A home-advantage story that has never been measured is an assumption, not an explanation.

### Point 5 · Seeing the interaction takes a matrix

None of Points 1 to 4 can be seen from a single row. A table with one harness and two models gives you a ranking and cannot tell you whether the ranking would survive a harness change, because the harness never varies. A table with one model and two harnesses gives you a fit difference and cannot separate the model from the scaffold. To see an interaction you need both factors varying at once: at least two models crossed with at least two harnesses, on the same task family, under the same budget.

The size of the study that made the interaction visible is the argument for why this is not a small ask. Li et al. (2026) report {{num:ev_configs}} configurations — a grid of four harnesses and five models plus two native pairings, repeated across three benchmarks — measured across TUA-Bench, ALE-CLI and Terminal-Bench 4, with {{num:ev_trajectories}} scored trajectories behind the result. The unit of evidence is the configuration, not the model; the matrix is what makes the interaction term exist at all. Chapter 22 turns this into a design rule: a matrix, not a point, with enough harnesses and models to show whether the ordering changes.

The scope sentence belongs here. Every magnitude in this chapter is about the benchmarks and harnesses that were run — the three named above and the leaderboard pairs behind the Synopticon review. It is not a statement about the reader's system, and not a baseline for the reader's own harness. The design lesson travels: a claim about a model's ability must show that the result is not a fit result, and one harness cannot show that. Chapter 26 takes up how far a result measured on one set of task families can travel.

**Named failure mode — the confounded one-harness leaderboard.** Symptom: a table ranks several models, each measured in one harness, or all measured in a single harness, and the differences are called model differences; no cell has both a model and a harness crossed with another. The fix is to run a matrix before attributing a delta to the model: at least two harnesses per model, on the same tasks and budget, and report whether the ordering changes. Until then, the table supports a fit statement about those pairs, not a model ranking.

### Point 6 · The counter-example: a ranking without its triple

Here is the failure in the form it usually arrives in. A team builds a slide from one harness's results (a composite of the leaderboard pairs the two sources report). The slide says: **"Model A beats model B."** There is a number under it — perhaps {{num:ev_rank_up}} from a result like the one in Point 2 — and no harness is named. No task family, no budget. The slide is read the way slides are read: A is the stronger model, so choose A, or write A first in the ranking.

The counter-example is the same pair in the other harness: on Terminal-Bench 4, the other of the two harnesses reads {{num:ev_rank_down}}. The number on the slide was real; the sentence was not supported by it. Dropping the condition did not make the claim more general; it made it false for the harness the team was about to use.

The failure mode is named for the missing triple rather than for a missing number: the number was there. What was missing was the context that gives it meaning — the model, the task family, the budget, and, for a ranking, the harness in which the ordering was observed. A ranking is a comparison inside a condition. Change the condition and it can reverse; that is not an exception to the ranking, it is what a ranking was all along.

**Named failure mode — transferring a ranking without its triple.** Symptom: a slide says "model A beats model B" and no harness is named, nor the task family nor the budget; the sentence is then used to choose a model for a different harness or to order models in general. The fix has two forms. If you have one harness, report the pair and the triple: in this harness, on this task family, under this budget, model A beat model B by this margin. If you have more than one harness, report the interaction instead of the ranking: the ordering between these models changes across these harnesses, and here is the change. Either sentence is honest; the bare ranking is not.

## Self-check

1. A report says "model A beat model B by {{num:ev_rank_up}}." Name two conditions that must be added before you can treat that as a capability claim.
2. Why would a vendor's own harness not automatically win for its own model? Name two checks the evidence in Point 4 runs against that expectation.
3. What is the difference between reporting a ranking and reporting the interaction? What must a matrix contain for the interaction to be visible?

## How this chapter connects

Chapter 11 gave the object: an agent is a model plus a harness. Chapter 12 gave the ownership rule: a score belongs to a configuration. This chapter draws the consequence for every ranking you will read: the ordering belongs to the pair, and the claim must carry its triple. Chapter 22 turns that into a design — the harness-by-model matrix that lets the interaction appear — and chapter 26 takes up how far a result measured on these benchmarks can travel before it becomes a claim about another system.

[^finding-the-right-fit]: Li, Y., Zhou, Y., & Teng, Y. L. (2026). Finding the Right Fit: Model-Harness Interactions across Agent Tasks. arXiv:2610.00917. <https://arxiv.org/abs/2610.00917>
[^synopticon-harness]: Synopticon Research (2026, May 11). The Harness Moves the Score. <https://synopticonresearch.com/articles/harness-effect/>

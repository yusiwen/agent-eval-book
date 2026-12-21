<!-- status: done -->
<!-- evidence: R -->
<!-- lab: labs/07-variance-decomposition/lab7_variance.py -->

# Chapter 7 — Variance Decomposition: Whose Fluctuation Is in the Score

> **Thesis**: A score's spread has several owners — model, harness, task, interaction and residual — and what a reliability figure reports is a ratio of those components, not a property of the benchmark. On a balanced table of three harnesses, two models and four tasks the harness carries {{num:var_harness_share}} of the variance and the model {{num:var_model_share}}; across 22 published benchmarks the reliability of "this deployed system ranks higher" is {{num:ev_erho_system}} while "this model is stronger" is {{num:ev_erho_model}}. When the fluctuation sits on the scaffold axis, running more tasks of the same kind can raise the model ranking's reliability by at most {{num:ev_more_tasks_cap}}.
>
> **Deliverable**: one runnable decomposition, `python3 -m booklab.variance`, the expected-mean-square arithmetic to redo it by hand on eight cells, and the diagnostic that says which axis the next run should buy.

## What this chapter is about

You have a number and a feeling about its spread. One arm solved ten of twelve tasks, another solved eleven. Ask where the spread came from and someone will say "noise". That word is not wrong so much as useless: it names no mechanism, predicts nothing about what would narrow it, and quietly assumes the wobble is one undifferentiated quantity.

It is not. The wobble was put there by several things at once — the model, the harness wrapped around it, the tasks the corpus happens to contain, the pairing of a particular harness with a particular model, and whatever is left over. Chapter 5 split a score's variance into a between-task part and a within-task part and read reliability off the ratio between them; chapter 6 asked whether the thing you named is the thing the score tracks. This chapter adds the remaining owners to that split, and asks whose fluctuation each part is. That question is answerable with arithmetic, and once it is answered, a second question answers itself: what would a bigger run actually buy.

The consequence in advance, so you know what to look for: on the balanced table this chapter builds, the axis you are trying to measure moves the score by a few points while the axis you hold fixed moves it by tens. That is not a trick of a synthetic table — the same asymmetry is what the published decomposition reports from 22 real benchmarks. The chapter ends with the sentence that follows from it, which is the reply to every "just run more tasks": wrong axis of variance.

- [ ] The score is a sum of components
- [ ] Read the components off a balanced table
- [ ] A dependability coefficient is a ratio of components
- [ ] The decomposition on 22 benchmarks
- [ ] The cap, and the pooling that beats it
- [ ] Buy the axis the variance sits on

### Point 1 · The score is a sum of components

Write one score as a sum. A score `y` from configuration `(i, j, k)` on repetition `t` is

`y = μ + m_i + h_j + t_k + (mh)_ij + e_ijkt`

where `μ` is the grand mean over every cell, `m_i` the model effect, `h_j` the harness effect, `t_k` the task effect, `(mh)_ij` the interaction between a particular harness and a particular model, and `e` the residual: grading noise, repetition-to-repetition drift, anything the design did not name. In a balanced design — the same number of observations in every cell — those terms are orthogonal, so the variance of the score splits exactly the same way:

`Var(y) = σ²_m + σ²_h + σ²_t + σ²_mh + σ²_e`

Five components. One of them is the thing you are trying to measure. One is the scaffold you hold fixed and one is the set of tasks you happened to draw — the experiment's furniture. One, the interaction, can reverse a ranking: a harness that helps model A and hurts model B is not noise around a true difference, it is a different answer. And the residual is the only component that a second run of the same cell addresses directly.

Notice what the decomposition is *for*: it is not a report to attach to a result, it is a decision procedure. The table below is the whole of its use.

| Question you are asking | What the decomposition hands you |
|---|---|
| How much of the spread is the thing I am measuring? | the model component as a share of the total |
| If I run more tasks, how much does the ranking's reliability rise? | only the residual term divides by the number of tasks |
| Which knob should I turn next? | the largest component that is not the object of measurement |
| Why do two labs disagree about two models? | the interaction term: a ranking that depends on the harness |

**Named failure mode — treating the spread as one undifferentiated noise term.** Symptom: an interval computed over attempts is quoted as though it bounded harness variation and task variation too, and the reader is invited to read it as the uncertainty of the claim. The fix is not a bigger sample; it is to name the axis each source sits on before adding anything up. Chapter 8 does that naming properly when it resamples tasks rather than attempts.

### Point 2 · Read the components off a balanced table

The design used for the chapter's synthetic table has all five components at once: three harnesses (`h`), two models (`m`), four tasks (`t`), one score per cell — 24 cells, tasks as a blocking factor. Each component is a variance, so the question is how to get a variance out of a table of means. The answer is expected-mean-square arithmetic: every mean square in the analysis is a sum of components, so subtracting the mean square below it isolates the one you want.

| Mean square | Its expected value | Divide by, after subtraction |
|---|---|---|
| `MS_h` | `σ²_e + t·σ²_mh + m·t·σ²_h` | `m·t` |
| `MS_m` | `σ²_e + t·σ²_mh + h·t·σ²_m` | `h·t` |
| `MS_hm` | `σ²_e + t·σ²_mh` | `t` (subtract `MS_e`) |
| `MS_t` | `σ²_e + h·m·σ²_t` | `h·m` (subtract `MS_e`) |
| `MS_e` | `σ²_e` | — |

Read the table as a ladder. `MS_m` contains the residual, the interaction and the model term weighted by the number of cells behind each model mean; the interaction mean square contains only the residual and the interaction; the residual mean square contains only the residual. Walking down and subtracting gives the five estimators of the decomposition: `σ²_h = (MS_h − MS_hm)/(m·t)`, `σ²_m = (MS_m − MS_hm)/(h·t)`, `σ²_mh = (MS_hm − MS_e)/t`, `σ²_t = (MS_t − MS_e)/(h·m)`, and `σ²_e = MS_e`.

How does that read in practice? Take eight cells, one score per cell, two harnesses, two models, two tasks.

| Cell | T1 | T2 | mean |
|---|---|---|---|
| H1, M1 | 54 | 61 | 57.5 |
| H1, M2 | 55 | 62 | 58.5 |
| H2, M1 | 69 | 82 | 75.5 |
| H2, M2 | 74 | 87 | 80.5 |
| mean | 63.0 | 73.0 | **68.0** |

Harness means 58.0 and 78.0; model means 66.5 and 69.5. Sums of squares, each marginal deviation squared and multiplied by the number of cells behind it: `SS_h = 2·2·[(58−68)² + (78−68)²] = 800`; `SS_m = 2·2·[(66.5−68)² + (69.5−68)²] = 18`; `SS_t = 2·2·[(63−68)² + (73−68)²] = 200`; `SS_hm = 2·[(57.5−68)² + (58.5−68)² + (75.5−68)² + (80.5−68)²] − SS_h − SS_m = 826 − 818 = 8`; `SS_total = 1044`, so `SS_e = 1044 − 800 − 18 − 200 − 8 = 18` on three degrees of freedom. Divide by degrees of freedom to get the mean squares 800, 18, 8, 200 and 6, then walk the ladder: `σ²_h = (800 − 8)/4 = 198.0`, `σ²_m = (18 − 8)/4 = 2.5`, `σ²_mh = (8 − 6)/2 = 1.0`, `σ²_t = (200 − 6)/4 = 48.5`, `σ²_e = 6.0`. Total 256.0; shares 77.3%, 1.0%, 0.4%, 18.9% and 2.3%. Twenty minutes with a pencil, and you have the whole decomposition of a table you made up yourself. The eight cells are also a program, and it prints what the pencil produced:

```python
from booklab.variance import two_way_anova

cells = {
    ("H1", "M1", "T1"): 54, ("H1", "M1", "T2"): 61,
    ("H1", "M2", "T1"): 55, ("H1", "M2", "T2"): 62,
    ("H2", "M1", "T1"): 69, ("H2", "M1", "T2"): 82,
    ("H2", "M2", "T1"): 74, ("H2", "M2", "T2"): 87,
}
res = two_way_anova(cells)
for name in ("model", "harness", "interaction", "task", "residual"):
    print(f"{name:<12} {res[name]:8.2f}  share {100 * res[name] / res['total']:5.1f}%")
```

```
model            2.50  share   1.0%
harness        198.00  share  77.3%
interaction      1.00  share   0.4%
task            48.50  share  18.9%
residual         6.00  share   2.3%
```

The same estimator runs on the chapter's table, which is generated deterministically:

```bash
python3 -m booklab.variance
```

```
synthetic table: 3 harnesses x 2 models x 4 tasks, one score per cell
component model            2.58  share   0.7%
component harness        224.80  share  56.7%
component interaction      6.10  share   1.5%
component task           155.08  share  39.1%
component residual         7.99  share   2.0%
harness means: H1=68.8 H2=84.4 H3=99.0
model means: M1=82.4 M2=85.7
```

| Component | Variance | Share | What it says here |
|---|---|---|---|
| model | 2.58 | {{num:var_model_share}} | the object of measurement is a rounding error |
| harness | 224.80 | {{num:var_harness_share}} | the scaffold axis carries the spread |
| interaction | 6.10 | {{num:var_interaction_share}} | harness × model is small in this table |
| task | 155.08 | {{num:var_task_share}} | the second owner of the spread |
| residual | 7.99 | {{num:var_residual_share}} | what replication addresses |

The means make it concrete. The harness means run from {{num:var_h1_mean}} to {{num:var_h3_mean}}; the model means run from {{num:var_m1_mean}} to {{num:var_m2_mean}}. The harness spread is roughly nine times the model gap. A reader who has been averaging over scaffolds has been averaging over something nine times larger than the effect they came to measure — and if they only ever ran one scaffold, they have a number that would move further under a different one than under a different model.

**Named failure mode — subtracting mean squares on an unbalanced table.** Symptom: a component estimate comes back negative and is clamped to zero while the largest component silently absorbs the difference. The lab clamps with a `max(0, ...)` for exactly this reason, and that clamp is a report about the design, not a fix: with unequal cell counts the mean squares are correlated and the subtraction above no longer isolates a single component. Before trusting one subtraction, count observations per cell.

### Point 3 · A dependability coefficient is a ratio of components

The step from components to a coefficient is one division, and generalizability theory is the name for doing it systematically (Briesch et al., 2014)[^briesch2014]. The objects of measurement are what you want to compare — here, models. Every other factor that varies is a facet, and every facet contributes a variance component. A dependability coefficient, written `Eρ²`, is then a ratio:

`Eρ² = σ²_object / (σ²_object + σ²_relative error)`

The numerator is the component of the thing being compared; the denominator adds the components that can move that thing's measured position, each divided by the number of levels over which you average it. For models measured across `h` scaffolds and `t` tasks:

`Eρ² = σ²_m / (σ²_m + σ²_mh/h + σ²_e/(h·t))`

The harness main effect `σ²_h` and the task main effect `σ²_t` do not appear. They shift every model by the same amount, so they cancel in a comparison between models — which is why harness was the largest component in the last table and still does not enter this denominator. What enters is what involves the model: the interaction, divided by the number of scaffolds you spread it across, and the residual, divided by the total number of points you average over.

Plug in the components printed above.

| Design | Denominator | `Eρ²` |
|---|---|---|
| one scaffold, four tasks | 2.58 + 6.10/1 + 7.99/4 | 0.24 |
| one scaffold, sixteen tasks | 2.58 + 6.10/1 + 7.99/16 | 0.28 |
| one scaffold, infinitely many tasks | 2.58 + 6.10/1 | 0.30 |
| three scaffolds, four tasks | 2.58 + 6.10/3 + 7.99/12 | 0.49 |
| three scaffolds, infinitely many tasks | 2.58 + 6.10/3 | 0.56 |

Three observations, and the chapter needs all three. One facet can carry the uncertainty: here the scaffold–model interaction alone (6.10) is larger than the model component it is supposed to interrupt (2.58), so no number of tasks lifts the model ranking past 0.30 while the scaffold is held at one. The binding facet is not a matter of taste, it is whichever term in the denominator is largest. And the cheap check costs one division per term: write the denominator out term by term before deciding what to buy.

**Named failure mode — averaging over replications of a facet that never varied.** Symptom: a reliability figure computed from forty tasks and one scaffold is quoted as though the scaffold axis had been replicated forty times too; it rises with task count and then stops dead at a ceiling nobody wrote down. The fix is to write the denominator term by term and look at which component is divided by a number greater than one.

### Point 4 · The decomposition on 22 benchmarks

Does this arithmetic describe anything real? The most direct published answer decomposes generalizability-theory variance components across 22 agentic benchmarks — the HAL and Harbor Index leaderboards, sparse and imbalanced, so the components come out of a Bayesian variance decomposition rather than out of the hand subtraction of Point 2 (Hardy et al., 2026, arXiv:2610.00651)[^agent-evaluation-reliability]. The result is not a single reliability number, it is a table of them, one per claim.

| Claim being made | Reliability `Eρ²` | What the object of measurement is |
|---|---|---|
| "This deployed **model + scaffold system** ranks higher" | {{num:ev_erho_system}} | the whole configuration: the scaffold is part of the thing being ranked, so its variance is in the numerator |
| "This **model** is stronger" | {{num:ev_erho_model}} | the model alone: the scaffold becomes a facet and its variance lands in the denominator |
| "A different scaffold preserves the model ranking" | {{num:ev_inter_scaffold_low}} – {{num:ev_inter_scaffold_high}} | depends on the benchmark: the low end is Online-Mind2Web, the high end CORE-Bench Hard |

The first two rows are the same leaderboards and the same numbers re-partitioned by changing one word. Ask which configuration is better and the ranking is about as dependable as this kind of measurement ever gets: {{num:ev_erho_system}}. Ask which model is stronger and the floor drops to {{num:ev_erho_model}} — at the low end, the model ranking is barely distinguishable from reshuffling. Nothing about the data changed; the object of measurement changed, and with it which component sits in the numerator. The third row is the interaction, measured: across benchmarks, the answer to "do different scaffolds preserve the model ranking" ranges from essentially no ({{num:ev_inter_scaffold_low}}) to fairly dependable ({{num:ev_inter_scaffold_high}}).

Scope matters here, and it belongs in the same breath rather than in a footnote. Those numbers are statements about those 22 benchmarks, with their tasks, budgets and grader versions. They demonstrate that a decomposition is necessary; they are not a baseline for the reader's system, and the honest way to use them is to redo the decomposition on your own table.

**Named failure mode — quoting a reliability for the object you did not ask about.** Symptom: {{num:ev_erho_system}} appears next to a sentence about model quality, and a flattering number gets attached to a claim it was never computed for. The fix is mechanical: the sentence that quotes a coefficient must name its object of measurement.

### Point 5 · The cap, and the pooling that beats it

The two claims above leave an obvious plan: if the model ranking is the unreliable one, run more tasks. The decomposition says how far that plan can go. When the uncertainty in the model ranking is dominated by limited scaffold coverage — few scaffolds, and tasks of a similar build — then infinitely many more tasks of that kind raise model-ranking reliability by at most {{num:ev_more_tasks_cap}}.

That is not a heuristic; it is Point 3's denominator. As `t` grows the term `σ²_e/(h·t)` vanishes and the coefficient stops at `σ²_m/(σ²_m + σ²_mh/h)`. The entire gain available from tasks is the size of the term they are dividing, so the cap is set by the interaction and by how few scaffolds there are. Tasks of the same build cannot rescue it because they are the same stimulus: they do not create new harness–model pairings, so they put no new levels on the axis that is binding. Figure 3 draws both: the component shares and the ceiling one scaffold sets.

{{figure:3}}

What does work, on the same 22 benchmarks, is pooling. At a fixed budget, combining heterogeneous benchmarks raises cross-task reliability from {{num:ev_pooling_low}} to {{num:ev_pooling_high}}, with projected cost down by up to {{num:ev_cost_drop}}. The mechanism is in the same formula. Pooling adds levels on the task facet instead of repeating the same items, and once tasks come from different families, the quirks of any single benchmark stop adding up and start averaging out. The fixed-budget condition is part of the claim, not a footnote: pooling buys reliability and lower spend at once, which is a different trade from simply spending more.

**Named failure mode — pooling published scores across protocols.** Symptom: a pooled correlation comes out higher, and the leaderboards being pooled were run at different budgets, with different graders and different benchmark versions. Then the heterogeneity you pooled is a difference in run conditions, not a difference in tasks, and it is measuring the wrong thing. Pool items, not published numbers; a score belongs to a configuration (chapter 12).

### Point 6 · Buy the axis the variance sits on

Here is the counter-example, in the numbers already computed. Fix one scaffold and run as many tasks as you like: `Eρ²` approaches 0.30 and stops. Spread the same effort over three scaffolds and four tasks: 0.49. The second design uses four tasks, the first uses an unbounded number, and the second design is the more dependable one. "Just add tasks" is therefore not a statement about power at all; it is a statement about which component the next task will divide.

The procedure, in the order you should run it:

1. Write the components for the design you have.
2. Write the denominator of `Eρ²` term by term.
3. If the largest term is `σ²_e/(h·t)`, more tasks help — chapter 10 gives the arithmetic for how many before the test can see a difference.
4. If the largest term is `σ²_mh/h`, tasks cannot help. You need more scaffolds (chapter 12: a score belongs to a configuration) or tasks that stress scaffolds differently (chapter 23, corpus arithmetic), and no amount of the first is a substitute for the second.
5. If the residual alone is large, look at repetition noise and its unit before anything else (chapter 24, repetitions).

**Named failure mode — just add tasks.** Symptom: the corpus doubles, the interval around each arm's mean narrows, and the two arms' rankings under two different scaffolds still disagree. The interval narrowed because the residual term divides by `t`; the disagreement persists because the interaction term does not. The fix is to read the components before buying, and to buy levels on the component that is large rather than on the one that is merely cheap.

## Self-check

1. On the balanced table the harness carries {{num:var_harness_share}} of the variance and the model {{num:var_model_share}}. A colleague proposes doubling the tasks to sharpen the model comparison. Which component caps the gain, and what is the ceiling?
2. A leaderboard reports a reliability of {{num:ev_erho_system}} for its ranking. Is the model ranking reliable? Which single change in the sentence makes the second number the relevant one?
3. Which three mean squares do you subtract from what to get `σ²_m`, and what goes wrong if the cells have unequal counts?

## How this chapter connects

Chapter 8 takes these components as the thing to resample: an interval over tasks is what the task and residual terms look like once the resampling unit is the task rather than the attempt, and the reason a narrow interval can sit beside a disagreement between scaffolds is the term this chapter told you does not divide. Chapter 10 then turns "how many tasks" into arithmetic for the axis that actually divides, and chapter 12 makes the object of measurement explicit: a score belongs to a configuration.

[^briesch2014]: Briesch, A. M., Swaminathan, H., Welsh, M., & Chafouleas, S. M. (2014). Generalizability theory: A practical guide to study design, implementation, and interpretation. Journal of School Psychology, 52(1), 13-35. <https://doi.org/10.1016/j.jsp.2013.11.008>
[^agent-evaluation-reliability]: Hardy, M., Azam, R., & Reuel, A. (2026). Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard. arXiv:2610.00651. <https://arxiv.org/abs/2610.00651>

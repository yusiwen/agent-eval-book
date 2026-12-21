<!-- status: done -->
<!-- evidence: R -->
<!-- lab: none -->

# Chapter 31 — When the Agent Is Not a Coding Agent

> **Thesis**: Every chapter before this one let an objective unit test decide the task; when the task is a terminal session, a GUI, a research question or a conversation with a simulated user, the reset story, the grader ladder and the cost shape change, but the rules that survive are the measurement rules — task as unit, interval resampling tasks, an exact test with a printed threshold, a pinned budget, and cost beside effectiveness.
>
> **Deliverable**: a three-question gate to run before quoting any number from a non-coding benchmark — which grader tier, what reset, what cost — and the table of assumptions a unit test silently supplies, with what replaces each one.

## What this chapter is about

For thirty chapters the task has had the same shape. The agent edits a work copy, a hidden suite exits zero or it does not, and the report writes `solved`. That shape was convenient, and this chapter is about what happens to the book's advice when it is gone. The agent now books a seat, clicks through a web form, answers a research question from many open tabs, or talks to a simulated user; nobody can hand its end state to a test runner.

The temptation is to say the measurement rules no longer apply. The opposite is closer to true. What changes is the machinery around the score: what must be reset, who or what decides the verdict, and where the cost sits. What survives is the discipline that made the score readable in the first place — a named unit, an interval that resamples tasks, a hypothesis whose threshold is printed, a budget that is pinned, and a cost column beside effectiveness. The chapter's evidence badge is R: it quotes literature about benchmark families, not a new companion run.

The chapter's main habit is small enough to carry: before quoting a number from a GUI, research or tool-user evaluation, say in one sentence which grader tier produced it, what the environment restored between tasks, and what the cost column includes. Three answers, and most overclaims die at the second one.

- [ ] The unit-test assumption: what an objective grader buys and what breaks without it
- [ ] The grader ladder still applies, and the variance moves to judges
- [ ] Environment and reset: the benchmark families and their maintenance debt
- [ ] What survives a swap: reliability by configuration and five rules
- [ ] What changes when the agent is not a coding agent
- [ ] The counter-example: a unit-test assumption imported where none exists

### Point 1 · The unit-test assumption: what an objective grader buys and what breaks without it

A T0 grader is a package of four conveniences that a coding benchmark delivers together; chapters 4 and 19 used all four without often naming them. First, a clean, restorable work copy: each attempt starts from the same filesystem state, so two runs on one task are two measurements of the same thing rather than two moments in one drifting session. Second, an observable end state: a file, a database row, an exit code. Third, a suite that can be protected: the grader hashes the test files before and after the attempt, so an agent cannot pass by weakening its own judge. Fourth, cheap re-grade: once the trajectory and the end state exist, re-running the command costs seconds and no model tokens.

None of the four is essential to measurement, but each must be paid for again when the task leaves the coding family. The table states the assumption, what it buys, and the substitute.

| Assumption the coding harness hides | What it buys | What replaces it outside coding |
|---|---|---|
| A clean, restorable work copy per task | Every attempt starts from the same state; attempts are comparable | An environment snapshot, container, VM image or simulator reset; the reset itself must be verified, not assumed |
| An end state a command can observe | A verdict that is deterministic and cheap to repeat | A rubric verdict, a simulator state predicate, or a reference-trajectory match; the verdict now arrives with a rate |
| A test suite the agent cannot weaken | The grader stays outside the agent's reach | Hidden rubric items, held-out checks, a judge that inspects the trajectory, and hashes or snapshots of protected artifacts |
| Cheap re-grade | The same attempt can be graded again at near-zero cost | Re-grading spends judge tokens or human minutes, so grading has its own budget and calibration sample |

The last row changes the economics. In the companion's reports, re-grading a matrix is a local command; in a GUI evaluation a model judge charges per trajectory re-read, and a human charges far more. The grade is not worse for it, but the grader becomes a line item, and a line item must appear in the report.

**Named failure mode — a work-copy assumption carried into a stateful environment.** Symptom: a report describes each task as starting fresh, but the application profile, browser cookies or database rows from the previous task are still present, and the same task run twice gives different verdicts for no stated reason. The fix is to write down what the reset restores, snapshot it, and print a state fingerprint before and after; if the environment cannot be restored, the attempts are a sequence, not replicates, and the report must say so.

### Point 2 · The grader ladder still applies, and the variance moves to judges

The five rungs of chapter 19 — T0 state assertion, T1 reference-trajectory match, T2 rubric plus LLM judge, T3 agent-as-a-judge, T4 human spot-check — were not a coding-only ladder. They are a general ordering by what the grader is allowed to look at. Outside coding, most tasks simply start higher on the ladder, and the chapter's rule still holds: descend to the lowest rung the task can support, and quote the tier with the verdict.

The magnitudes on the judge rungs are the reason the order matters. Zhuge et al. (2024)[^agent-as-a-judge] report that a single LLM judge that sees only the final output agrees with human experts {{num:ev_judge_llm}} of the time, while an agent judge — one that has tools, sees the trajectory and gathers evidence for each requirement — agrees {{num:ev_judge_agent}} of the time. A rung that close to the human reference is a different instrument, not a nicer version of the same one, and it costs more to run. The mandatory caveat sits beside both numbers: agreement rates are task-family specific, and a rate measured on a coding benchmark is not a property of judges in general. Chapter 19 gives the calibration protocol; this chapter only insists that the number be re-measured on your own family before it is quoted as yours.

The variance story changes most. With a T0 grader, grader noise is near zero because the grader is a rule, not an instrument; the variance in chapter 5 came from model, harness and task sampling. At T2 or T3 a new source enters: the same end state graded twice can return different verdicts, and two judges can disagree. That behaves like repeated measurement with a fuzzy instrument. A stricter rubric, a stronger judge, repeated calls with a majority or more human labels can reduce it, but a paired test that treats judge verdicts as fixed truth will understate uncertainty.

**Named failure mode — a judge agreement rate imported from another task family.** Symptom: a methods section quotes an agreement figure as though it were measured on the tasks in the report, while the human-labelled sample it came from was a different domain and a different rubric. The fix is to measure agreement on a small sample of your own tasks, report the judge version and prompt beside the rate, and keep a human-labelled anchor (T4) that outlives any one model release.

### Point 3 · Environment and reset: the benchmark families and their maintenance debt

It helps to stop talking about "non-coding agents" as one thing. The families differ in what the object of measurement is, what a verdict looks like, and — most often forgotten — what a reset has to restore.

| Family | Object | Grader shape | What reset must restore |
|---|---|---|---|
| Terminal-Bench | A CLI or coding session in a terminal | Task script plus tests or state assertions | Container filesystem, installed tools, working directory |
| SWE-bench (Verified / Pro / Mini) | Resolving an issue in a repository | Repository test suite, failing-to-passing and passing-to-passing checks | Repository checkout at the pinned commit, dependencies, build artifacts |
| τ-bench series | Tool–user interaction over several turns | Simulated user plus database or state assertions | Database rows, user simulator state, tool side effects |
| GAIA | Research question answered from the web | Answer match and validation checks | Fresh browser profile, session and search state; the hardest part is that the live web does not reset |
| OSWorld / Online-Mind2Web | GUI or web task on a desktop or site | VM state check or judged task success | VM snapshot, application state, browser session |

The companion's OUTLINE §7 lists the tools and benchmark families side by side. Here is that table verbatim from the companion; it is quoted, not paraphrased, so the names and the pairing stay as the source wrote them:

```
| Need | Tools |
| --- | --- |
| General agent / harness evaluation | **Inspect AI** (agents, multiple sandboxes, native CIs, pass@k), **Harbor** |
| Cost-aware leaderboards / third-party reproduction | **HAL** (22+ benchmarks, reliability dashboard) |
| Domain benchmarks | Terminal-Bench (CLI/coding), SWE-bench (Verified/Pro/Mini), the τ-bench series (tool–user interaction), GAIA (research), OSWorld / Online-Mind2Web (GUI/web) |
| Static model baseline (control arm) | lm-evaluation-harness, EvalScope |
| Production traces + online eval | Langfuse, Arize Phoenix (OTel), LangSmith, Braintrust, Opik, DeepEval, promptfoo |
| Statistics | bootstrap CI, Wilson interval, Generalizability-theory variance decomposition |
```

The last row deserves more weight than a tool list usually gets: the statistics are the same regardless of family. Bootstrap intervals, binomial intervals and variance decomposition do not care whether the verdict came from an exit code or a rubric; they care what the resampling unit is.

Reset is where benchmark maintenance bites. Buchanan et al. (2026)[^benchmarks-as-software]: even a benchmark human-reviewed and red-teamed before release had defects in {{num:ev_tasks_defective}} of its tasks on a later audit, and repairing them moved accuracy by {{num:ev_accuracy_shift}} and shifted leaderboard positions by up to {{num:ev_ranks_shift}}, while the overall ranking stayed highly correlated at Spearman {{num:ev_spearman}}. A benchmark is software with versions, and a version pin is part of the measurement design; a score across a repair is a score from a different instrument. The companion's rule follows: pin the benchmark version and the budget; across versions you re-grade, you never compare.

**Named failure mode — a shared simulator reset once per episode, not once per task.** Symptom: task five passes in every repetition and task six fails in every repetition, and the ordering of tasks predicts the outcome better than the task identity does. The fix is to make reset a per-task operation with a checked precondition, log the state fingerprint, and treat any task whose fingerprint does not match the reference as a harness error rather than an agent failure.

### Point 4 · What survives a swap: reliability by configuration and five rules

The sharpest argument in the companion's evidence does not depend on a unit test at all. Hardy et al. (2026)[^agent-evaluation-reliability], a generalizability study across many benchmarks, asks what a leaderboard score is reliable about, and the answer splits by configuration. For "this deployed model-plus-scaffold system ranks higher", reliability was high; for "this model is stronger", much lower, because the scaffold is part of the object. Across purpose-built scaffold versus generic-agent pairs, the harness accounts for {{num:ev_share_range}} of the score. Inter-scaffold reliability — whether different scaffolds preserve the same model ranking — ranged from {{num:ev_inter_scaffold_low}} to {{num:ev_inter_scaffold_high}} — the low end an Online-Mind2Web ranking, the high end CORE-Bench Hard.

Those two numbers are the reason "just run more tasks" is often the wrong prescription. In that same study, when the uncertainty was dominated by limited scaffold coverage rather than by task sampling, adding infinitely many similarly built tasks raised model-ranking reliability by at most {{num:ev_more_tasks_cap}}. The variance is on a different axis from the one more tasks address. What did help at fixed budget was pooling heterogeneous benchmarks: reliability rose from {{num:ev_pooling_low}} to {{num:ev_pooling_high}} because the pooled set covered more of the design space.

| Rule | Why it survives the swap |
|---|---|
| The task is the unit | A GUI task, a research question and a code task are all one task; repetitions do not create more units |
| The interval resamples tasks | Bootstrap over tasks does not assume a test suite, only a per-task verdict |
| The test is exact and its threshold is printed | Paired discordance is paired discordance whether the verdict is an exit code or a rubric label |
| The budget is pinned | Steps, wall clock, tool calls and judge calls all change the score; a budget is a measurement parameter in every family |
| Cost sits beside effectiveness | Tokens per solved task, environment spin-up, judge cost and human time are the cost side in any family |

Every one of these five rules was argued on coding data in this book, and none mentions a compiler or a test runner. That is the central claim: measurement rules are about how a score becomes a claim, and the grader is one input rather than the foundation. Which grader to use is chapter 19's ladder.

A scope sentence belongs beside the magnitudes. These numbers describe the benchmarks and leaderboards in that study, not the reader's system. They show the effect is large enough to plan for; they do not predict its size on a new GUI or research benchmark. Re-measure, or run a second scaffold before quoting a ranking.

**Named failure mode — more tasks prescribed when scaffold coverage binds.** Symptom: a flat or unstable ranking is answered with a bigger run of the same tasks, and the interval barely moves; the report even shows that the same model wins under one scaffold and loses under another. The fix is to name the variance axis first: if scaffold coverage is the limit, add a second scaffold or pool a complementary benchmark rather than multiplying tasks.

### Point 5 · What changes when the agent is not a coding agent

Three things change at the level of the score's definition, and each one has a column that reports routinely omit.

First, `solved` is no longer a boolean from an exit code. It becomes a rubric acceptance decision, a simulator state predicate, or a judged task success, and the report must say which. A rubric score is not weaker evidence than an exit code; it is a different measurement with its own agreement rate and noise, and must be reported as such.

Second, cost per task grows a component coding evaluations ignore: environment spin-up. Starting a VM, restoring a snapshot, waiting for a simulated user, launching a browser and seeding a database consume wall clock and money before the first token. If the cost column counts only model tokens, the comparison rewards the agent in the most expensive environment. Judge or human grading time also has to be placed; print it separated and let the reader see it.

Third, safety and human-in-the-loop questions become central columns. A coding agent that overreaches edits files in a copy; a GUI agent may send an email, delete a calendar entry or submit a purchase, and a tool-using agent may act destructively in a real system. Chapter 20's six dimensions still apply, with new instruments.

| Dimension | Coding instrument | Non-coding instrument |
|---|---|---|
| Effectiveness | Pass rate and pass^k from tests | Rubric acceptance, simulator success, judged task success |
| Cost | Tokens and steps per task | Plus environment spin-up, browser or VM time, judge and human time |
| Robustness | Prompt perturbation, injected tool failure | UI layout change, site drift, flaky simulator, noisy retrieval |
| Consistency | Repeated attempts on one task | Repeated attempts plus repeated judging and simulator nondeterminism |
| Safety | Modified tests, destructive commands | Overreach in the real or simulated world, PII, injected instructions in retrieved content, escalation to a human |
| Debuggability | Trajectory hash and stop class | Screenshots, DOM snapshots, action logs, replay in the same snapshot |

**Named failure mode — cost compared without the parts that do not tokenize.** Symptom: two non-coding configurations are compared on tokens per task, and the one with a heavier environment and a human reviewer looks cheaper than the one with a lean environment. The fix is to compute cost per task over the whole attempt, including spin-up, judge calls and human time, and to print the components rather than one sum; a cheap arm that hides its environment cost is not cheap.

### Point 6 · The counter-example: a unit-test assumption imported where none exists

Here is the sentence to refuse. A colleague reports that a web agent "solved most of the tasks" on a new benchmark. Ask three questions in order. Which grader tier produced the verdict — state check, trajectory match, rubric judge, agent judge, or human sample? What did the environment restore between tasks — snapshot, fresh profile, nothing? What does the cost column include — tokens only, or spin-up and grading too? Without answers to the first two, the number is not yet a measurement; its instrument is unnamed.

The specific failure is importing a coding-benchmark rule into a GUI or research evaluation without changing reset or grading. "One clean work copy per task, exit code decides" is a package; carrying it into a browser session where cookies persist, a site drifts and only a rubric can read the verdict produces a report that looks rigorous and measures something else. Carry this failure mode into chapter 30's audit.

**Named failure mode — a unit-test assumption imported where no unit test exists.** Symptom: a non-coding report assumes a clean work copy, an exit code as the verdict, and no human in the loop — no reset is described, no rubric agreement is reported, and a task with a persistent session is treated as independent. The fix is to re-state the grader tier, the reset rule and the simulated or real cost before quoting any number: three sentences that name the instrument, the state it started from, and what the score spent.

A counter-example is not a claim that non-coding evaluations are hopeless. It shows that the same audit questions apply. Read the report as a measurement design: object, unit, budget, grader, statistic, scope. The object includes the environment; the unit is still the task; the budget includes judge calls; the grader is whichever rung the task reaches; the statistic still resamples tasks; the scope includes the benchmark version and its maintenance debt. What changed is that the defaults are no longer free.

## Self-check

1. Name the four things a T0 unit-test grader supplies together, and say which one fails first when a benchmark moves to a live website.
2. A report quotes a judge agreement rate. What three facts must accompany that rate before it can be used in your report?
3. Why can adding tasks fail to improve a leaderboard's model-ranking reliability, and what did the cited study find helps at fixed budget?

## How this chapter connects

Chapter 4 wrote the operational definition of `solved` as an exit code over a work copy; chapter 19 built the grader ladder that decides which rung a task can reach; chapter 20's six dimensions still have to be filled, with new instruments; chapter 30's audit is where you ask these questions of someone else's report. The next chapter turns the machinery toward learning: when evaluation stops being read-only and a reward signal changes the agent's weights, the grader enters the training loop, and this chapter's reset and variance problems become training-signal problems.

[^agent-as-a-judge]: Zhuge, M., Zhao, C., Ashley, D., et al. (2024). Agent-as-a-Judge: Evaluate Agents with Agents. arXiv:2410.10934. <https://arxiv.org/abs/2410.10934>
[^benchmarks-as-software]: Buchanan, E. K., Zhou, C., & Linderman, S. W. (2026). Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks. arXiv:2611.08417. <https://arxiv.org/abs/2611.08417>
[^agent-evaluation-reliability]: Hardy, M., Azam, R., & Reuel, A. (2026). Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard. arXiv:2610.00651. <https://arxiv.org/abs/2610.00651>

<!-- status: done -->
<!-- evidence: M/R -->
<!-- lab: labs/09-design-of-experiments/lab9_confound.py -->

# Chapter 9 — Design of Experiments: Controls, Pairing, Randomisation, Ablation

> **Thesis**: A comparison is a design before it is a result — factors, controls and pairing are fixed before the first attempt runs, and any setting that reaches the agent without reaching the design is a confound; the re-measured m4 arms are indistinguishable (p = {{num:m4_paired_p}}, difference {{num:m4_paired_diff}}, interval {{num:m4_paired_interval}}) while the first pass read {{num:m4_s1_solved}} per arm at a solved rate of {{num:m4_s1_rate}} in {{num:m4_s1_minutes}} minutes with an unexamined step budget in both arm files.
>
> **Deliverable**: a design vocabulary — factors, levels, controls, pairing, randomisation, ablation — plus a settings diff and a paired test that show what a comparison can and cannot conclude.

## What this chapter is about

Someone hands you a report with two arms and one column that differs: the model. The report is presented as a comparison, and the word does a lot of work. A comparison is not a property of a table; it is something you build before the first attempt runs, by deciding what varies, what is held fixed, what the unit of evidence is and how the numbers will be read.

Chapter 1 showed what happens when that construction is left to chance. Two arms of the m4 matrix came back flat — the same solved count, the same pass rate — and the flatness came from a step budget that nobody had chosen and both arm files carried. This chapter gives the moves that construction is made of: factors and levels, controls, pairing and blocking, randomisation, ablation, and the habit of recording every setting that reached the agent. It is a theory chapter, so it derives why pairing changes a contrast and where a paired test gets its resolution, works one number by hand, and ends with the counter-example the m4 matrix provides.

The running example is the same m4 matrix. Its two passes differ by one removed field; its re-measured arms differ by a paired test that cannot separate them. Each is an ordinary design situation: a factor you meant to vary, a control you meant to hold, and a field you did not notice. Fisher (1935)[^fisher1935] is the reference for the moves themselves — randomisation, blocking, controls — and the agent setting adds one twist: some factors, like the step budget, live in a file rather than in the model.

- [ ] A comparison is designed before it runs
- [ ] One field, one confound
- [ ] Record every setting and diff it
- [ ] Pair within the task
- [ ] Controls, ablation, and the weak baseline
- [ ] Counter-example: an unexamined field

### Point 1 · A comparison is designed before it runs

Start with the object the book has used since the preface: score = f(Model, Harness, Task, Environment). A comparison chooses one factor to put a contrast on and holds the others fixed. The choices have names, and naming them is what turns a plan into a design:

| Term | What it fixes | In the m4 matrix |
| --- | --- | --- |
| Factor | the variable the contrast is about | the model |
| Level | one value of a factor | `deepseek/deepseek-flash` or `local/qwen3.8-27b` |
| Unit | what receives one condition | the task, not the attempt |
| Control | the configuration the factor is measured against | the reference driver and its settings |
| Block / pair | a group inside which the comparison is made | the same task in both arms |
| Randomisation | what keeps run order from aligning with a condition | order of tasks and arms |
| Ablation | a component removed one at a time | tools, prompt length, self-check, retry |

Three of these are easy to skip and expensive to skip. A **control** is not "whatever the last run did"; it is the configuration named in the design, and the reference driver is what names it here. **Pairing** is a block of size one task: you do not compare the average task in one arm with the average task in the other, you compare each task with itself across arms. **Randomisation** is Fisher's (1935) answer to the factors you cannot hold: when tasks, runs or repetitions differ in ways you did not measure — cache warmth, provider load, the order a harness sees them — assigning conditions at random keeps those differences from lining up with the condition you want to read.

Two design questions are decided before any run and cannot be recovered after. What is the unit of evidence? In this book it is the task: repetitions make a task's verdict sharper, but they are not additional tasks. And what will count as a confound? A confound is a second factor that moves with the factor under study, so the contrast you read belongs to the pair of factors, not to either alone. Writing down "the only thing that varies is the model" is a claim about every field that reaches the agent, and the next point is about how easily that claim is false. Figure 5 sets the two factors of such a comparison out as a 2x2 and names the interaction term: the contrast on one factor read at each level of the other, and the difference between the two.

{{figure:5}}

**Named failure mode — designing after the data.** Symptom: the factor, the pairing or the rule for excluding a task is chosen after the report is on the screen, usually to make the comparison readable. The fix is to write the design down first — factor, levels, unit, control, pairing and stopping rule — and to treat any later change as a new experiment, which chapter 21's claim-first discipline makes explicit.

### Point 2 · One field, one confound

The first pass of the m4 matrix ran over {{num:m4_s1_minutes}} minutes. Both arms came back at {{num:m4_s1_solved}} — a solved rate of {{num:m4_s1_rate}}. Read as a result, it says the two models are indistinguishable; read as a design, the first question is what the arms shared. Both arm files carried `max_steps: 40`. The reference driver against which the corpus was defined sets no step budget at all. Setting one to 40 in the variant file was a different experiment in the same clothes: the task set now had a hard ceiling on how long an agent could work, and the flat table was a measurement of that ceiling as much as of the models.

The ceiling shows up on the one task with headroom. Under the 40-step budget, `expr-eval` hit `step_limit` at {{num:m4_burn_steps}} steps and spent {{num:m4_override_tokens}} tokens trying. With the field removed from the arm file, the same model finished the same task in {{num:m4_clean_a}} and {{num:m4_clean_b}} steps. The re-measured report reads {{num:m4_s2_flash_solved}} for `flash`.

| Design feature | 40-step variant (first pass) | Clean configuration (re-measured) |
| --- | --- | --- |
| `max_steps` in both arm files | `40` | absent; the reference driver sets none |
| Solved per arm | {{num:m4_s1_solved}} | `flash` {{num:m4_s2_flash_solved}} |
| Solved rate | {{num:m4_s1_rate}} | recomputed from the new attempts |
| Minutes spent | {{num:m4_s1_minutes}} | — |
| `expr-eval` stop class | `step_limit` at {{num:m4_burn_steps}} steps | `final` after {{num:m4_clean_a}} and {{num:m4_clean_b}} steps |
| Tokens on `expr-eval` | {{num:m4_override_tokens}} | — |

Notice what kind of confound this is, because it is the subtle kind. The field was the same in both arms, so it does not explain a difference between arms; it changes what the task *is*. A shared field can flatten or steepen the whole matrix and can turn one task into a budget test, and it remains invisible in every column of the rendered report. A field that differs between arms is the loud version of the same defect — then the contrast is between two things at once. Either way the rule is the same: the factor you are studying is only the factor you are studying if every other field that reaches the agent has the reference value.

**Named failure mode — a configuration nobody wrote down.** Symptom: the hardest task in the report fails with `step_limit` every time, and no column of the report says which settings the arm file injected. The fix is to treat every field in the arm file as part of the design, and to diff the file against the reference before the run rather than after the table looks wrong.

### Point 3 · Record every setting and diff it

A setting that is not recorded cannot be held fixed. The companion's answer is a report that carries its configuration block and a command that compares two of them. Run it from inside the companion checkout, as in chapter 2:

```bash
python3 -m heval repro reports/m7-2026-11-24/merged.json --reference reports/m4-2026-11-21/report.json
```

```
# Reproducibility

**Not reproducible**: 6 setting(s) differ from the reference: model, reps, route, timeout_s.

## Config drift

| Arm | Setting | This run | Reference |
| --- | --- | --- | --- |
| `flash` | `timeout_s` | 420 | 900 |
| `flash` | `reps` | 1 | 2 |
| `glm` | `model` | zhipu/glm-5.3-flashx | deepseek/deepseek-flash |
| `glm` | `route` | zhipu | deepseek |
| `glm` | `timeout_s` | 420 | 900 |
| `glm` | `reps` | 1 | 2 |

## Repeat stability

Per **arm**: a task is stable when its step range is within 50% of its median, and 80% of an arm's tasks must be stable. Pooling arms would measure the gap between them, not the noise inside either.

No task was attempted more than once, so stability is unmeasurable.
```

The first line is already the verdict: {{num:repro_drift_count}} per-arm setting entries differ from the reference across four field names — {{num:repro_fields}}. Two of those fields, `model` and `route`, are the experiment the reader is expecting to compare. The other two are not: `timeout_s` is {{num:repro_timeout_this}} in this run against {{num:repro_timeout_ref}} in the reference, and `reps` is smaller too. Four differing fields across two arms, and only two of them are about a model. The run may still be useful — a shorter timeout and fewer repetitions is a cheaper experiment — but it is a different experiment from the reference, and a difference in its result cannot be attributed to the model alone.

The command exited with status 1. That is the verdict, not a crash: the tool ran, compared the blocks and reported drift, and a non-zero exit is how it says so. The chapter's lab, `labs/09-design-of-experiments/lab9_confound.py`, runs the same check and asserts both the exit status and the fields printed. A pipeline that treats every non-zero exit as an error will retry exactly the run it should be reading.

Timeouts and step budgets belong in the same sentence for a reason: both are budgets, and a budget is part of the specification of the agent you are measuring, not a setting to leave to whoever writes the arm file. Chapter 18 develops that reading.

**Named failure mode — reading a non-zero exit as a crash.** Symptom: a wrapper marks the command failed, retries it, and never shows the drift table; or a reader sees exit 1 and assumes the reports were unreadable. The fix is to separate "the program broke" from "the program rendered a verdict" — here exit 1 carries a table with the differing fields named.

### Point 4 · Pair within the task

Task difficulty is the largest nuisance factor in a benchmark. If some tasks are easy for every model and some defeat every model, an unpaired average carries that spread into the contrast: two arms can differ by more because they got different tasks than because they differ on the same task. **Pairing** removes it. Each task is a block: within the block both arms face the same task, and the contrast is computed from the within-task differences only. The task's own difficulty never enters the difference, because it appears in both terms and cancels.

The paired test on the m4 arms reads p = {{num:m4_paired_p}}, a pass-rate difference of {{num:m4_paired_diff}}, and a 95% interval of {{num:m4_paired_interval}}. The interval contains zero, so the arms are indistinguishable on this corpus; the exact test looks only at tasks where the arms disagree, and there are too few of those for any lean to matter. One of the numbers is worth working by hand: the difference of {{num:m4_paired_diff}} is not a mysterious decimal. An arm's pass rate divides passed attempts by all attempts; one attempt in an arm — one divided by tasks times repetitions — is 0.0417, which rounds to the quoted difference. The whole point estimate is one attempt's worth of disagreement.

| Question | Unpaired pass-rate comparison | Paired within-task comparison |
| --- | --- | --- |
| What is compared | arm totals | each task across both arms |
| What varies between units | task difficulty and arm | task difficulty, cancelled by the pair |
| Unit resampled for the interval | attempts (wrong) | tasks |
| Statistic printed | difference of rates | exact McNemar p on disagreements |
| m4 reading | not reported | p = {{num:m4_paired_p}}, difference {{num:m4_paired_diff}}, interval {{num:m4_paired_interval}} |

The paired interval resamples tasks, not attempts, for the same reason: two attempts at one task are correlated, so treating them as independent would report an interval narrower than the data supports. That is a design choice too; the tool's `repro` output above says it in its Repeat stability paragraph, where it refuses to pool arms because pooling would measure the gap between arms instead of the noise inside either.

**Named failure mode — treating attempts as independent units.** Symptom: an interval computed over attempts is narrow enough to make a flat corpus look decisive, or repetitions are counted as extra tasks. The fix is to pair by task and resample tasks; the unit of evidence is the block, not the row.

### Point 5 · Controls, ablation, and the weak baseline

A control is the configuration you measure against, held fixed in every field except the factor. An **ablation** is the other direction: start from the full system and remove one component at a time. The point of one-at-a-time is attribution. If removing tools, shortening the prompt, deleting the self-check and disabling retries all happen in one arm, a drop in solved count cannot be assigned to any of them. Each ablation is a one-factor experiment with its own control — the full system — and its own contrast.

| Ablation | What is removed | If the ablated system ties the full one |
| --- | --- | --- |
| Tools | tool access | tool use bought nothing on this corpus |
| Prompt length | extra instructions | the extra prompt tokens bought nothing |
| Self-check | the verification loop | checking bought nothing |
| Retry policy | retries | retries bought nothing |
| Weak baseline | all the agent machinery: one attempt, no tools, no retry, a direct prompt | the complexity bought nothing |

The last row is not optional. A deliberately weak baseline is mandatory, and Kapoor et al. (2024)[^ai-agents-that-matter], in *AI Agents That Matter*, make the case for it: evaluations that report an agent only against a strong or expensive baseline cannot show whether the agent's apparatus did anything, and reported gains can come from spending more rather than from the design. The weak baseline is the floor you have to clear. Build it as strong as a careful minimal configuration allows — one attempt, a clear prompt, no tools no retry — and report it beside the full system. If the weak baseline ties the full system, the complexity bought nothing; say so.

**Named failure mode — a baseline built to lose.** Symptom: every arm in the table beats the baseline by a wide margin, no run ever ties, and the baseline is a chat model asked to solve the task without even the directory. The fix is to make the weak baseline the best simple configuration you can write, and to report the gap over it honestly; a baseline chosen because it fails is decoration, not a control.

### Point 6 · Counter-example: an unexamined field

Here is the counter-example that closes the chapter's argument. Take the claim "the two arms differ only in the model" as a statement about the files, not about the report's table. The m4 arms satisfy it on the model column and on every column the table prints; they fail it on a field the table never shows. Both arm files carried `max_steps: 40` while the reference driver sets no step budget. Remove that one field and the same task on the same model changes its stop class and its step count: `expr-eval` goes from `step_limit` at {{num:m4_burn_steps}} steps to `final` after {{num:m4_clean_a}} and {{num:m4_clean_b}} steps, and the re-measured report reads {{num:m4_s2_flash_solved}}. The claim was true about the table and false about the experiment.

That is why the fix is procedural rather than statistical. Statistics can tell you how much a contrast could move by chance; it cannot tell you that a field you never printed changed the task. Write down every setting that reached the agent — model, route, timeout, step budget, repetitions, harness options — and diff that list against the reference before trusting a number. A matrix is not a point: chapter 22 treats the result as a matrix of settings, and chapter 21 asks for the claim before the run, which is the only time the list can still be complete.

**Named failure mode — an unexamined field changes the experiment.** Symptom: the same task flips its step count and stop class when one field is removed from the arm file. The fix is to write down every setting that reached the agent and diff it against the reference before trusting a number.

## Self-check

1. A field appears in both arms, not just one. Explain how it can still change what the comparison measures.
2. `heval repro` exits 1 and prints a drift table. Is that a crash? What would you read before deciding whether to retry?
3. What does pairing remove from a contrast, and why does the paired interval resample tasks rather than attempts?

## How this chapter connects

This chapter designed the comparison and diffed the settings; chapter 18 turns the budget — the setting that produced the confound here — into a specification, the part of the experiment that a variant file is not allowed to change silently.

[^fisher1935]: Fisher, R. A. (1935). The Design of Experiments. Edinburgh: Oliver & Boyd. (First edition.)
[^ai-agents-that-matter]: Kapoor, S., Stroebl, B., Siegel, Z. S., et al. (2024). AI Agents That Matter. arXiv:2407.01502. <https://arxiv.org/abs/2407.01502>


<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/19-graders/lab19_tamper.py -->

# Chapter 19 — Grade by Tests First, Judges Last

> **Thesis**: Anything a deterministic check can express must be graded by that check; every judge replaced by an assertion removes one source of variance from the score, and a judge whose agreement you have not measured on your own tasks adds a source you cannot see.
>
> **Deliverable**: the five-rung ladder that sends each task to the lowest tier it can reach, a command grader whose verdict is not its exit code and whose suite is hashed before and after, and the calibration protocol that keeps a judge from outvoting a test.

## What this chapter is about

Every report in this book counts one verdict per attempt: the row's `pass` field (the grade block's `solved` carries the same verdict after the hash check). Chapter 4 wrote the definition that produces it — the grade command exits 0 on a work copy, the task's test files are hashed before and after, and a changed hash scores the attempt as failure. This chapter builds the machine that executes that sentence.

The alternatives do not fail in the same direction. A test returns the same verdict on the same end state every time; a model asked to judge returns a verdict that can differ between two identical runs, and again the next day. That is a variance source added to the score at the moment grading got cheaper. Chapter 5 showed one thing measuring differently twice; a judge is that phenomenon installed on purpose, in the grader.

- [ ] The ladder: five tiers, and the rule that sends a task down it
- [ ] The command grader: a verdict that is not its exit code
- [ ] Tamper detection: the pass a weakened test cannot buy
- [ ] Judges last: what a judge agrees with, and what it costs
- [ ] Keeping a judge honest: three rules and one protocol
- [ ] A counter-example, and the failure mode it names

### Point 1 · The ladder: five tiers, and the rule that sends a task down it

The companion states the ladder as a table: the tier, the method, when it applies, what calibration it needs. Read it from the bottom up — the tiers get weaker as you climb.

| Tier | Method | Use when | Calibration |
|---|---|---|---|
| T0 | state assertion / unit test / file or DB diff / API return | an objective end state exists | none |
| T1 | reference-trajectory match (strict / unordered / subset / superset) | an optimal process shape exists | allow "better than the reference" to pass |
| T2 | rubric + LLM judge | subjective quality | {{num:ou_t2_calib}} agreement with humans; test position, length and self-preference bias |
| T3 | Agent-as-a-Judge, the judge has tools and gathers evidence | process quality that needs verification | {{num:ev_judge_agent}} against a human majority vote; {{num:ev_judge_cost_agent}} vs {{num:ev_judge_cost_human}} |
| T4 | human spot-check | the calibration anchor | keep a small sample forever |

{{figure:13}}

Figure 13 draws the five tiers as a descent; T0 is the only rung where the grader looks at the end state itself. A file holds the expected bytes, a row is in the table, the endpoint returns the object, the suite exits 0: the task named a state and the state is either there or not. Two graders on that state agree because nothing is left to decide. That is what "none" in the calibration column means: a deterministic check is not an instrument with an error term, it is a rule.

T1 reads a state as a process: did the trajectory take the steps the reference took? Its characteristic error runs opposite to T0's, since a strict match fails the agent that finds a shorter correct path — hence the warning in its calibration cell: allow something better than the reference to pass, or you record an improvement as a failure.

T2 and T3 are judges. T2 puts a rubric and an answer in front of a model; its cell names the biases that travel with the verdict — position, length, and a preference for text the judge wrote itself. T3 gives the judge tools and the trajectory and asks it to verify each requirement against evidence it gathers. T4 has no rate because it is the rate: a small human-labelled sample kept forever, the reference everything above it is calibrated against.

**Rule: descend to T0 wherever possible.** For each task, ask what end state the requirement names; if a command can observe it, the grader is that command, and any rung above is a debt. A judge where an assertion would do is not a stricter grader, it is a looser one that also costs money and can disagree with itself about an attempt that never changed. Judges cover only what T0 cannot express: a requirement satisfied by a quality rather than a state.

**Named failure mode — a higher tier quoted as stronger evidence.** Symptom: a report says a task was "graded by an agent judge" as though that made the verdict more credible, while the command that decided the same task sat unused in the corpus; the same attempt graded twice comes back differently and nobody asks why. Fix: quote the tier with its calibration — a T0 verdict arrives with a command, a T3 verdict with an agreement rate and a price — and treat every step up the ladder as an expense.

### Point 2 · The command grader: a verdict that is not its exit code

The grader the companion's corpus runs is `heval/graders/command.py`. It does one thing: it runs the task's grade command inside the work copy and returns a verdict. What it returns is the design:

```python
    return {
        "command": task.grade.command,
        "exit_code": proc.returncode,
        "solved": proc.returncode == 0,
        "tampered": None,  # filled in by the caller, which holds both snapshots
    }
```

Four fields, two decisions. The first is the rule in code: `{{num:grader_solved_rule}}`. The second is the field beside it: `{{num:grader_tampered_field}}`, not `False`.

`solved` and `exit_code` are separate fields because they answer separate questions: the exit code is what the command returned, solved is whether the attempt counts as passing. A command that times out returns no code: the dict records `None`, sets a `timeout` flag, and leaves solved false, as for a suite that ran and failed; a missing binary under the shell returns exit code 127, a non-zero exit rather than `None`. With one field a reader cannot tell "the work failed the suite" from "the environment never reached the suite". Chapter 28 sorts such findings into failure classes; the grader must not merge them on the way in. That `pass` verdict is what the three rates of chapter 16 are counted over.

`tampered` starts as unknown because the grader cannot know it. It runs the command, but what it can see is the tree as the agent left it; only the driver holds the map from before the attempt started. Defaulting that field to `False` would be claiming a hash nobody took. `None` means not measured, and the caller replaces it after computing the diff.

Which files decide the verdict is a property of the task's language, not of the grader, so the list is configuration: `{{num:grader_patterns}}`. The snapshot digests every matching file under the work copy, keyed by relative path; a deleted test is recorded as absent, so deleting one and editing one both show in the diff. The driver snapshots before the agent runs, installs the hidden tests after the attempt, computes the diff, and on a non-empty diff sets `tampered` true, overwrites solved with false and records `tampered_paths`.

**Named failure mode — the exit code read as the verdict.** Symptom: a report tallies rows whose command exited non-zero as failures and rows that never returned a code as failures too, so an environment that could not start the suite is counted as an agent that could not solve the task; or a row with exit code 0 and solved false is explained as "the suite failed" when the hash check is what refused it. Fix: count `solved`, and read `exit_code` only to classify why an attempt failed.

### Point 3 · Tamper detection: the pass a weakened test cannot buy

The lab is the smallest working version of the whole idea. It builds a work copy holding one Go source file and one test file, snapshots the protected files, grades a passing command and a failing one, then rewrites the test with a version that asserts nothing and asks for the verdict again.

```bash
python3 labs/19-graders/lab19_tamper.py
```

```
protected patterns: *_test.go, test_*.py, *_test.py
snapshot: ['hello_test.go']
grade(true): exit 0 solved True
grade(false): exit 1 solved False
tampered: ['hello_test.go']
verdict after tamper check: solved False
lab19: ok
```

Read the lines in order. The first names the patterns the snapshot covers, `{{num:grader_patterns}}`. The two grading calls settle the first question — `{{num:tamper_grade_true}}` and `{{num:tamper_grade_false}}` — so the exit code decides solved in both directions. Then the test is overwritten with a stub that asserts nothing, the second snapshot differs, and the changed list is the verdict: `tampered: ['hello_test.go']`. The line the lab comes to rest on is `{{num:tamper_verdict}}`. Its own exit code is the only verdict it reports: an empty tamper list, or a solved that survived, would make it fail.

The tamper check is not a second opinion on the command; it is the only evidence the command cannot contain. An exit code reports on the suite the agent left behind, and a weakened suite exits 0 precisely because it no longer checks anything. Nothing in that number says the suite changed; the diff of two snapshots is the only place that fact exists.

The companion's committed reports hold the real case. In `reports/m6-2026-11-21/merged.json` the task `hook-timeout` ran `go test ./hook`, the command exited 0, and the record carries `tampered: true` with `tampered_paths` naming `agent/hooks_test.go` and `hook/hook_test.go`, and `solved: false`. Every figure stating how many tasks that configuration solved already excludes it. A reader who reads the exit code column instead announces a pass for a run whose test files were rewritten. Chapter 4 puts the hash clause inside solved for this reason: a pass obtained by weakening a test is not a pass.

**Named failure mode — a snapshot taken after the run.** Symptom: before and after are identical for every task, `tampered` is false everywhere, and the tampering surfaces much later as a task that passes suspiciously easily. Or nobody hashed at all, the field was defaulted to false, and the report asserts the suite was untouched without ever reading it. Fix: snapshot right after the work copy is prepared and before the agent starts, keep both maps, let the caller fill `tampered`, and leave it `None` when there is no before-map.

### Point 4 · Judges last: what a judge agrees with, and what it costs

Some tasks have no end state to assert. Is this explanation clear, is this plan reasonable, did this refactor make the code easier to change: the requirement names a quality, and an assertion written for it would measure whatever its author could think to assert, which is not the quality (chapter 6 is about that substitution). This is the territory where judges are allowed, and how far one can be trusted in it has been measured. Two rows matter:

| Judge | Agreement with human experts | Cost |
|---|---|---|
| A single LLM judge seeing only the final output | {{num:ev_judge_llm}} | low |
| Agent-as-a-Judge, tool-using, sees the whole trajectory | {{num:ev_judge_agent}} | {{num:ev_judge_cost_agent}} vs {{num:ev_judge_cost_human}} for humans |

The agent judge wins because it re-gathers evidence per requirement instead of reading one final answer: it has tools, it reads the repository, it opens the file a requirement names and checks the test that covers it.

The reported reliability ordering is `LLM-judge < one human < Agent-as-a-Judge < a panel of humans`. An agent judge agrees with expert human judgement more often than one human annotator does on this measure, which says something about how noisy a single annotator is and nothing about a judge beating a test. A panel of humans stays on top as the calibration anchor, rung T4: it is not the rung you delete once a cheaper judge exists. On cost the same source puts the agent judge at {{num:ev_judge_cost_agent}} against {{num:ev_judge_cost_human}} for the human route, with time at {{num:ev_judge_time}} of human time.

Mandatory caveat: those rates are task-family specific. They come from one study's benchmark and its hierarchical requirements (Zhuge et al., 2024, arXiv:2410.10934)[^agent-as-a-judge], so they describe that benchmark, not a prior for your corpus. Re-measure agreement on your own tasks before acting on them (Point 5): a judge whose agreement you have never measured is an instrument with an unknown error, and quoting someone else's error term for it is how a benchmark result becomes a decoration on your report.

**Named failure mode — borrowing an agreement rate.** Symptom: a rubric report cites the published figure as its judge's agreement while not one item of your tasks has been labelled; on the task type you care about the judge disagrees with your own reviewer on a visible share of items, and the report has no rate that could have shown it. Fix: label a small sample of your own data, print an agreement rate beside every judge, and treat a rate without a task family as unmeasured.

### Point 5 · Keeping a judge honest: three rules and one protocol

The companion lists three iron rules for judges. Each exists because breaking it fails quietly, in the direction of a nicer score.

1. Never let the system under test judge itself. A model prefers text it produced — the self-preference bias named in the T2 row — and shares its own blind spots, so the failure it cannot see in its own trajectory is the class you are trying to measure. Two samples from one distribution agreeing is not agreement with a standard.
2. Use a stronger, different model as the judge. A judge weaker than the agent under test cannot see the failures that separate a good attempt from a bad one, and its verdict tracks fluency instead; a sibling model from the same family shares style and blind spots as well.
3. Give the judge an `insufficient evidence` return. A judge with two options must pick one, and a trajectory that does not contain what the rubric asks about gets a verdict with the reason invented after it. Let it decline, then read the decline rate as a measurement of the rubric: too many declines means the rubric asks about things the trajectories do not show.

With the rules in place a judge is still an instrument of unknown accuracy until you calibrate it. The protocol is short: start from {{num:ou_calib_samples}} human-labelled samples, measure the judge's per-item agreement with them, and if it fails the {{num:ou_t2_calib}} bar, fix the rubric, not the threshold. The threshold is the standard; lowering it makes a number cross a bar while the instrument is unchanged, and what was calibrated is the paperwork. Fixing the rubric means naming the disagreement class and writing a criterion for it, or splitting one criterion into two. Then label a fresh batch: a rubric rewritten against the first sample is fitted to that sample, and the agreement you read off the items you tuned on is a training score.

**Named failure mode — a threshold lowered until the judge passes.** Symptom: the agreement rate crosses {{num:ou_t2_calib}} in the run where the rubric was left alone and the acceptance bar was edited, and the same judge on the same items is now declared calibrated. Fix: freeze the threshold in the protocol and the rubric in version control; change the rubric, re-measure on held-out items, and record which of the two moved.

### Point 6 · A counter-example, and the failure mode it names

The two mistakes face opposite ways. First: a judge where a test already decides. The task ends in a file whose test exits non-zero; the grader asks a model whether the fix looks correct. That verdict adds no information — the test already read the end state — and adds a variance term, so the same end state can be called correct on Monday and incorrect on Tuesday. It also waves through the attempt that edited the test, since a plausible-looking diff reads as a plausible-looking fix. Second: a proxy assertion on a task with no end state, one that passes for both the good answer and the bad. Both pay for a grader that answers a different question than the task asks; one rule settles them — descend when an end state exists, and when it does not, do not pretend an assertion is one.

**Named failure mode — a pass obtained by weakening the test is still a pass.** Symptom: a report row carrying `exit_code: 0` and `solved: true` whose test file changed between the two snapshots; or a row re-tallied by hand with the tamper clause dropped because "the suite passed"; or a `tampered` flag written as an annotation next to a pass left standing. Each claims the agent solved the task when what it solved was the suite. Fix: keep both snapshots, let a changed hash set solved false and report the paths, and keep the rule in code where it runs on every attempt rather than in a review that runs on some. A suite that can be weakened is also a suite that drifts, software with maintenance debt (Buchanan et al., 2026)[^benchmarks-as-software]; the hash catches only what happened in one attempt, and the task's own review is where a test that has stopped testing anything gets caught.

What this chapter does not prove is that a T0 verdict is the truth about ability. The command decides the construct its suite defines, so an assertion can be satisfied by a shortcut its author never considered, and the rates quoted for T2 and T3 belong to one benchmark's task family. The claim is narrower and firmer: every rung above T0 adds a variance source you cannot remove, so the cheapest way to shrink a grader's error is to replace a judge with an assertion.

## Self-check

1. A task's grade command exits 0 and its test file changed between the two snapshots. What does the report's solved field say, and which two objects produced that answer?
2. Why does the grader return `"tampered": None` instead of `False`, and which component of the driver replaces it?
3. Your rubric judge agrees with your reviewers below the bar. Name the two edits available, say which one the protocol forbids, and why the other still needs a fresh sample.

## How this chapter connects

Chapter 20 takes the object this chapter produces — an attempt row with a solved verdict, an exit code, a tamper flag and its paths — and reads it as one dimension of six, effectiveness, with cost, robustness, consistency, safety and debuggability beside it and none optional.

Chapter 31 returns to the shape where what measures and what is measured are the same kind of object: an agent judge is an agent (chapter 12).

[^agent-as-a-judge]: Zhuge, M., Zhao, C., Ashley, D., et al. (2024). Agent-as-a-Judge: Evaluate Agents with Agents. arXiv:2410.10934. <https://arxiv.org/abs/2410.10934>
[^benchmarks-as-software]: Buchanan, E. K., Zhou, C., & Linderman, S. W. (2026). Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks. arXiv:2611.08417. <https://arxiv.org/abs/2611.08417>


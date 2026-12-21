<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/29-whose-latency/lab29_latency.py -->

# Chapter 29 — Whose Latency Is It?

> **Thesis**: A claim that "that arm is ten times slower" can be a claim about the harness: {{num:lat_glm_empty}} of `glm`'s {{num:lat_glm_calls}} calls returned an empty body and spent {{num:lat_glm_empty_s}} of {{num:lat_glm_total_s}} — {{num:lat_glm_share}} of that arm's model time — while `flash` spent {{num:lat_flash_share}} of {{num:lat_flash_total}} the same way; the empty responses are a retry path in the harness, not a slower model, and one isolated `HOME` hid the toolchain and inflated every step count.
>
> **Deliverable**: one command that aggregates an arm's model calls by outcome class and prints the share of time each class consumed, plus the rule that a latency or step claim names its configuration and environment.

## What this chapter is about

A report arrives with a familiar line: this arm is slower than that one. The line usually comes with a single number per arm — wall clock, or milliseconds per call — and one obvious explanation: the model behind that arm takes longer. This chapter is about the other explanations that sit inside the same number, and about the one command that makes them visible.

The report is the companion's m7 run, at `reports/m7-2026-11-24/report.md`: two arms, `flash` and `glm`, running the same TinyCode binary on a corpus that is not TinyCode's. The arms are compared as a pair, and the paired verdict is the honest negative one. But the latency question is separate, and it has a sharper answer than the solved counts: `glm` made {{num:lat_glm_calls}} model calls and `flash` made {{num:lat_flash_calls}}; of those, {{num:lat_glm_empty}} and {{num:lat_flash_empty}} came back with an empty body. The empty responses carry the whole story of the wall clock.

The chapter walks through the claim, the finding, the program that prints it, the mechanism that produced it, the environment that quietly changed a different number, and the counter-example that marks the limit of the rule. The habit it teaches is small enough to state in one sentence: a latency claim is a claim about a configuration, and a total is not a split.

- [ ] Whose latency: a property of the configuration
- [ ] The m7 finding: empty calls, not a slow model
- [ ] The lab: print the class totals
- [ ] The mechanism: a retry the run cannot change
- [ ] Environment parity: the HOME that hid a toolchain
- [ ] Counter-example: a retry loop called a slower model

### Point 1 · Whose latency: a property of the configuration

A stopwatch on an arm times one interval: from the driver starting the attempt to the driver reading its end. Inside that interval sit model calls, tool execution, retries, and the budget's own cutoff. Printed alone, one total per arm invites a single reading — "this model is slower" — and the record underneath cannot support that reading until the time is split by what each call produced.

What does a per-call record actually carry? In the companion's schema each model call has four fields that matter here:

| Per-call field | What it records | Aggregation it supports |
|---|---|---|
| `outcome` | how the call ended: `tool_calls`, `final` or `empty` | count and duration per class — the split a latency claim needs |
| `duration_ms` | wall-clock milliseconds for that one call | sum, median, share by class |
| `tokens` | `prompt_tokens` / `completion_tokens`, including reasoning | tokens per class and per step |
| `route` | which provider and model actually served the call | proof that both arms went where the configuration names |

Three of these four answer "how much"; only `outcome` answers "how much of what". A latency claim that keeps only the total has thrown away the field that lets the reader see whether the time bought work or produced nothing. Wall clock is a property of the configuration — harness, model, budget and environment together — not of the model alone, and the same total can be produced by two stories that point at different culprits.

Notice the difference between the two aggregations. Summing `duration_ms` over every call gives the model time; summing over one class gives that class's share of it. Neither is the attempt's wall clock: the attempt also spends time in tool execution and in the driver itself, and those seconds have no `outcome` because they are not model calls. The split answers a narrower and more useful question than the stopwatch does — of the time spent waiting on the model, how much was spent on calls that returned a body?

**Named failure mode — quoting one total per arm as a model's latency.** Symptom: a latency table has one row per arm and one number, with no outcome-class split anywhere beside it. The fix is to aggregate the per-call records by outcome class first, and only then compare.

### Point 2 · The m7 finding: empty calls, not a slow model

m7 was the milestone that put a second vendor's arm in the same table: `glm-5.3-flashx` beside `flash`, on a corpus of non-TinyCode exercises. The companion's plan records what the call records showed.

| Arm | Calls | Empty calls | Model time | Empty share |
|---|---|---|---|---|
| `flash` | {{num:lat_flash_calls}} | {{num:lat_flash_empty}} | {{num:lat_flash_total}} | {{num:lat_flash_share}} |
| `glm` | {{num:lat_glm_calls}} | {{num:lat_glm_empty}} | {{num:lat_glm_total_s}} | {{num:lat_glm_share}} |

{{figure:19}}

Figure 19 draws the two arms to scale: the empty class is a sliver on `flash` and the largest block on `glm`. Read the columns in the right order. The two arms make a similar number of calls; their empty counts are not close. `glm` spent {{num:lat_glm_empty_s}} of its {{num:lat_glm_total_s}} of model time — {{num:lat_glm_share}} — in calls that returned no body. The companion's own plan, written from the same records before this lab existed, rounds that share to {{num:plan_lat_share}}, and it is the same number. `flash` spent {{num:lat_flash_share}} of {{num:lat_flash_total}} the same way, a single empty call.

An empty response might sound like a model that answered too fast. The token counts say the opposite. Every empty call in both arms carries `completion_tokens` of {{num:lat_comp}}: the model generated a full reasoning block that the harness never received as content or a tool call. The response has an empty body and a full completion budget behind it. That is a retry condition, not a model taking its time to write an answer.

One more reading matters: the calls are counted, not the attempts. A retry can happen inside a single attempt, so an arm's call count grows without the corpus growing. That is why the share is computed over model time rather than over task wall clock, and why a table of attempts alone would never show it.

**Named failure mode — counting an empty response as work.** Symptom: an arm's call count and token total look normal, and nobody distinguishes the calls that produced a tool call or a final answer from those that produced nothing. Fix: report empty calls as a class, with their count, time and token count, before quoting any total.

### Point 3 · The lab: print the class totals

The chapter's command reads the merged m7 report, groups each arm's calls by `outcome`, and prints the count and duration of every class:

```bash
python3 -m booklab.latency
```

```
arm flash: 179 calls · empty 1 (20.0s) · final 15 (49.8s) · tool_calls 163 (493.8s)
  total 563.5s · empty share 3.5%
  empty completion_tokens: 4096
arm glm: 189 calls · empty 48 (1533.9s) · final 13 (84.5s) · tool_calls 128 (835.3s)
  total 2453.6s · empty share 62.5%
  empty completion_tokens: 4096
```

The first line per arm is the class split; the second is the total and the empty share; the third is the completion-token count of the empty calls. On `glm` the biggest class by time is not `tool_calls`, which did the actual work over most of the calls, but `empty`: fewer calls, more seconds. On `flash` the same line is a rounding error. A reader who looks only at the total lines sees a slow arm and an obvious culprit. A reader who reads the class line sees a retry loop.

The lab is `labs/29-whose-latency/lab29_latency.py`; it runs the same command and exits non-zero unless the known class lines and shares are present. The last thing it prints is `lab29: ok`. That is the difference between a table that agrees with the book and a command that can disagree with it.

The three classes also have to add up: every call ends in exactly one of them, so the class durations sum to the total the second line prints. If a report ever shows a class total larger than its arm total, one of the two numbers came from a different grouping; the lab's check is the cheapest way to catch that before it reaches a page.

**Named failure mode — quoting the totals line and skipping the share line.** Symptom: the output was run, the two `total` lines were copied into a report, and the `empty share` line was never read. Fix: read the class line first and let the total follow it; a share printed beside a total is a claim that can be checked.

### Point 4 · The mechanism: a retry the run cannot change

Why did the harness not just stop asking? The companion's plan names the code path: `agent/agent.go:667` retries an empty response unchanged, and `Agent.MaxTokens` has no configuration key. Nothing available to the run can change the condition that produced the empty body, and nothing changes the request on the retry. The loop is in the harness.

The plan puts the conclusion in one line: the latency belongs to TinyCode, not to the vendor. That sentence is the whole chapter in the companion's own words. A vendor comparison that reported one total per arm would have attributed this time to `glm`, and the model's name would have carried a cost that a code path in the agent created.

It also has a visible cost inside a single attempt. One attempt spent a run of consecutive empty calls — {{num:plan_lat_streak}} of a {{num:plan_lat_budget}} budget — before an ordinary {{num:plan_lat_81}} call arrived. The budget was not spent on a difficult task. It was spent on the same response, asked again.

The finding was filed upstream as `{{num:plan_issue_range}}`: the retry that resends the same empty response, the attempt that solved the task and still ended `stop=error` because the closing call was empty, and a step count that took several different values under one configuration. Those three reports are not caused by the model being slow; they are conditions the harness creates and then measures. This is also where failure classes and outcome classes part company. Chapter 28's failure classes describe how an attempt ended; `empty` describes how one call inside an attempt ended, and an attempt with empty calls can still finish `final`.

**Named failure mode — blaming the model for a loop the harness will not stop.** Symptom: the same request is retried unchanged, a setting that would change the response has no configuration key, and the latency is reported under the model's name. Fix: point at the retry path in the harness, name the unattached setting, and file upstream with the attempt's call record.

### Point 5 · Environment parity: the HOME that hid a toolchain

The project log carries a second, separate surprise about the same kind of number, from a run a day before the m7 report: the `roman` task took {{num:roman_steps_before}} steps instead of {{num:roman_steps_after}}, and the model had nothing to do with it. The adapter isolates an attempt by giving it a clean `HOME` under a temporary directory. That is a reasonable isolation story, except that mise's shims live under `$HOME`. The agent could not find the toolchain it was supposed to use, and every step it took to work around the missing binaries was counted as a step of the task.

The plan records the repair on `roman`: before the fix the attempt took {{num:roman_steps_before}} steps and {{num:roman_tokens_before}} tokens; after the right directories were linked it took {{num:roman_steps_after}} steps and {{num:roman_tokens_after}} tokens. Three directories had to be linked, not one: share, config and state. The model did not change. The corpus did not change. The harness did not change. The environment did.

Isolation and parity are two requirements that pull in opposite directions. A clean `HOME` keeps one attempt from reading another attempt's state; the same clean `HOME` can remove the tools the task needs. The fix is not to abandon isolation but to verify parity: link the directories the toolchain needs, and record which ones, so the next reader can tell a task's step count from a repair's step count.

That is why a latency or step claim needs the environment named in the same sentence. The measurement design of chapter 9 asks for the object, the unit, the budget and the environment before the data; chapter 12 makes the score belong to the configuration — model, harness, task and environment. A clean `HOME` is part of the configuration, and the step count in a report is a claim about that configuration or it is not a claim at all.

**Named failure mode — timing an arm without naming its environment.** Symptom: a step count matches no committed baseline, tokens are several times the baseline's, and the run's environment is described as "isolated". Fix: name the environment variables the harness sets, check that the toolchain's own directories are reachable, and re-run with only that one thing changed.

### Point 6 · Counter-example: a retry loop called a slower model

Now put the parts together and look for the case where the rule does not apply. Suppose both arms made the same number of calls per attempt, had the same outcome mix, and ran in the same named environment; then a total per arm would be a fair comparison, because there is no class difference to hide. The rule bites only when a class is unevenly distributed between the arms, which is exactly what the m7 records show and what a one-number table would hide.

The counter-example in the other direction is the mistake itself. Suppose a report called one arm ten times slower, printed a single total per arm, and offered no outcome split. From the records, the claim could be true of the model, of the harness's retry path, of the budget, or of an environment that hid a toolchain. The claim names a culprit without measuring one. The same mistake appears when an arm is timed without naming its harness at all: the number is real, but it belongs to a configuration the reader cannot reconstruct.

What this chapter does not prove: that the empty-class share is the whole of the gap — the split counts model calls only, so tool and driver time sit outside it, and the two m7 arms differ in route as well as in model; the split says where the model time went, not that nothing else did.

## Self-check

1. `glm` made {{num:lat_glm_calls}} calls and `flash` made {{num:lat_flash_calls}}. Why is "glm is slower" not supported by those two numbers, and which line of the lab output changes the reading?
2. Every empty call reports {{num:lat_comp}} completion tokens. Why does that rule out "the model answered too fast", and what kind of call does it point to instead?
3. The `roman` attempt moved from {{num:roman_steps_before}} steps and {{num:roman_tokens_before}} tokens to {{num:roman_steps_after}} and {{num:roman_tokens_after}} with the same model and corpus. Which term of the configuration changed, and what does that say about the earlier step count?

## How this chapter connects

The outcome-class split is the habit this chapter hands off: a number is not read until the class of event behind it is named. Chapter 20's six dimensions place the environment and the harness beside the model in the same configuration, chapter 28 separates the class of an attempt from the class of a call, and chapter 25's milestones show these records being logged one milestone at a time. Chapter 30 turns the same question on a whole evaluation: not only what the number is, but which class of event produced it.

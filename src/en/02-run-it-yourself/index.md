<!-- status: review -->
<!-- evidence: D -->
<!-- lab: labs/02-run-it-yourself/lab2_run_it_yourself.py -->

# Chapter 2 — Run It Yourself, Offline

> **Thesis**: Every measured number this book quotes from the companion's reports is recomputable by a command that needs no model, no key and no network — {{num:companion_tests}} in the companion suite, two `heval` commands that read committed JSON, and the book's own `booklab` recomputations.
>
> **Deliverable**: the pinned checkout placed beside the book, the three commands and the lines each prints, and one rule — a number you have not re-run is a quotation.

## What this chapter is about

Chapter 1 quoted a report and a paired verdict. Quoting is cheap; this chapter makes you able to check both yourself, on a laptop, without spending a cent.

The whole apparatus is two repositories and one program. This book is a repository; the measurements it talks about live in a second repository, `agent-harness-eval`, which is MIT-licensed, depends on nothing outside the Python standard library, and ships every report it ever produced under `reports/`. A measurement is a JSON file with one row per attempt; a statistic is a small function over those rows; and the suite that tests those functions runs offline in less time than it takes to read a page.

That is a deliberate choice and it is the first thing this chapter teaches. An evaluation tool whose outputs cannot be recomputed except by running models is a tool you have to take on faith — and faith is precisely what chapter 1 showed you should not spend on a flat table. When you can re-derive the verdict from the rows in front of you, the question changes from "do I believe this report?" to "do these rows actually say that?" — a question you can settle in an afternoon.

- [ ] Put the companion beside the book
- [ ] Run the suite
- [ ] Ask two arms a question
- [ ] Count the headroom
- [ ] Recompute without those commands
- [ ] What needs more than the companion

### Point 1 · Put the companion beside the book

The layout is the first thing to look at, because every path mentioned later assumes it. Place the companion next to this book, at the pinned commit:

```bash
git clone https://github.com/yusiwen/agent-harness-eval.git ../agent-harness-eval
git -C ../agent-harness-eval checkout 87c4dc8
```

If you cloned it elsewhere, tell `booklab` where it is: `export AGENT_HARNESS_EVAL=/path/to/agent-harness-eval`. Every command in this book works with Python 3.11 or newer and nothing else.

| Path in the companion | What lives there |
|---|---|
| `heval/` | the contracts (`spec.py`), the projection (`project.py`), the statistics (`stats.py`, `paired.py`, `headroom.py`, `repro.py`), corpus loaders, adapters for two harnesses, graders, the CLI |
| `reports/` | every measurement the project ever ran, one directory per run, JSON plus its rendered markdown |
| `tests/` | the offline suite — fixtures and recorded trajectories, no model, no network |
| `spec/` | the three contracts the whole book stands on: a task, an attempt, a report |

Why the pin matters: the commits after `87c4dc8` may move a number or add a report, and a book that quotes a tree must say which tree. The gate that checks this book's numbers checks the pin first; if the companion's HEAD stops matching `facts/pins.toml`, the number check fails before anything else runs.

Two repositories, two lifetimes. The companion is the code that produced the numbers and the evidence that it produced them; the book is the prose that teaches them. Keeping them apart means the tool can keep changing on its own schedule while the book moves only when a quotation is re-derived, and it means the reader never has to wonder whether the code they are asked to run was edited to match a sentence.

**Named failure mode — an unpinned companion.** Symptom: a report directory that exists today and has a different row tomorrow, and a chapter that now teaches the wrong number. The fix is the pin plus the hash: every report file this book quotes carries a sha256 in `facts/numbers.toml`, and a file that changed fails the gate with the recorded hash beside the new one.

### Point 2 · Run the suite

From inside the companion checkout:

```bash
cd ../agent-harness-eval
python3 -m unittest discover -s tests -t .
```

Its last lines are a real transcript, and the one number in them is the one this book cites:

```
Ran 191 tests in 1.494s

OK
```

The seconds vary between runs — do not compare your clock to this one — but the count does not: {{num:companion_tests}}. What those tests cover is the part of the machinery that has to be right before any statistic can be believed: a recorded trajectory projects to the neutral record shape; aggregates re-derive from their own rows; the paired test and the intervals behave on fixtures whose answer is known; the corpus loaders read both corpora without writing to them; the adapters fill the same record from two different products.

Take the projection test as an example of what a fixture buys. The companion ships a recorded trajectory from one real run, together with the neutral record it is supposed to become. The test feeds the trajectory through the projection and compares field by field. An adapter change that silently drops a field, renames a stop class or fills a default into a record that did not carry one breaks that comparison — before the change ever meets a provider.

None of it needs a model or a network — that is why the same suite runs in CI on three Python versions for every push to `main` and every pull request. A test that needs a provider is not a test of the tool; it is a test of the provider's availability, and it fails for reasons that have nothing to do with the code.

**Named failure mode — a suite that only runs with a key.** Symptom: the first thing a new contributor is told is to export an API key before running tests, and half the suite is skipped when they do. The fix is to make the offline half the real half: a recorded fixture for every adapter, and a live run only as an optional integration check.

### Point 3 · Ask two arms a question

Now the first command that produces a verdict from committed data. Two single-arm reports from the cross-vendor run — one model from each vendor, sixteen tasks, one repetition — are turned into a paired comparison:

```bash
python3 -m heval paired reports/m7-2026-11-24/arm-flash.json reports/m7-2026-11-24/arm-glm.json
```

```
# Paired comparison

`flash` against `glm`, paired by task. Both tests resample **tasks**: repetitions of one task are correlated, so resampling attempts would report an interval narrower than the data supports.

- tasks in common: **16**

## Verdict

**Indistinguishable.** The 95% interval on the pass-rate difference contains zero, so this data does not say one arm is better than the other — which is a statement about the corpus as much as about the arms.

**And it could not have said otherwise**: 3 task(s) disagreed, and exact McNemar needs 6 before an all-one-way split reaches p < 0.05. This corpus is too small for the question, not the models too close.

| Test | Statistic | Reading |
| --- | --- | --- |
| Pass-rate difference | +0.188 | 95% interval [+0.000, +0.375], 16 tasks |
| McNemar (exact) | p = 0.250 | 3 task(s) `flash` solved alone, 0 `glm` |
```

Read the verdict paragraph carefully, because it does two things at once. It says the two arms cannot be told apart, and it says the corpus was too small to have told them apart: {{num:m7_discordant}} task(s) disagreed where {{num:m7_needed}} were needed, giving {{num:m7_p}} on a difference whose interval reaches {{num:m7_diff_interval}}. The per-arm solved counts that make this verdict unsurprising are {{num:m7_flash_solved}} for `flash` and {{num:m7_glm_solved}} for `glm`, and both are printed in the companion's rendered report for the same run.

What the paired test actually computes is two things at once, and it is worth naming them before trusting the verdict. McNemar's exact test looks only at the tasks where the two arms disagree, and asks whether that many disagreements in one direction is plausible by chance; the bootstrap puts an interval on the pass-rate difference by resampling tasks, not attempts, because repetitions of one task are correlated. One test can say "the disagreements lean" while the other says "the interval still includes zero", and the tool prints both so that a disagreement between them is visible instead of averaged away.

One phrase to avoid reading loosely: "indistinguishable" here is a statement about this corpus. Chapter 27 separates the three meanings of a flat table — no difference, too small to say, broken configuration — and this output is the second one, printed so that a reader cannot mistake it for the first.

**Named failure mode — reading "indistinguishable" as "equal".** Symptom: a sentence like "the two models perform the same" appears next to a test whose own output names the sample size that could not support it. The fix is to quote the threshold line with the verdict, every time: three disagreed, six were needed.

### Point 4 · Count the headroom

The second command answers a question about the corpus rather than about the arms. The merged report holds both arms over sixteen tasks; ask how many tasks each arm failed to solve in every repetition:

```bash
python3 -m heval headroom reports/m7-2026-11-24/merged.json
```

```
Headroom: tasks the arm did not solve in every repetition. The floor shown is **3**; report only — see `readiness()` for the gate.

| Arm | Headroom | Total | Verdict |
| --- | --- | --- | --- |
| `flash` | 0 | 16 | **too saturated** |
| `glm` | 3 | 16 | enough |

`glm` headroom tasks: `bowling`, `connect`, `palindrome-products` — defeated by final, timeout.

  Of those, 2 were defeated by a budget or a harness failure alone (`connect`, `palindrome-products`): the agent ran out, which is a statement about the budget.

  **1 were answered wrongly** (`bowling`): the run reached `final`, so the agent believed it was done. That is the only failure class that is evidence about capability rather than about a limit.
```

Two things to notice before the numbers. First, the command exited with status 1, not 0: an arm below the floor of three made it refuse to call the run ready. That is a refusal about readiness, not a crash — and a reader who never looks at exit codes would miss that the tool had an opinion. The symptom is a script that reads only the table: it sees `glm` at 3 of 16 and records the run as ready while the tool refused. Second, headroom is one-directional: `flash` reports {{num:m7_headroom_flash}} and `glm` reports {{num:m7_headroom_glm}}. A saturated arm says nothing about whether the corpus can discriminate; it says this arm solved everything on it. The three tasks that defeat `glm` are {{num:m7_headroom_tasks}} — one wrong answer, two runs that ran out.

Notice whose question headroom answers. It was introduced by the corpus's owner to ask whether any task can defeat the default agent at all — a good question about a corpus, and a different one from whether the corpus can separate two arms. The book keeps the two apart on purpose: a corpus on which the reference arm is saturated (headroom zero for that arm) can still have discriminating power against a weaker arm, because the weaker arm's failures are not counted anywhere in the reference arm's number.

**Named failure mode — reading headroom as a capability score.** Symptom: a zero headroom printed beside an arm is quoted as "the arm is stronger", or a headroom of three as "the corpus is hard". Headroom counts tasks relative to one arm; the fix is to read it with the arm named, and with the failure kinds printed beside it.

### Point 5 · Recompute without those commands

Both commands above are trusting `heval`'s own rendering. The book's own arithmetic does not: it reads the same JSON and recomputes from the rows, with code you can read in one sitting. For the headroom question:

```bash
python3 -m booklab.headroom reports/m7-2026-11-24/merged.json
```

```
arm flash: headroom 0 of 16 (too saturated)
arm glm: headroom 3 of 16 (enough)
  glm headroom tasks: `bowling` (final), `connect` (timeout), `palindrome-products` (timeout)
summary: flash 0/16 · glm 3/16
```

Same counts, same tasks, and a check against the merged report's configuration block: if the rows and the block disagreed, the command would print a `MISMATCH` line and exit non-zero. Chapter 1's `booklab.recount` does the same for the other report.

Try the failure yourself if you want to see the value of this check. Copy a report, flip one row's `pass` field, and re-run the recount: the per-arm counts move, the configuration block no longer matches, and the command exits non-zero with the mismatch named. A renderer that prints whatever it is handed would keep printing a clean table.

This is the independence that makes the pair worth having. A tool and a book that agree because the book imported the tool prove nothing; a book that recomputes the same number from the same rows with its own small program has tested the rows. When the two disagree, one of them is wrong and the disagreement is the most informative thing on the screen.

**Named failure mode — a check that only echoes the tool.** Symptom: two outputs that are identical because one was copied from the other, and nothing that would notice a row being wrong in both. The fix is one re-derivation written against the raw rows, with its own assertion and its own exit code.

### Point 6 · What needs more than the companion

Two things in `heval` cannot run on committed JSON alone, and it is worth knowing exactly which, so that "offline" is a claim you can check rather than a mood:

| Command | What it additionally needs | When the book uses it |
|---|---|---|
| `heval run` | a corpus directory and, for a real arm, a model route and key | optional; Appendix C |
| `heval verify` and `heval repro --reference` | the reference baseline in TinyCode's `eval/` | optional; Appendix C |

Everything else — `paired`, `headroom`, `render --out`, `project`, `compare` on two reports of the same arm, and the whole offline suite — reads files that are already in the checkout. If your shell exports a `PYTHONPATH` from another interpreter, prefix the commands with `env -u PYTHONPATH`; it is the single most common reason a healthy checkout looks broken.

And this is the rule the chapter leaves you with. A number you have re-run is yours to quote; a number you have only read is a quotation, and the difference shows up the first time a report is regenerated and something moves. Chapter 30 turns the habit into an audit: six checks that tell you what an evaluation did not measure.

## Self-check

1. Which of the three commands in this chapter can run on a laptop with no network, and what does each of them need?
2. `heval headroom` exits 1 on the merged report. Is that a failure of the command or a verdict about the run?
3. Why does the book keep its own `booklab` recomputation if `heval` already prints the same counts?

## How this chapter connects

Chapter 1 used the flat matrix and the threshold; this chapter gave you the commands to reproduce both. From here the book goes back to the theory: chapter 3 derives the five statistical ideas every later chapter borrows, and chapter 4 asks what exactly "solved" is a measurement of.

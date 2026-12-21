<!-- status: review -->
<!-- evidence: D -->

# Appendix C — Command Reference

This page is a reference, not a lab. It lists the commands of the companion repository (`../agent-harness-eval`, pinned at the commit in `facts/pins.toml`) and the modules this book wrote for itself, and for each one says what it answers, what it needs on disk, and what it writes. It introduces no measured number of its own; the argument for running a command rather than quoting it is made once, in chapter 2.

The companion has one entry point, `python3 -m heval`. Its `--help` output is the contract for the names and the one-line questions:

```
usage: heval [-h]
             {run,render,project,verify,compare,headroom,paired,repro} ...

Harness evaluation

positional arguments:
  {run,render,project,verify,compare,headroom,paired,repro}
    run                 run one or more arms over a corpus
    render              re-derive a report from a stored baseline
    project             project a report back to a baseline
    verify              check a report's round trip against its baseline
    compare             compare two reports under the pre-registered rule
    headroom            how many tasks separate anything, per arm
    paired              paired tests across two arms, with a verdict
    repro               config drift and repeat stability

options:
  -h, --help            show this help message and exit
```

## What each command answers

| Command | Question it answers | Needs | Reads committed reports only? | Writes |
|---|---|---|---|---|
| `heval run` | What does this arm — or this set of arms — score on this corpus? | the corpus directory, the harness binary, and a model route and key for any real arm; the default `tinycode` adapter drives a TinyCode clone. Not offline. | no | `report.json` in `--out`; `--dry-run` prints the resolved plan and writes nothing |
| `heval render` | What report does a stored baseline (or a stored report) re-derive to? | a `baseline.json` or a `report.json` already on disk | yes — a file on disk, never a live run | `report.json` and `report.md` in `--out` |
| `heval project` | What does this report look like projected back to the baseline's shape? | a `report.json` | yes | a baseline JSON, to `--out` or stdout |
| `heval verify` | Does `report.json` project back to `baseline.json` with nothing left over? | the original `baseline.json` — TinyCode's `eval/baseline.json`, so a TinyCode clone — and the report built from it | no — it needs the reference baseline | nothing; it prints `0 differences` or the list of them and exits non-zero on any difference |
| `heval compare` | Did this configuration regress (or improve) between two runs of it, under the rule fixed before the data? | two reports sharing a configuration name | yes | `compare.md` and `compare.json` in `--out`, or the markdown on stdout; exits non-zero on a regression |
| `heval headroom` | How many tasks can separate anything for this arm, and which ones defeat it? | a `report.json` or `baseline.json`; the floor defaults to 3 (`--min`) | yes | `headroom.md` in `--out`, or stdout; exits non-zero when an arm is below the floor |
| `heval paired` | Do these two arms differ on this corpus — and could the corpus have said so? | two single-arm reports | yes | `paired.md` and `paired.json` in `--out`, or stdout |
| `heval repro` | Has this run's configuration drifted from a reference, and do its repetitions agree? | a `report.json`; `--reference` adds a second report to diff settings against | yes — one report, or two with `--reference` | `repro.md` and `repro.json` in `--out`, or stdout; exits non-zero on drift or an unstable arm |

The table falls into two halves, and the division is the point. The **offline half** — `compare`, `headroom`, `paired`, and `repro` (with or without `--reference`: it only reads committed report JSON) — reads committed report JSON and nothing else: no model, no key, no network. It runs on a laptop, and it is the half the book's chapters and labs quote. The **optional half** — `run` and `verify` only — needs more than the checkout: `run` needs a corpus and a live harness with a model route and key, and `verify` needs `baseline.json` — the committed one is TinyCode's `eval/baseline.json`, so a TinyCode clone.

One house rule follows from that split: the optional half is never a chapter's only lab. A chapter's lab under `labs/<slug>/` reads committed files, so `bash scripts/verify.sh` can run every lab on a machine with no credentials; a run the reader wants to repeat with their own key is an appendix exercise, not the chapter's proof. Chapter 2 makes that case and names the one prefix that fixes the most common failure: `env -u PYTHONPATH`.

## The book's own modules

`booklab/` is the book's arithmetic: small standard-library programs that recompute what a chapter claims from the companion's committed rows, and exit non-zero on a mismatch. Each runs as `python3 -m booklab.<module>` from the book's root. The table gives what each module is for and the chapters that paste its printed output.

| Module | One-line purpose | Chapters that paste its output |
|---|---|---|
| `adapters` | Read the two adapters side by side, and the two harnesses' cost rows | 26 |
| `batches` | Check a merged report against the batch files it names, row by row | 22 |
| `cost` | Cost per solved task from the rows, by arm and by tier, and the gap between the two definitions | 17 |
| `headroom` | Headroom re-derived from a merged report's per-attempt rows | 2, 6 |
| `latency` | An arm's model calls aggregated by outcome class — whose latency is it? | 29 |
| `mcnemar_table` | Exact McNemar's test from the binomial tail, as a ladder of discordant counts | 1, 10 |
| `milestones` | The companion's milestone states recounted from its own `PLAN.md` | 25 |
| `power` | Corpus arithmetic: how many tasks a paired test needs at a given discordance rate | 23 |
| `prob` | The statistical ideas chapter 3 needs, computed on one small example | 3 |
| `rates` | The three rates a report carries, recomputed from its per-attempt rows | 16 |
| `record` | A TinyCode trajectory projected into the harness-neutral Attempt record | 13 |
| `recount` | A report's headline counts recomputed from its per-attempt rows and checked against its configuration block | 1, 6 |
| `reliability` | The within-task and between-task shares of a binary outcome's variance | 5 |
| `resample` | More resamples sharpen an interval; more repetitions add no unit of evidence | 24 |
| `sixdim` | The six-dimension table filled from one committed report's rows, with silence printed as "not measured" | 20 |
| `variance` | Variance components of a small balanced table: model, harness, task, interaction | 7 |
| `wilson` | Wilson's score interval, and a percentile bootstrap over tasks against over attempts | 8 |

One module sits beside these and is not a lab: `booklab.companion` is the path helper. It locates the pinned checkout (`AGENT_HARNESS_EVAL`, default `../agent-harness-eval`) and loads one of its reports, so the book reads the companion's committed files instead of copying them. `__init__.py` carries the package docstring and prints nothing.

## Labs live next to their chapters

A lab is not a command in the table above. Labs live next to chapters under `labs/<slug>/`: each chapter's header declares its own (`<!-- lab: labs/NN-slug/labN_name.py -->`), the script runs with no arguments or the one its chapter names, prints the numbers the chapter claims, and exits non-zero on a mismatch. A chapter with a paper exercise declares `labs/<slug>/NO_CODE.md` in place of a script — chapters 4, 21 and 30. `bash scripts/verify.sh` runs every lab and takes its exit code as the verdict. Appendix C lists commands, not labs: for the exercise a chapter asks you to do, read that chapter's header line and the files under `labs/<slug>/`.

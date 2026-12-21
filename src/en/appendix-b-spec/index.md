<!-- status: review -->
<!-- evidence: D -->

# Appendix B — The Three Contracts

## Why this appendix exists

Chapters 13, 14 and 19 work through the three contracts an evaluation rests on — the task, the attempt and the report — but they do not own them. The specification lives in the companion repository, in `spec/task.md`, `spec/record.md` and `spec/report.md`, pinned at commit `87c4dc8` (see `facts/pins.toml`). Those three files are the only source of truth; this appendix is a map to them, not a second copy.

The summaries live here rather than in the chapters for the same reason a corpus is read in place: two copies of a contract drift, and the copy nobody edits is the one that goes stale. A chapter that restated the schema would become a competing definition the day a field was added. So the chapters argue, the spec defines, and this page points: what each contract fixes, the fields it carries, and the rules that are easy to lose. Where this page and a spec file disagree, the spec file wins.

## The three contracts

| Contract | Spec file | What it fixes | Minimum fields |
| --- | --- | --- | --- |
| Task | `spec/task.md` | the object an attempt is an attempt at: its prompt, its work copy, its verdict | `id`, `prompt`, `source`, `grade.command` |
| Attempt | `spec/record.md` | one try, recorded in a vocabulary no harness owns | `spec`, `task`, `arm`, `rep`, `harness`, `grade` |
| Report | `spec/report.md` | what a person reads and what a later run is compared against | `configurations`, `results`, `stats` |

## Task — `spec/task.md`

A task is one directory; everything in it is either a file or a value derived from one.

- `id` — unique in the corpus; the directory name by default
- `prompt` — exactly the text handed to the harness; no templating, no suffix
- `source` — how the work copy is materialised: `copy` (`from`, `exclude`) or `git-archive` (`repo`, `base`, with no `.git` in the tree)
- `grade.command` — a shell command run inside the work copy from its root; exit 0 means solved
- `grade.timeout_s` — wall clock for the grade command, default 300
- `tier` — the declared difficulty rung; an expectation, never a measurement
- `hidden` — files copied in after the attempt and before grading, from `commit` or `from`
- `reference` — the smallest change the suite accepts, used by minimality rubrics
- `expect.solve` — whether a correct harness should solve it; `false` marks a task that must be refused (the Python dataclass field is named `expect_solve`)
- `tags` — free-form strings, never interpreted

The rules that carry the contract: the grade command is deterministic for a fixed tree, uses no network, and never reads the harness's report; the hidden tests compile against the base tree; the reference solution lives outside the task directory; and a corpus stays with its owner and is read in place.

## Attempt — `spec/record.md`

One attempt is one trip through the loop, in a vocabulary no harness owns. A harness adapter's whole job is to fill this in.

- `spec` — integer schema version; a reader meeting a higher value refuses
- `task`, `arm`, `rep` — what was run: task, arm, repetition index
- `harness` — `name`, `binary_sha256`, `revision`
- `model.requested`, `model.served` — the planned route, and the routes that actually answered; an empty `served` means not recorded, never "the requested model served it"
- `started_at`, `duration_s`
- `exit` — `{code}`, the harness process's exit code
- `outcome` — `stop`, `steps`, `tokens`, `cost`
- `llm_calls[]` — `step`, `duration_ms`, `ttft_ms`, `outcome` (`final` / `tool_calls` / `empty`), `tokens`, `route`
- `tool_calls[]` — `step`, `call`, `tool`, `args`, `result`, `duration_ms`, `status` (`ok` / `error` / `refused` / `blocked` / `denied` / `timeout`)
- `failovers[]` — `step`, `from`, `to`, `reason`
- `grade` — `command`, `exit_code`, `solved`, `tampered`
- `stdout` — digest and character count of the grader's output
- `trajectory` — path and digest of the raw file
- `extra` — harness-specific blocks, no meaning promised

Rules:

- **Absent is not zero.** `ttft_ms` is absent, not zero, when nothing streamed; an unknown cost is not free; a missing value is `null` or absent, never a default that reads as a measurement.
- **`stop` is not a verdict.** `outcome.stop` is one of `final`, `budget`, `step_limit`, `blocked`, `timeout`, `error`, `cancelled`. `final` and `error` are opposite kinds of event; neither `stop` nor `grade.solved` is derived from the other.
- **`grade` is computed outside the harness**, by running `grade.command` in the work copy; the tree is hashed before and after, so a weakened test is `tampered`, and a pass bought that way is not a pass.
- One attempt gets one fresh work copy and one fresh state directory; the raw trajectory is kept and hashed.

## Report — `spec/report.md`

A report is what a person reads and what a later run is compared against. `spec/report.md` makes it a strict superset of the harness's baseline and requires that dropping the new fields projects back to that baseline.

- `generated_at`, `spec`, `harness`, `knobs` — every knob that changes a number
- `reps`, `runs`, `models`
- `configurations` — per-arm blocks: `name`, `mode`, `tasks[]`, `tiers[]`, `solved`, `task_count`, `passes`, `runs`, `agreement`, `median_steps`, `median_tokens`, `tokens_per_solved`, `stops`, `tools`, `missing_records`, `pass_at_k`, `pass_hat_k`, `ci`, `latency`, `coverage`
- `results[]` — one entry per attempt; `pass` mirrors `grade.solved`, `tests_modified` mirrors `grade.tampered`, plus event-level fields
- `stats` — `pass_at_k`, `pass_hat_k`, `ci`, `latency`, `pareto`
- `coverage` — declared versus used versus never-called tools, per arm
- `failure_classes` — per attempt, from the closed list
- pass-through fields: `verdict`, `gradient`, `headroom`, `difficulty`, `ab`, `regression`

Rules:

- **Aggregates are recomputed from the rows, never averaged.** `pass@k` (at least one) and `pass^k` (all k) are both reported and neither is derived from the other; k beyond the available attempts is `null`, not 0.
- An interval clusters on the task, not the attempt; `agreement` stays the fraction of tasks whose repetitions agreed, and an interval never replaces it.
- A report carries no rate without its attempt count, no number without its knobs, no cost with `unknown` folded into zero, no verdict derived from `stop`, and no cross-version comparison.
- A higher `spec` is refused, not best-effort; two reports with different `knobs` are not comparable.

## If you change one thing

| If you change | What else must change | Worked through in |
| --- | --- | --- |
| `grade.command` | `grade.timeout_s`, the `hidden` tests and `reference`, the tamper patterns, and every `results[]` row carrying `solved` and `tampered`; earlier reports stop being comparable | Chapter 14, Chapter 19 |
| `stop` vocabulary | the record `spec` version (a breaking change), every adapter's projection, the report's `stops` summary, and the failure classes built from it | Chapter 13 |
| `outcome` fields | the record `spec` version, the `results[]` row shape, the per-configuration medians and cost figures, and the Pareto block | Chapter 13 |
| aggregate rules | the `stats` block, `agreement`, per-configuration rates, and every claim made from them; recompute from the `results[]` rows rather than re-rounding a total | Chapter 13, and the rates of Chapter 16 |

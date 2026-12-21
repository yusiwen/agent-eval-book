<!-- status: draft -->
<!-- evidence: D -->
<!-- lab: labs/14-one-task/lab14_taskdir.py -->

# Chapter 14 — One Task, and the Corpus That Owns It

> **Thesis**: A task's minimum contract is three things — the prompt handed to the harness, the command whose exit code is the verdict, and the work copy the attempt runs in — and the corpus those tasks belong to is read where its owner keeps it, because a copy inside the evaluation repository is a second truth that drifts from the first.
>
> **Deliverable**: the field list of a task record, the two source kinds a corpus entry can name, the read-only loader's three functions and the refusals it raises, and a runnable lab that writes one task into a scratch directory, loads it, and watches the loader reject a task with no prompt.

## What this chapter is about

Chapter 13 recorded one attempt and called it the atom of the measurement. This chapter is about the thing the attempt is an attempt at. A report row says a task called `expr-eval` was solved; the sentence only means something if `expr-eval` is a fixed object with a fixed prompt, a fixed tree and a fixed verdict, and if the same object is what the second arm ran on the following day.

People who start measuring an agent usually skip this. They have a directory of exercises, a script that drops the agent into it, and a test command it runs afterwards, and that is enough to produce numbers. It is not enough to produce numbers that mean anything across two arms, two weeks or two machines, because nothing in that setup pins what the task is. The task is the smallest place where the pinning can be made to hold, so it is worth a chapter on a record that contains no code.

The claim fits in one sentence: a task's minimum contract is a prompt, a grade command and a budget, and a corpus stays with its owner and is read in place. The six points below unpack the three parts of that sentence, then show the two ways people lose them — they hand the agent its own metadata, and they copy the corpus into their own repository until there are two of it.

- [ ] A task's minimum contract
- [ ] Two source kinds, and where the hidden files come from
- [ ] The corpus stays with its owner
- [ ] The loader is read-only
- [ ] Write one task and load it
- [ ] Two counter-examples and their fix

### Point 1 · A task's minimum contract

A task is a directory. The companion's contract, `spec/task.md`, says what that directory has to make available: four required fields (`id`, `prompt`, `source`, `grade`) and five optional ones (`tier`, `hidden`, `reference`, `expect_solve`, `tags`). Everything in a task record is either a file in the directory or a value derived from one. There is no place in it for a judgement, a note or a per-run adjustment.

Three of those fields are the minimum contract: the prompt the harness is handed, the grade command whose exit code is the verdict, and the source from which the work copy is made. The fourth required field, `id`, is the name a report row is keyed by; the budget is not a separate field at all — it travels with the grade.

| Field | Required | What it settles |
|---|---|---|
| `id` | yes | the name a report row is keyed by; unique in the corpus, the directory name by default |
| `prompt` | yes | exactly the text handed to the harness — no templating, no suffix |
| `source` | yes | how the work copy is materialised: `copy` or `git-archive` |
| `grade` | yes | the shell command run inside the work copy, and its wall-clock budget; exit 0 means solved |
| `tier` | no | the declared difficulty rung — an expectation, never a measurement |
| `hidden` | no | files copied in after the attempt and before grading |
| `reference` | no | the smallest change the suite accepts; read by a minimality rubric, never by the grade |
| `expect_solve` | no | whether a correct harness should solve it; `false` marks a task that must be refused |
| `tags` | no | free-form strings; the loader never interprets them |

Two rows in that table are doing more work than they look like. The grade is a command plus a budget — a `Grade` carries `command` and `timeout_s` — because a grade that hangs is a fact about the task's size, not about the answer; if the budget lived in the harness instead of in the task, two arms with different timeouts would be running two different tasks. And the prompt is the text that was handed over, verbatim: the moment a template fills in a name, or a suffix adds "make the tests pass", the record stops describing what the agent saw.

The rule that follows from these fields is that a task is defined by its command, not by its description. The prompt asks; the grade decides. A test suite that a person has to read and interpret is a judge, and a judge is a separate tier with its own calibration — the `grade` field exists so that most tasks never need one.

**Named failure mode — a task whose verdict is a paragraph.** Symptom: two readers disagree about whether a run solved a task, and they are arguing about what the prompt asked for. The fix is one shell command, run inside the work copy from its root, whose exit code is the entire verdict — deterministic for a fixed tree, no network, and never read from the harness's own report.

### Point 2 · Two source kinds, and where the hidden files come from

`source` says how the work copy is produced, and there are only two kinds, both cheap.

| Source kind | Fields | The tree the agent gets |
|---|---|---|
| `copy` | `from_dir`, `exclude` | the task's own directory, minus the names in `exclude` |
| `git-archive` | `repo`, `base` | the tree at `base`, with no `.git` in it |

The `copy` kind is for a task that ships its own tree. Its `exclude` list is the part worth reading carefully, because it is not decoration: in TinyCode's module tasks `PROMPT` is the prompt and `TIER` is the tier, so a copy that does not exclude them hands the agent its own instructions and its own difficulty label. The loader sets that list itself — the lab prints `{{num:task14_exclude}}` — and its source comment gives the reason in one line: these files describe the task, they do not belong to it.

`git-archive` is for a task that has to be found rather than handed over. It materialises a commit of a real repository at run time, and the property that makes the task real is negative: the resulting tree carries no `.git`, so the fix commit is not reachable from inside the work copy. An agent that can `git log` its way to the answer is not solving the task.

Hidden files come from one of two places, and which one is a fact about the task rather than a preference of the loader. A test written for a behaviour that no fix commit carries lives in the corpus itself and is named by `src`; the common case for a repository task is the fix's own tests, named by `commit` plus the `repo` to read them from. Naming both, or naming neither, is an error, because a hidden file with two possible bodies is one whose content depends on load order.

**Named failure mode — a work copy that carries the answer.** Symptom: the arm solves almost everything, and the work copy turns out to contain the reference solution. In the polyglot exercises the exclusion list withholds `.meta` as well as `.docs`, because `.meta/example.go` is the answer; in TinyCode the reference lives outside the task directory, in `eval/_solutions/`. The fix is to keep the answer out of the tree and to inspect the tree the agent was copied, not the directory it was copied from.

### Point 3 · The corpus stays with its owner

A corpus is data with an owner: a repository upstream, a benchmark somebody else maintains, a directory its author keeps. The companion does not own one. It owns the schema a corpus has to satisfy, takes a corpus path on the command line, and reads that path in place.

Two corpora appear in this book and both follow the rule. The polyglot set is downloaded, not committed: {{num:corpora_polyglot}} Go exercises go into a `corpora/` directory that `.gitignore` excludes, with a README beside it explaining the download; each exercise carries a starter, a suite that is the specification, the upstream instructions and a reference `example.go`. TinyCode is not in the companion at all — its corpus lives in that repository and is read where it sits. The companion's README gives the reason in one sentence: a copy would create two corpora and two truths, and the first thing to drift would be the one nobody re-reads.

The reason is not tidiness; it is that a copied corpus changes the claim a result makes. A run against a copy is a run against a snapshot: when the benchmark's author edits a test, the snapshot keeps the old one, the numbers stay reproducible, and they stop being about the benchmark. Reading in place keeps the pointer honest — a run's record names a directory and the commit that directory sat at — and it makes the corpus's own history the thing that explains a moving number.

**Named failure mode — a corpus that moves under a run.** Symptom: the same task id and the same arm score differently two weeks apart, and nobody can say which version of the task was read. The fix is to record the corpus path and the commit it sat at in the run's configuration, and to read in place, so that the record points at one version instead of promising a snapshot.

### Point 4 · The loader is read-only

The companion's TinyCode loader has three entry points: `load_module_task` for a single `tasks/<name>/` directory, `load_repo_task` for a `repo-tasks/<name>/` entry carrying a `TASK` file, and `load_corpus` for a whole eval directory, module tasks before repository tasks. None of them writes anything. The module docstring states the reason in a form worth quoting: a corpus that `heval` could write into would be a corpus `heval` could quietly improve, and then the numbers would measure the improvement.

Read-only is expressed as refusals rather than repairs. A directory with no `PROMPT` raises `CorpusError`; a `TIER` that is not an integer raises; a `TASK` line that is not `key: value` raises; a `TASK` file with no `base` or no `packages` raises; a `hidden` name with neither a local file nor a fix commit raises; an eval directory with neither `tasks/` nor `repo-tasks/` raises; a corpus that yields no tasks raises. Unknown keys in a `TASK` file are kept rather than dropped, because a corpus may grow a field before the loader has heard of it, and dropping it silently is how a measurement loses an input.

In the companion the rule shows up in `.gitignore` as well: `corpora/*` is ignored with only its `README.md` excepted, so the downloaded exercises cannot be committed by accident, and the one file that does get committed is the one that says where they came from. Two files, two jobs: the README is documentation, the ignored directory is data.

**Named failure mode — a loader that repairs the corpus.** Symptom: the directory on disk is no longer what you downloaded, and the tool is what changed it. A loader that normalises a `TASK` file in place, or fills a missing field with a default, turns a corpus defect into a silent fact. The fix is to refuse with an error and let the corpus's owner commit the repair, so that the change has a commit, a diff and a reason.

### Point 5 · Write one task and load it

The lab for this chapter does the smallest possible version of the whole contract: it makes a scratch directory, writes a one-task corpus into it, loads it through the companion's loader, and checks what came back.

```bash
python3 labs/14-one-task/lab14_taskdir.py
```

```
loaded id=demo tier=1 grade='go test ./...'
source kind=copy exclude=PROMPT,TIER
corpus tasks: 1 (demo)
missing PROMPT -> CorpusError
lab14: ok
```

Read the transcript line by line, because each line is a claim from the sections above. The first is the record after loading: its id, the tier it read out of `TIER`, and the grade command, `{{num:task14_grade}}`. The second is how the work copy would be made and which names are withheld from it, `{{num:task14_exclude}}` — the loader's own choice, not the lab's. The third is `load_corpus` over the same directory, `{{num:task14_corpus}}`: a corpus of one is still a corpus, and the count is printed so that a count can be checked. The fourth is the refusal: `PROMPT` is deleted and the loader is called again, and it answers `missing PROMPT {{num:task14_refuse}}` rather than loading a task that has nothing to say to the agent.

Two things about the lab are worth copying into your own. It asserts before it prints and exits non-zero on any mismatch — id, tier, grade command, exclusion list and task count are each checked — so a loader that began accepting a promptless task would break the lab rather than the claim. And it deletes `PROMPT` only inside a temporary directory: the loader never writes, so the only way to exercise the refusal is to hand it a directory that is missing the file, and the lab may break that directory because the lab made it.

**Named failure mode — the corpus that loads fewer tasks than you think.** Symptom: a run covers fewer tasks than the corpus has directories, and the report still looks complete. `load_corpus` walks `tasks/` and skips an entry whose `PROMPT` is absent, while `load_module_task` on that same entry raises; the skip is what makes a corpus tolerant of a stray directory, and the count is what makes the skip visible. The fix is to compare the number of loaded tasks with the directory listing before spending tokens — the one assertion in the lab that a reader should keep.

### Point 6 · Two counter-examples and their fix

The two ways of losing the contract are small, and both are easy to do on purpose.

The first is handing the agent its own metadata. Leaving `PROMPT` in the work copy gives the agent the exact text that was supposed to be its instruction, in a file it can re-read whenever it likes; leaving `TIER` gives it its own difficulty label. Neither makes the agent better at the task as asked — they make the run a measurement of something else, and the second is the worse of the two, because a label is an expectation the agent can read while it works. The polyglot exercises carry the same exposure in two more shapes: `.docs` holds the benchmark author's instructions and `.meta` holds the reference solution, so the loader withholds both and substitutes a short prompt that says only what the task is. Withholding those files is a deliberate change to the task and not to its difficulty: the tests, the starter and the grade stay exactly as they were.

The second is copying the corpus into the evaluation repository. The copy is convenient — one checkout, one CI job, no path to configure — and it creates a second truth. From that day there are two versions of every task, the upstream one and the copy; a fix upstream reaches the copy when somebody remembers; and the copy is the one nobody re-reads, so the drift is discovered by a number that stops matching, if it is discovered at all. The companion's answer is the gitignore line and the README that says where the data came from.

The fix has three parts, and they are worth stating as rules. Exclude the metadata from the work copy — `PROMPT` and `TIER` for a module task, `.docs` and `.meta` for a polyglot exercise — and keep the reference solution outside the task directory. Read the corpus where its owner keeps it, with the path passed in and a loader that cannot write. Pin the corpus version: record which directory and which commit a run read, so that a number can be traced back to the bytes that produced it. A task record that cannot name its work copy and its withheld files is not yet a task, and a corpus that lives in two places has already lost the argument about which one is the benchmark.

**Named failure mode — two copies of the corpus, one truth.** Symptom: an upstream change does not appear in your results, or appears and surprises you, and the two trees differ in a file nobody diffed. The fix is one copy, read in place, with a commit recorded beside the run — and if a copy is unavoidable, a check that diffs it against its source before the run starts.

## Self-check

1. Why are `PROMPT` and `TIER` on the exclusion list rather than deleted from the corpus directory?
2. A `copy` task ships a reference solution inside the directory it copies. What has to change in the record, and what happens to the score if nothing does?
3. `load_module_task` refuses a directory with no prompt, while `load_corpus` skips it. Why are both behaviours defensible, and what check makes the skip visible?

## How this chapter connects

Chapter 13 recorded one attempt in a neutral vocabulary; this chapter gave that attempt the object it is an attempt at — a task record with a prompt, a command and a source — and the corpus that owns it, read in place. Chapter 22 arranges these tasks into a matrix of arms and repetitions, chapter 23 works the arithmetic of how many tasks a question needs, and chapter 25 takes up the milestones a corpus declares about itself in `tier` and `expect_solve`, and what it means when a measurement disagrees.

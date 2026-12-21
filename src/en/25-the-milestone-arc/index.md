<!-- status: done -->
<!-- evidence: M -->
<!-- lab: labs/25-the-milestone-arc/lab25_milestones.py -->

# Chapter 25 — One Project, Nine Milestones: The Whole Run Read Back

> **Thesis**: A milestone's state may change only when its acceptance command passes. A "done" that lives only in prose is not a state, and a count carried forward from the last edit is a claim you re-run before you commit it.
>
> **Deliverable**: one command that recomputes the companion's status table, its day total and its evidence directories from the files on disk, and the rule that decides when a row is allowed to say **Done**.

## What this chapter is about

Every chapter so far has taken one measurement apart: one table, one report, one interval, one corpus. This one turns the same discipline on the project that produced them. The companion repository `agent-harness-eval` was built from an empty directory into a published tool, step by step, and the steps are written down in a single file — `PLAN.md` — that a reader can take in at one sitting. The question that file has to answer is not "what did you build". It is the harder question: how do you know a step is finished?

A status table looks like the least controversial artefact in engineering: a column of milestones, a column of states, a column of days. That is why it deserves a chapter. A column called State is usually an adjective somebody typed when they felt finished, and when the feeling changes the table changes with it, silently, with no run to point at. The claim here is narrow and refutable: a state is a verdict that an acceptance command printed, and a row may only say it once that command has passed, with the date and the evidence beside it. The companion's run is small enough to test the claim from the top — {{num:ms_count}} milestones, {{num:ms_days}} days summed, every one of them closed — and, unusually, `PLAN.md` records the moments when its own arithmetic was wrong.

Point 1 reads the state table as a set of verdicts; point 2 does the arithmetic the file tells you to do instead of trusting it; point 3 opens the acceptance lines of the rows that could have gone either way; point 4 counts what is on disk; point 5 follows dates and commits into the log; point 6 is the counter-example.

- [ ] The state table: a verdict per row
- [ ] The recompute lines, and the history they record
- [ ] Acceptance lines carry evidence
- [ ] The artefacts on disk, recounted
- [ ] Traceability: date, commit, what changed and why
- [ ] A done in prose, and a count carried forward

### Point 1 · The state table: a verdict per row

The file opens with the table below, with the evidence written into the State cell — State is a verdict, and the verdict is only meaningful with its evidence beside it.

| Milestone | What it is | Days | State |
|---|---|---|---|
| **M-spec** | the three contracts: `spec/task.md`, `spec/record.md`, `spec/report.md` | 2 | **Done** — 2026-11-19, commit `8be0905`; the JSON blocks in `spec/` parse |
| **M0** | contract, TinyCode adapter, offline fixture gate | 4 | **Done** — 2026-11-19, commit `3c1ecb1` plus the mode fix; one live attempt reaches `stop=final` |
| **M1** | command grader, and alignment with `baseline.json` | 4 | **Done** — 2026-11-19; the alignment check prints 0 differences over {{num:ms_m1_attempts}} attempts |
| **M2** | statistics: `pass@k`, `pass^k`, task-clustered interval, Pareto | 4 | **Done** — 2026-11-19; the `pass@k` section diffs byte-identical to the reference |
| **M3** | `report.json` / `report.md`, and `compare` | 3 | **Done** — 2026-11-19; the projection round trip is an empty diff |
| **M4** | variants, and the model axis (re-measured 2026-11-21, PLAN log) | 3 | **Done** — 2026-11-19; the axis is flat, and the corpus is why |
| **M5** | a second adapter, to prove nothing is TinyCode-shaped | 5 | **Done** — 2026-11-22; OpenCode in the same table, and the assumptions it caught |
| **M6** | corpus headroom: tasks that defeat the reference arm | 3 | **Done** — 2026-11-21; headroom above the floor, with wrong answers among the failures |
| **M7** | a cross-vendor arm, on a corpus that is not TinyCode's | 2 | **Done** — 2026-11-24; `paired` returns a verdict, and the verdict is about the corpus |

{{figure:15}}

Figure 15 draws the nine milestones as one arc with their acceptance gates. Read a row aloud and notice how much has to be true for it: "M1 — done on 2026-11-19, the alignment check prints 0 differences over {{num:ms_m1_attempts}} attempts." Ask what would flip it: one difference, and the row goes back to open, and the file is explicit that the project stops there. An abstraction that cannot reproduce a known number is wrong, and no later statistics milestone repairs an abstraction. A real state column is not a summary of effort; it is a switch with a condition attached.

The Days column says something different; the lab below sums it to {{num:ms_days}} d. Days are a plan, not a measurement: they record what a milestone was estimated to cost, and their sum is the shape of the calendar rather than the wall clock. M4's first pass alone ran {{num:m4_s1_minutes}} minutes and bought a failure class, not an axis. The matrix of chapter 22 is the part of this run where the measuring was hardest, and it produced a flat answer.

**Named failure mode — a done that lives in prose.** Symptom: a milestone is called complete in a paragraph, a commit message or a chat message, but no command in the repository prints a verdict for it, and a second person cannot recover what "complete" was supposed to mean. Fix: every row names the command that closed it, and the word **Done** is written only after that command's output has been kept in the log. A status column with no command behind it is an opinion column.

### Point 2 · The recompute lines, and the history they record

`PLAN.md` does not ask to be believed. It gives two lines to run instead:

```bash
grep -Ec '^\| \*\*M' PLAN.md          # 9 milestones, M-spec included
grep -Ec '\| \*\*Done\*\*' PLAN.md    # 9 done
```

The first counts rows of the status table; the second counts the word in the State cell of each. Today they print {{num:ms_grep}} and {{num:ms_done}}, which is the same pair the lab recomputes from the parsed table. This is the cheapest possible recompute — no library, no report, no model — and it is still the one people skip, because a count of rows feels like a fact you can see. It is not a fact you can see: it is the result of a pattern, and a pattern is a claim with a scope. The paragraph under those lines in the companion is worth quoting in full, because it is unusual in a way that matters:

> This paragraph was wrong on its first write — `\*{0,2}M` also matched the table header and printed 8. Recorded rather than quietly fixed, because a recompute line that prints the wrong number is exactly the defect `docs/roadmap.md` in TinyCode carried for two months. It was wrong a second time: the two comments read 7 and 1 for a file that printed 8 and 8, and they were left that way through M6. Both lines are now re-run before the file is committed, not carried forward.

Read what the file does there: it records the error rather than editing it out of existence. A wrong count quietly corrected in the history costs the next reader the only evidence of how the count is produced. The defect the quotation names — a roadmap whose arithmetic disagreed with its own file for two months — is the same species: a number nobody re-ran, sitting beside a measured number, looking identical. Note the shape of the failure too: the first pattern was too loose and matched a header, the later comments were too specific, and each was written by someone reading the previous text rather than running the command. Prose is copied forward; commands are not. The fix is procedural — both lines are re-run before the file is committed. Not "be careful". Run it, or do not write it.

**Named failure mode — a comment that describes a command it never ran.** Symptom: a comment states a count, a flag or an output that the command beside it does not produce, and it has been that way long enough to be quoted by someone else. Fix: paste the command and its output side by side, re-run both in the same commit, and delete the comment when it cannot be made to match. Where the history is already wrong, record the correction in the file rather than editing the past away.

### Point 3 · Acceptance lines carry evidence

The word **Done** is the verdict; the acceptance line is what makes it checkable. Three of the rows carry acceptance evidence worth reading closely, because in each case the evidence changed the meaning of the word rather than merely confirming it.

| Milestone | Acceptance evidence | What a failure would have meant |
|---|---|---|
| **M1** | `0 differences over {{num:ms_m1_attempts}} attempts` against the committed `baseline.json`, then revised to config drift plus repeat stability | the abstraction cannot reproduce a committed number; the project stops |
| **M4** | flat: `paired` at p = {{num:m4_paired_p}} after {{num:m4_s1_minutes}} minutes of first pass, re-measured with the configuration the reference uses | the axis was flat because the corpus was saturated, not because the models are equal |
| **M7** | `paired` returns {{num:m7_p}} on a corpus from a different vendor's exercises | a verdict about the corpus, not about the two models being compared |

Start with M1. Its acceptance was a gate from the beginning, and the gate moved during the project: comparing trajectories against the reference could not pass, because the same binary reproduced the committed numbers while the book's own driver produced a range of step counts for one task under one configuration. A gate that cannot pass measures the wrong object. The acceptance was revised to config drift plus repeat stability, and the revision is recorded with its measurements rather than applied quietly. A **Done** whose criterion was revised is still a verdict, provided the reader can see which claim the word attaches to.

M4 is the row that shows why a flat result is not a finished result. Its first pass ran {{num:m4_s1_minutes}} minutes and returned two arms at the same solved count with overlapping intervals; the row was written **Done** because the matrix ran. Then a field nobody had chosen turned up in the arm file, the configuration was compared field by field against the reference, and the verdict on the corpus's only headroom task flipped. Re-measured under the reference configuration the arms are still indistinguishable — p = {{num:m4_paired_p}} — and this time the flat reading is trustworthy and says something about the corpus. What made that visible was not a better statistic but the pairing: `paired` was asked the question the table could not answer.

M7 carries the same sentence to a second corpus: two vendors in one table, a paired verdict returning {{num:m7_p}}, and an acceptance that says in its own words that the verdict is about the corpus. The number states how much resolving power the tasks have, not that the two models are equal. Chapter 22 reads a matrix like this as a matrix rather than a point score; this chapter only asks that the acceptance line say so.

**Named failure mode — an acceptance criterion that measures the wrong thing.** Symptom: the criterion is "the matrix runs" or "the section is written", the row goes green, and nobody can say what the green claims. Fix: write the criterion as a sentence that can fail — a count that must match, a diff that must be empty, a p-value whose reading is stated in advance — and put the command that produces it in the row.

### Point 4 · The artefacts on disk, recounted

A verdict is only revisitable if the things it judged are still there. The lab for this chapter re-parses the table, recounts the states, sums the days and then walks the reports directory, because a status file whose evidence has been deleted is a table of remembered words. Run it from the book root:

```bash
python3 -m booklab.milestones
```

```
status table: 9 milestones, 9 done, 0 open
days summed from the table: 30 d
M1 row: 0 differences over 108 attempts
reports/: 8 directories, 18 JSON files
grep -Ec '^\| \*\*M' -> 9 · '\| \*\*Done\*\*' -> 9
```

Every line there is recomputed rather than quoted: the counts from matching the table's rows, the day total from the numeric column, the M1 line from the text of its row, the directory and file counts from the filesystem. On disk `reports/` holds {{num:ms_reports_dirs}} directories and {{num:ms_reports_json}} JSON files — four milestone runs (m4–m7), two diagnostic runs, two cross-vendor and fix-check runs — and inside them the per-batch reports (`b2`, `b3`, `b4`), the merged reports and the paired verdicts. A merged report whose parts are gone is not evidence, which is why the batch directories are kept. The lab exits non-zero if a recomputed count stops matching, so the last line is not a printout to read; the exit code decides.

The same discipline reaches the code below the reports. `python3 -m unittest discover -s tests -t .` runs {{num:companion_tests}} with no model and no network, in about a second and a half, and CI runs the same suite on every push. A **Done** for a statistics milestone is only interesting if the statistics re-execute with no provider key. The lab in `labs/25-the-milestone-arc/lab25_milestones.py` is the book's third opinion on the same file: the companion wrote the table, its tests check the code, and this lab counts the table from outside.

**Named failure mode — a verdict whose evidence was not kept.** Symptom: the row says **Done**, the output that closed it existed once in a terminal, and the directory the output named is gone or was never committed. Fix: keep the artefact where the row points, keep the parts a merge was built from, and make the recompute command the only way the number gets into the file.

### Point 5 · Traceability: date, commit, what changed and why

A state table tells you where the project is. The log at the bottom of `PLAN.md` tells you how it got there, and each entry carries a date, a sentence about what changed, and the evidence it left: a commit id for the early steps, a command's output for the gates, and — where a measurement overturned a previous one — the fact that it did. "M4 re-measured with the right configuration" is an entry, not a footnote. So is "trajectory equivalence fails; reproducibility becomes the gate". A log that records only successes is a log you cannot read backwards.

The file also states the four rules by which progress is updated, and the first is this chapter's thesis in the project's own words: a state changes only when the acceptance command passes, not when the code is written. The second requires one log line per completion — date, commit, where the output was kept. The third says a milestone in progress records what is left, not what is done. The fourth says a reversed decision gets a new row and the old is not edited. Those rules are why the numbers here can be traced: each row's date sends you to the log, each log line names its evidence, and the evidence sits under `reports/` or in `spec/`.

The honest limitation is stated in the file too. The alignment run against a clone of TinyCode needs the reference baseline and a live model route, so it is the optional half of the proof — the book puts it in Appendix C, where you can reproduce it with your own key. The mandatory half is schema-level recompute: parse the table, count the states, sum the days, walk the directories. That half runs anywhere, on the committed files alone, and it is what catches a count that drifted. A project log is only as good as the recompute you can run on a machine with no credentials.

**Named failure mode — a log that edits its own past.** Symptom: a corrected number appears in a log entry with no trace of what it replaced, and a later reader cannot tell a re-measurement from an original result. Fix: append the correction as a new line with its date and evidence; leave the earlier line standing so the history of the claim is readable, and let the status table carry only the current verdict.

### Point 6 · A done in prose, and a count carried forward

Two failures look like small editorial messes and are not. The first is a done that lives in prose: a milestone announced as complete in a paragraph, with no command that produces a verdict, so its state can only move when somebody retypes the sentence. The second is a count carried forward: a comment that states how many milestones exist, or how many are done, without the command that produced it having been run since the table changed. The companion's file confesses to the second in its own text, and the confession is more useful than a clean page would have been — it shows what the failure looks like from the inside.

The symptom is recognisable once you know it: a comment says a number that the grep beside it does not print. Count and command have drifted apart, and the direction is always the same — the number was copied from an earlier version of the file, and the file moved. Nothing about that is specific to this project; it is the same defect as the roadmap whose arithmetic disagreed with its own file, at a smaller scale, which is why it hides longer.

The fix is a command and a habit, in that order: print the recompute command next to the claim, re-run it before the commit that changes the table, and when the number has already been wrong in public, re-record the correction — say what the old number was and why it was wrong. Editing the history away costs the reader the only evidence that the count is produced by a command rather than by memory.

**Named failure mode — a count carried forward.** Symptom: a comment says a number the grep beside it does not print — a count of milestones or of done rows from an earlier edit, copied forward when the table grew. Fix: put the recompute command on the line above the claim, re-run it before the commit that changes the table, and if the wrong number was ever published, record the correction and the reason in the file rather than replacing the old line.

## Self-check

1. A row says **Done** beside a date, and the command named in the row no longer exists in the repository. What has the row become, and what is the cheapest way to find out?
2. `PLAN.md` records that its own counts were wrong in an earlier version. Why record that rather than delete the paragraph, and what does the record tell a reader about the numbers it now prints?
3. M7's paired test returns a p-value. Why is that number not evidence that the two models are equal, and what is it evidence about?

## How this chapter connects

This chapter made a state into a verdict and a verdict into an artefact on disk. Chapter 26 takes the next step outwards: a second harness, and the assumptions in the schema that only a second harness could expose — the same move from "the table says done" to "the claim holds somewhere else". The audit habit has a full form in chapter 30; the particular matrix that M4 measured is read in chapter 22, and the commands this chapter re-runs on committed files are set up in chapter 2.

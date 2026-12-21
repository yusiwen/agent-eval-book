<!-- status: draft -->
<!-- evidence: M -->

# Appendix E — What This Book Does Not Measure

Saying what a measurement design cannot support is part of the measurement. A design fixes the question its numbers are able to answer, and the arithmetic behind that sentence — the corpus a paired test needs, the axis the noise lives on — is the same arithmetic that draws the edge. So nothing in this appendix is a disclaimer about the method, and no row apologises for it. Each row names what a different reader would need to add — a corpus, a second harness, a run — before a question this book did not put can be answered from what it did put on disk.

Two tables follow. The first lists what the book's corpora cannot answer, whatever a reader might hope for. The second is the mirror image: the observations that would end the thesis outright. In the first table read the last column first; those are the only cells that name an action. In the second, the last column says how much of the test the book actually ran.

## Not measured here

| Not measured | What this book has instead | What a different reader would need to add |
|---|---|---|
| (a) The model axis on a corpus large enough for a paired test. No model-ranking claim is made anywhere in this book. | Two corpora below the twenty a paired test needs. m4 is twelve tasks: {{num:m4_s2_flash_solved}} against {{num:m4_s2_local_solved}}, p = {{num:m4_paired_p}}. m7 is sixteen tasks: {{num:m7_flash_solved}} against {{num:m7_glm_solved}}, {{num:m7_p}}. | At least {{num:m4_twenty_tasks}} tasks with headroom, run as a matrix rather than one pair of arms (ch 23). |
| (b) Absolute comparability to the reference driver's baseline. Only the schema-level recompute was verified. | The alignment run against a TinyCode clone is the optional half (Appendix C, ch 25). The m4 `max_steps` override showed that a driver can disagree with its own reference: one arm file carried a field the reference names nowhere (ch 9). | The optional half, run with your own key against a baseline you own; Appendix C carries the command. |
| (c) Agent shapes outside coding. | Chapter 31 is literature only; no run. | One corpus and one grader for a non-coding shape, then the questions of chapters 20 and 30 asked of it. |
| (d) Production concerns: USD cost, SLOs, human-in-the-loop checks, safety attacks and prompt perturbations. | The six-dimension table prints robustness as `not measured` (ch 20), because the attempt rows carry no perturbation field. Tokens and seconds are measured; dollars, an SLO and an attack are not. | A perturbation field, a price table and a scheduler in the rows, then the same reports read again. |
| (e) Scaffold coverage as an axis. | The corpora here are single-scaffold: one adapter drives them, and chapter 26's second harness touches two tasks rather than a corpus. So inter-scaffold reliability of {{num:ev_inter_scaffold_low}}–{{num:ev_inter_scaffold_high}} and the cap of {{num:ev_more_tasks_cap}} are quoted from the 22-benchmark study, not reproduced here. | One corpus driven through at least three harnesses, so the scaffold facet has levels to average over (ch 7). |

A row in that table is not a result that came out zero. It is the absence of a field, a corpus or a run, and it is read the way chapter 20 reads `not measured`: as a finding about the instrument, never as a finding about the agent. Rows (a) and (e) are the two to re-read before a quotation, because both bear on sentences about models. Row (a) is why the book never writes "model X beats model Y" on any corpus it ran; row (e) says that even the literature figure for scaffold coverage is a quotation here, since no corpus in this book has two scaffolds to average over.

## What would falsify the thesis

A claim that nothing could refute is not a claim. The thesis — `score = f(Model, Harness, Task, Environment)` — is written so that the observations below would end it. None has been made in this book; the status column says how close the book came.

| If someone observed … | It would refute | Status here |
|---|---|---|
| A model whose score is constant across every harness and every task. | `score = f(Model, Harness, Task, Environment)` (ch 12). | Not observed. On the same model pair the sign of the difference reverses between harnesses (ch 12). |
| A corpus of at least twenty tasks with headroom on which the paired test's resolution does not improve as tasks are added. | The corpus arithmetic: resolution comes from discordant tasks, and about {{num:m4_twenty_tasks}} tasks are needed to expect enough of them (ch 23). | Not tested: no corpus here reaches twenty tasks (row a). |
| A deterministic grader where adding a judge changes the decisions. | Grade by tests first, judges last (ch 19). | Not observed: every report here is graded by a command grader, and no task was scored both ways. |
| A flat result that the baseline could not have predicted before the run. | That a flat result on a saturated corpus is computable in advance (ch 1). | Not observed. m4's flat result was predictable: the baseline had solved {{num:m4_baseline_solved}} of {{num:m4_baseline_total}} in every repetition (ch 1). |
| More similar tasks raising model-ranking reliability without bound while scaffold coverage binds; or pooling heterogeneous benchmarks failing to raise it. | The task-axis arithmetic: with scaffold coverage binding, more tasks of the same kind can raise model-ranking reliability by at most {{num:ev_more_tasks_cap}}, while pooling heterogeneous benchmarks lifts it to {{num:ev_pooling_high}} (ch 7, 24). | Quoted from the 22-benchmark study; not reproduced on a corpus here. |

Each falsifier has the same shape: an observation someone could make on a table they can print. The first row is the thesis's own test, and it also names the book's deepest limitation — the reversal in chapter 12 is a literature result, and the book's own corpora cannot produce a second one, because they carry one harness each. The second and fifth rows are the same limitation seen from the two sides of the noise: adding tasks helps when the tasks are the noisy axis, and the book cannot show the other axis because it never had a second scaffold.

## How to use this appendix

Read it before quoting the book in a setting where the missing row matters: a procurement decision, a replication, a review, a paper's limitations paragraph. The move is mechanical. Take the question the reader is asking and find it in the first table; if it is there, quote the row — what was not measured, and what someone would have to add — instead of the nearest number. If it is not there, quote the number with its corpus and configuration attached, the way every chapter does. A number separated from its row is the sentence this appendix exists to prevent.

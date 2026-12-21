# NO_CODE — Chapter 21's exercise is a paper one

No program is needed for this chapter. What it asks you to produce is a page written
**before** the run.

## The pre-registration, one page, for one arm pair

Copy this skeleton and fill it in for an arm pair of your own (or for the companion's
m4 pair, `flash` vs `local`, knowing what happened):

```text
claim       : <one sentence; for the flat case write BOTH possible sentences now>
              if the paired test is not significant -> "the corpus could not resolve it"
              if it is significant                   -> "arm A solved k more tasks, cost c"
arms        : <arm A name and model route> vs <arm B name and model route>
corpus      : <task set, version/commit, n tasks, expected discordance rate>
budget      : <timeout per attempt, reps, max steps, token cap>
grader      : <T0 command / hash rule; anything a judge decides is named as a judge>
statistic   : <paired task-level contrast + exact McNemar; interval method and unit>
stop rule   : <the reading at which the run stops, written as above>
what refutes: <the observation that would make the claim false>
signed     : <date>
```

## What counts as done

- A page that names the **verdict sentence for a flat result before seeing data** (the
  companion's own example: "corpus insufficient", never "models equivalent").
- A corpus size and budget filled in, not a placeholder.
- One sentence saying what would refute the claim.

No code is expected; the chapter's header therefore declares the lab file as `NO_CODE.md`.

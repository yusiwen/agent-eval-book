# NO_CODE — Chapter 30's exercise is a paper one

There is no program for this chapter. It asks you to audit one committed report with
six checks and record the verdicts.

## The six checks

Apply each to one report (the companion's m4 or m7 report will do):

1. **Object** — does the report name the configuration it measured (model × harness ×
   task family × budget), or does it claim a model?
2. **Unit** — is the denominator the task? Are solved, pass rate and agreement kept apart?
3. **Budget** — is the budget pinned and diffed (`heval repro`), or is an unbounded run scored?
4. **Grader** — is the grader T0 where a test exists, tamper-checked, and are judges calibrated?
5. **Statistic** — point estimate + interval + paired test, with the threshold printed;
   is cost beside effectiveness on one Pareto plot?
6. **Scope** — corpus version and maintenance debt named; what the corpus could not
   resolve stated in words; holdout / shortcuts addressed?

## What counts as done

For each of the six checks: `pass`, `fail`, or `not stated`, plus the one line of the
report (or its absence) that decides it. Then write down which of the three sentences
below you can refuse from that report and which you cannot.

```text
"our harness is 87% accurate"      (missing model / task / budget)
"model A beats model B"            (missing the harness condition)
"just run more tasks and it'll be accurate"
                                   (if the noise comes from scaffold coverage, tasks are the wrong axis)
```

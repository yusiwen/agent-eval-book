# NO_CODE — Chapter 4's exercise is a paper one

There is no program for this chapter, and none is needed.

## The exercise

1. Pick one task from the companion's corpus (any file under `eval`-style tasks: a prompt
   and a grade command).
2. Write down, in one sentence, the **operational definition** of "solved" for that task —
   what command runs, what exit code counts as solved, and what it does *not* look at.
3. Find a case where the operational definition and the English phrase "the agent fixed
   it" disagree. The book's own example is `hook-timeout`: the run reached `final`, so the
   agent believed it was done, and the test suite disagreed. Another is an attempt that
   solved the task and still ended `stop=error`, because the closing call failed after the
   work was complete.
4. Write the sentence a report would have to print for a reader to know which of the two
   was measured: *"solved = the suite exits 0 on the work copy; test files hashed before
   and after (tampered attempts score as failure); the run's own stop class is recorded
   separately."*

## What counts as done

A definition a second person could execute, and one named disagreement between the
definition and the ordinary-language claim. No code is expected; the chapter's header
therefore declares no lab script.

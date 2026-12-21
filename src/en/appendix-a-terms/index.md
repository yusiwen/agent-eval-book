<!-- status: review -->
<!-- evidence: D -->

# Appendix A — Glossary

This page is the reference for the vocabulary the chapters use. It is not a general dictionary: each definition below is the one the chapters actually operate with, so a term keeps one meaning from its first appearance to its last. The last column names the chapter that derives the term in full; when a chapter and this page disagree, the chapter's derivation wins and the headword in `data/terms.tsv` is the spelling that wins. Every row carries an example small enough to check in your head, with no measured number in it.

| English term | 中文 | One-line definition | Worked micro-example | Where it comes from |
|---|---|---|---|---|
| measurement design | 测量设计 | The choices made before any data is collected: the object, the unit, the budget, the criterion and the statistic. | A team that fixes its unit as one task and its test as a paired verdict before the run does not later read a one-task gap as a win. | ch 9 |
| configuration | 配置 | One combination of model, harness, task and environment; the score belongs to the whole, never to any single one of its variables. | Swapping the model inside one harness produces a second configuration, and the first configuration's score does not move with it. | ch 12 |
| corpus | 语料 | The set of tasks under measurement; it belongs to its owner, is read-only, and is never copied into a run. | A run that reads tasks from the corpus's own directory measures that corpus; a run that copies them home has forked it. | ch 14 |
| solved | 解出 | This book's operational definition of a task well done: the grading command exits 0, and the protected test files' hashes are unchanged before and after. | An attempt counts as solved when its grade command exits zero and no protected test hash has moved, not when the agent announces that the fix is complete. | ch 4 |
| grading | 判分 | Turning one attempt into a verdict, solved or not; tests come first and a judge is asked last. | An attempt is graded by the task's own test suite before any model is invited to review the diff. | ch 19 |
| pass rate | 通过率 | Attempts that passed divided by all attempts, counted per attempt. | Ten of the twelve tasks, each solved twice, is twenty passing attempts out of twenty-four. | ch 16 |
| agreement | 重复一致率 | The share of tasks on which the repetitions agreed with one another. | A task that no arm solved in every repetition still counts as agreeing when every repetition fails the same way. | ch 16 |
| headroom | 余量 | Tasks that an arm did not solve in every repetition. | A task solved in one repetition and missed in the next is where the headroom sits. | ch 23 |
| interval | 区间 | A range produced by resampling tasks; the unit that gets resampled is the task, not the attempt. | Resampling attempts instead of tasks makes an interval look narrow while the corpus has not gained a single unit of evidence. | ch 8 |
| paired test | 配对检验 | A comparison of two arms task by task after pairing, answering whether the two arms can be told apart at all. | Two arms agree on ten tasks and split the other two; the paired test reads only the split, never the tasks they agreed on. | ch 10 |
| failure class | 失败分类 | Which class an unsolved task falls into: a wrong answer, or beaten by the budget or the execution shell. | A task nobody solved because the step cap hit is beaten by the budget, not a wrong answer about the task. | ch 28 |
| stop class | 结束分类 | How one attempt ended: seven values (such as final, step_limit, timeout, error); it is process, not a verdict. | An attempt that ends at a time limit with the suite half-written has stop class timeout; the stop class says how the attempt ended, not whether the task was solved. | ch 13 |
| override | 空转 | A field in a variant file that nobody noticed, quietly replacing the whole experiment. | A step cap written into the arm file is an override: the model did not change, and the experiment did. | ch 9 |

`data/terms.tsv` is the source of the term pairs on this page, and this page is its prose expansion: the gate checks that every Chinese term appears in the Chinese edition and every English term in the English edition. When the wording here and the table disagree, the table is right and this page is the defect.

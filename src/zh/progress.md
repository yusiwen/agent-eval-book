# 进度

这一页是生成的，不是手写的：下面的表格由 `scripts/probe.py --progress` 从每页的状态行与证据徽标重写，块与树不一致时 `scripts/gate.py` 会失败。唯一的人工输入是每页开头那一行（`<!-- status: ... -->`），所以要知道书走到哪了，看这张表最诚实。

档位：`LOW` 低于下限 · `ok` 在带内 · `deep` 高于上限但不超过 15% · `HIGH` 远超上限——该拆章了。单位是英文词数、中文汉字数；代码、表格与引用块不计。

<!-- progress:start -->
| 页面 | 证据 | 状态 | 字数 | 档位 |
| --- | --- | --- | --- | --- |
| [前言](00-preface/index.md) | — | review | 1319 | ok |
| [第 1 章　一次真实的无差别结果](01-a-flat-result/index.md) | M | review | 3530 | ok |
| [第 2 章　先把它跑起来：零花费的第一次测量](02-run-it-yourself/index.md) | D | review | 3075 | ok |
| [第 3 章　概率与统计的最小工具包](03-the-math-you-need/index.md) | D | review | 4056 | ok |
| [第 4 章　测量：把一个属性变成数字](04-measurement/index.md) | M/R | review | 4257 | ok |
| [第 5 章　误差与信度：同一个东西量两次为什么不同](05-error-and-reliability/index.md) | M/R | review | 4295 | ok |
| [第 6 章　效度：你测的是你以为的那个东西吗](06-validity/index.md) | R/M | review | 4105 | ok |
| [第 7 章　方差分解：分数里的波动属于谁](07-variance-decomposition/index.md) | R | review | 3681 | ok |
| [第 8 章　抽样与不确定度：区间从哪来](08-sampling-and-uncertainty/index.md) | M/D | review | 3256 | ok |
| [第 9 章　实验设计：对照、配对、随机化与消融](09-design-of-experiments/index.md) | M/R | review | 3604 | ok |
| [第 10 章　假设检验：p 值、精确 McNemar 与把握度](10-testing-and-power/index.md) | M/D | review | 3696 | ok |
| [第 11 章　Agent = 模型 + Harness](11-model-plus-harness/index.md) | R | review | 3765 | ok |
| [第 12 章　分数属于配置，不属于某个变量](12-a-score-belongs-to-a-configuration/index.md) | R | review | 3982 | ok |
| [第 13 章　一次尝试：中立记录的最小字段](13-one-attempt/index.md) | D | review | 4083 | ok |
| [第 14 章　一道任务，和它所属的语料](14-one-task/index.md) | D | review | 3895 | ok |
| [第 15 章　排名为什么会翻转：评估是适配，不是能力](15-fit-not-ability/index.md) | R | review | 4272 | ok |
| [第 16 章　三个通过率，不是一个](16-three-rates/index.md) | M | review | 4190 | ok |
| [第 17 章　成本是分数的一部分](17-cost-and-pareto/index.md) | M | review | 4168 | ok |
| [第 18 章　预算即规格](18-budget-is-specification/index.md) | M | review | 3859 | ok |
| [第 19 章　先让测试判，最后才请裁判](19-graders/index.md) | M | review | 4231 | ok |
| [第 20 章　六个维度，一个都不能省](20-six-dimensions/index.md) | M | review | 3833 | ok |
| [第 21 章　先写下主张，再跑数据](21-write-the-claim-first/index.md) | M | review | 4100 | ok |
| [第 22 章　要矩阵，不要一个点](22-matrix-not-a-point/index.md) | M | review | 3814 | ok |
| [第 23 章　语料算术：为什么是二十道](23-the-corpus-arithmetic/index.md) | M | review | 3732 | ok |
| [第 24 章　重复买不来把握度](24-tasks-not-repetitions/index.md) | M/D | review | 4073 | ok |
| [第 25 章　一个项目的九步：把整条经过读回来](25-the-milestone-arc/index.md) | M | review | 3978 | ok |
| [第 26 章　第二个 harness 抓出三个假设](26-a-second-harness/index.md) | M | review | 4163 | ok |
| [第 27 章　平有三种](27-three-kinds-of-flat/index.md) | M | review | 4058 | ok |
| [第 28 章　解出数说不出原因：失败分类](28-failure-classes/index.md) | M | review | 4005 | ok |
| [第 29 章　延迟是谁的](29-whose-latency/index.md) | M | review | 3465 | ok |
| [第 30 章　审计一份评估：六个检查，三句话可以拒绝](30-audit-an-evaluation/index.md) | M | review | 3754 | ok |
| [第 31 章　换一种 Agent，哪些结论还站得住](31-other-agent-shapes/index.md) | R | review | 3933 | ok |
| [第 32 章　评估只读，RL 改权重](32-from-eval-to-rl/index.md) | R | review | 3914 | ok |
| [附录 A — 术语表](appendix-a-terms/index.md) | D | review | 218 | n/a |
| [附录 B — 三个契约](appendix-b-spec/index.md) | D | review | 1163 | n/a |
| [附录 C — 命令参考](appendix-c-commands/index.md) | D | review | 744 | n/a |
| [附录 D — 文献来源](appendix-d-evidence/index.md) | R | review | 919 | n/a |
| [附录 E — 本书不测什么](appendix-e-not-measured/index.md) | M | review | 858 | n/a |

38 页 · 状态: review 38 · 证据: D 7, M 16, M/D 3, M/R 3, R 7, R/M 1, — 1
<!-- progress:end -->

证据一栏怎么读：`M` 测量（数字来自钉住的伴随仓库里提交过的报告），`D` 演示（能跑的命令），`R` 文献（纯路由），`—` 本页不测量任何东西。

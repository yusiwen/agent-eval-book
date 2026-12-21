# 进度

这一页是生成的，不是手写的：下面的表格由 `scripts/probe.py --progress` 从每页的状态行与证据徽标重写，块与树不一致时 `scripts/gate.py` 会失败。唯一的人工输入是每页开头那一行（`<!-- status: ... -->`），所以要知道书走到哪了，看这张表最诚实。

档位：`LOW` 低于下限 · `ok` 在带内 · `deep` 高于上限但不超过 15% · `HIGH` 远超上限——该拆章了。单位是英文词数、中文汉字数；代码、表格与引用块不计。

<!-- progress:start -->
| 页面 | 证据 | 状态 | 字数 | 档位 |
| --- | --- | --- | --- | --- |
| [前言](00-preface/index.md) | — | draft | 1319 | ok |
| [第 1 章　一次真实的无差别结果](01-a-flat-result/index.md) | M | draft | 3462 | ok |
| [第 2 章　先把它跑起来：零花费的第一次测量](02-run-it-yourself/index.md) | D | draft | 3037 | ok |
| [第 3 章　概率与统计的最小工具包](03-the-math-you-need/index.md) | D | outline | 13 | LOW |
| [第 4 章　测量：把一个属性变成数字](04-measurement/index.md) | M/R | outline | 13 | LOW |
| [第 5 章　误差与信度：同一个东西量两次为什么不同](05-error-and-reliability/index.md) | M/R | outline | 20 | LOW |
| [第 6 章　效度：你测的是你以为的那个东西吗](06-validity/index.md) | R/M | outline | 17 | LOW |
| [第 7 章　方差分解：分数里的波动属于谁](07-variance-decomposition/index.md) | R | outline | 15 | LOW |
| [第 8 章　抽样与不确定度：区间从哪来](08-sampling-and-uncertainty/index.md) | M/D | outline | 14 | LOW |
| [第 9 章　实验设计：对照、配对、随机化与消融](09-design-of-experiments/index.md) | M/R | outline | 16 | LOW |
| [第 10 章　假设检验：p 值、精确 McNemar 与把握度](10-testing-and-power/index.md) | M/D | outline | 13 | LOW |

11 页 · 状态: draft 3, outline 8 · 证据: D 2, M 1, M/D 2, M/R 3, R 1, R/M 1, — 1
<!-- progress:end -->

证据一栏怎么读：`M` 测量（数字来自钉住的伴随仓库里提交过的报告），`D` 演示（能跑的命令），`R` 文献（纯路由），`—` 本页不测量任何东西。

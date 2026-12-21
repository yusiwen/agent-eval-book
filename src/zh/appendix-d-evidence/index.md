<!-- status: done -->
<!-- evidence: R -->

# 附录 D — 文献来源

这一页是本书引用的每一个文献数字的来源记录。它是参考页，不是论证：它的用处是让读者把一个「作者—年份」的引用还原成一条书目、查到这本书目记录的复检日期、并读到那个数字附带的范围（scope）。

先把范围警告说在前面，因为它管着下面每一行。本书从一篇论文里取的每一个量级（magnitude），都是一句关于它所测的那个基准（benchmark）、那个任务族、那些配对的话；不能外推到读者自己的系统上，也不能当成读者自己 harness（执行壳）的基线。它的用处是说明某一章推出来的测量纪律是必要的——这些量在真实排行榜上确实会动这么多——而这件用处到读者自己的矩阵开始的地方就结束了。书里的一个量级，只有和它的范围写在同一句里才成立。

事实的来源是 `facts/` 下的登记表。`facts/refs.toml` 每条被引来源一条记录，带 `citation`、`scope` 和 `rechecked` 三个字段；`facts/numbers.toml` 每个被引用的值一条记录，说明它来自哪个文件或哪次测量。这一页和登记表不一致的时候，以登记表为准，要改的是这一页。复检日期 2026-12-21 是把书目记录对着 Crossref、arXiv API、Open Library 目录或文章页面本身核对过的日期，每条记录的 scope 行都写明是哪一个；它是记录的日期，不是测量的日期，也不说明这个数字在后来改过的基准上还成不成立。

有两条约定贯穿全书。第一，各章按「作者—年份」引用——McNemar（1947）、Hardy 等人（2026）、Synopticon Research（2026）——每章第一次引用某个来源时，就在那里用脚注给出完整书目；这一页是把每个来源还原成标识符、范围和复检日期的来源表，而这两者都以 `facts/refs.toml` 为准。第二，每一个量级在两种版本里都写成数字标记，标记的 key 指向 `facts/numbers.toml` 里的一条记录，而一条没有 `scope` 的文献记录会被拒绝：`scripts/check-numbers.py` 会报出缺的那个字段，构建就停在这里。这就是下面两张表为什么要有一列范围——这一列是校验闸（gate）强制的那一列，也是读者抄数字时该一起抄走的那一列。

## 实证来源

有六个来源带着测量。每一行给出简称和标识符、本书从它那里引的量级（用的是与各章相同的标记）、裁到断言本身的范围行，以及复检日期。

| 文献 | 量级 | 范围 | 复检日期 |
| --- | --- | --- | --- |
| Kapoor 等人（2024），arXiv:2407.01502 | 基准通常只有 {{num:ev_samples}}；报告出来的准确率曾在 {{num:ev_repro_runs}} 次独立复现运行的范围之外被观察到 | 成本控制、留出集、误差棒和弱基线（第 6、9 章） | 2026-12-21 |
| Hardy 等人（2026），arXiv:2610.00651 | 对「部署出来的系统」的信度是 {{num:ev_erho_system}}，对「模型本身」是 {{num:ev_erho_model}}；跨脚手架信度从 {{num:ev_inter_scaffold_low}} 到 {{num:ev_inter_scaffold_high}}；任务无限多也只能把模型排名的信度抬高 {{num:ev_more_tasks_cap}}；合并从 {{num:ev_pooling_low}} 升到 {{num:ev_pooling_high}}，预计成本最多下降 {{num:ev_cost_drop}} | 概化理论（generalizability theory）与贝叶斯方差分解，覆盖 22 个基准；说的是那些基准，不是读者系统的基线（第 7 章） | 2026-12-21 |
| Buchanan 等人（2026），arXiv:2611.08417 | 后来审计发现 {{num:ev_tasks_defective}} 的任务有缺陷；修复让准确率动了 {{num:ev_accuracy_shift}}，榜单位置最多动了 {{num:ev_ranks_shift}}，而整体排名仍高度相关，Spearman 为 {{num:ev_spearman}}；把墙钟上限放宽，补上了一个 {{num:ev_budget_gap}} 的差距，并把一个 {{num:ev_budget_gap_wide}} 的差距缩到 {{num:ev_budget_gap_small}} | 基准的维护债，范围限于该文审计的那些基准（第 6、18 章） | 2026-12-21 |
| Li 等人（2026），arXiv:2610.00917 | 同一个模型对上排名先 {{num:ev_rank_up}}、后 {{num:ev_rank_down}}；{{num:ev_configs}} 个配置、{{num:ev_trajectories}} 条计分轨迹；厂商自家 harness 的反例为 {{num:ev_vendor_counter}} | harness 效应与排名反转的证据（第 II–III 部分） | 2026-12-21 |
| Synopticon Research（2026），https://synopticonresearch.com/articles/harness-effect/ | 中位漂移 {{num:ev_drift_median}}，最大 {{num:ev_drift_max}}，跨 {{num:ev_pairs}} 对同模型配对；一对为 {{num:ev_extreme_low}} 对 {{num:ev_extreme_high}}；harness 占比 {{num:ev_share_range}}；专用脚手架赢下 {{num:ev_specialist}} | 9 个 agentic 基准上的 64 对同模型配对；量级说的是那些排行榜（第 11 章） | 2026-12-21 |
| Zhuge 等人（2024），arXiv:2410.10934 | 单个 LLM 裁判与人类专家的一致率 {{num:ev_judge_llm}}，Agent-as-a-Judge 为 {{num:ev_judge_agent}}；成本 {{num:ev_judge_cost_agent}} 对 {{num:ev_judge_cost_human}}；约 {{num:ev_judge_time}} 的人类时间 | 与任务族相关（DevAI，55 个任务、365 条分层需求）；要在自己的数据上重测（第 19 章） | 2026-12-21 |

那一行一行不是装饰：{{num:ev_drift_median}} 不是一个可以从你的分数里减掉的典型 harness 效应，它是 9 个排行榜上一个配对集的中位数；而校验闸不会让哪一章在数字旁边没有范围的情况下印出它。把一行读成一句带边界的话，别读成一个常数。

## 理论来源

有八个来源带的是方法、定义或设计思想，不带量级。它们引用和复检的方式一样，所以下面用同样的列，只少掉量级那一列。

| 文献 | 范围 | 复检日期 |
| --- | --- | --- |
| McNemar（1947），doi:10.1007/BF02295996 | 配对二元结果的精确检验及其双侧二项尾（第 1、10 章） | 2026-12-21 |
| Stevens（1946），doi:10.1126/science.103.2684.677 | 定类、定序、定距、定比四种尺度（第 4 章）；说的是一个数怎么被使用，不是自然律 | 2026-12-21 |
| Spearman（1904），doi:10.2307/1412159 | 真分数（true score）的想法：观测到的测量旁边总跟着一个误差，它离它想量的东西有距离（第 5 章） | 2026-12-21 |
| Cronbach（1951），doi:10.1007/BF02310555 | 内部一致性信度；本书只取方差之比这个读法，不带走 alpha 本身（第 5 章） | 2026-12-21 |
| Briesch 等人（2014），doi:10.1016/j.jsp.2013.11.008 | 概化理论里的方差成分与依赖系数（第 7 章）；是一本实用指南，不是 22 个基准那些量级的来源 | 2026-12-21 |
| Efron（1979），doi:10.1214/aos/1176344552 | 自助法（bootstrap）（第 8 章）；把重采样单位（resampling unit）选成任务，是本书的添加，不是 Efron 的 | 2026-12-21 |
| Wilson（1927），doi:10.1080/01621459.1927.10502953 | 二项比例的得分区间，实现于 `booklab/wilson.py`（第 8 章） | 2026-12-21 |
| Fisher（1935），Oliver & Boyd，初版 | 随机化、配对、区组与对照（第 9 章）；取的是设计思想，不指页码；初版年份与出版社对着 Open Library 的记录核对过 | 2026-12-21 |

两张表是同一次核对，所以带同一个复检日期；`facts/refs.toml` 里某条记录改了，这里对应的那一行跟着改，不会早也不会晚。哪一行还留着问题没答——是哪一组配对、哪个模型、哪个预算——引用这个数字的那一章会答：漂移量级看第 11 章，信度分解看第 7 章，排名反转看第 12 章和第 15 章，预算差距看第 18 章，裁判的对比看第 19 章。从这一页拿走一个数字的时候，把范围一起拿走。

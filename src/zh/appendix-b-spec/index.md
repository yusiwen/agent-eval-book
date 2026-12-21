<!-- status: review -->
<!-- evidence: D -->

# 附录 B — 三个契约

## 为什么这个附录存在

第 13、14、19 章把一次评估所倚靠的三个契约（contract）——任务（task）、尝试（attempt）与报告（report）——讲了一遍，但它们并不拥有这些契约。规格说明住在伴随仓库里，就是 `spec/task.md`、`spec/record.md` 和 `spec/report.md` 这三个文件，钉在提交 `87c4dc8` 上（见 `facts/pins.toml`）。那三个文件是唯一的真相来源；本附录是一张指向它们的地图，不是它们的第二份拷贝。

这些摘要放在附录而不是章节里，理由和语料（corpus）要就地读取是同一个：契约一旦有了两份就会漂移，而没人再去改的那一份会先过期。一章若把 schema 重述一遍，等到某天加了一个字段，它就成了一家互相竞争的定义。所以章节负责论证，规格负责定义，这一页负责指路：每份契约定下什么、带哪些字段、哪些规则最容易弄丢。本页与任何一个规格文件冲突时，以规格文件为准。

## 三个契约

| 契约 | 规格文件 | 它定下什么 | 最低字段 |
| --- | --- | --- | --- |
| 任务 | `spec/task.md` | 一次尝试所对的那样东西：它的提示词、它的工作副本、它的裁决 | `id`、`prompt`、`source`、`grade.command` |
| 尝试 | `spec/record.md` | 一次尝试，用一套没有哪个 harness 拥有的词汇记下来 | `spec`、`task`、`arm`、`rep`、`harness`、`grade` |
| 报告 | `spec/report.md` | 给人读的东西，也是后来一次运行拿来比较的东西 | `configurations`、`results`、`stats` |

## 任务——`spec/task.md`

一道任务就是一个目录；里面的每样东西要么是一个文件，要么是从文件推出来的一个值。

- `id`：语料内唯一；默认取目录名
- `prompt`：交给 harness 的那个文本，一字不差；不套模板，不加后缀
- `source`：工作副本怎么生成——`copy`（`from`、`exclude`）或 `git-archive`（`repo`、`base`，树里没有 `.git`）
- `grade.command`：在工作副本根目录里运行的 shell 命令；退出码 0 就是解出
- `grade.timeout_s`：判分命令的墙钟预算，默认 300
- `tier`：声明的难度档位；一个预期，从来不是一次测量
- `hidden`：尝试结束后、判分前拷进去的文件，来自 `commit` 或 `from`
- `reference`：测试套件能接受的最小改动，供最小性标准使用
- `expect.solve`：一个正确的 harness 是否应当解出它；`false` 标记一道必须被拒绝的任务（Python 数据类里的字段名是 `expect_solve`）
- `tags`：自由文本，从不被解释

撑起这份契约的规则：判分命令对固定目录树是确定性的，不联网，且从不读 harness 自己的报告；隐藏测试要对基准树能编译；参考解放在任务目录之外；语料留在它主人那里，就地读取。

## 尝试——`spec/record.md`

一次尝试就是走一遍循环，用的是一套没有哪个 harness 拥有的词汇。harness（执行壳）适配器的全部工作就是把它填满。

- `spec`：整数 schema 版本；读到更高的值就拒绝
- `task`、`arm`、`rep`：跑的是什么——任务、臂、重复序号
- `harness`：`name`、`binary_sha256`、`revision`
- `model.requested`、`model.served`：计划的路由，以及实际作答的路由；`served` 为空表示没有记录，绝不是「请求的模型作答了」
- `started_at`、`duration_s`
- `exit`：`{code}`，harness 进程的退出码
- `outcome`：`stop`、`steps`、`tokens`、`cost`
- `llm_calls[]`：`step`、`duration_ms`、`ttft_ms`、`outcome`（`final` / `tool_calls` / `empty`）、`tokens`、`route`
- `tool_calls[]`：`step`、`call`、`tool`、`args`、`result`、`duration_ms`、`status`（`ok` / `error` / `refused` / `blocked` / `denied` / `timeout`）
- `failovers[]`：`step`、`from`、`to`、`reason`
- `grade`：`command`、`exit_code`、`solved`、`tampered`
- `stdout`：判分输出的摘要与字符数
- `trajectory`：原始文件的路径与摘要
- `extra`：harness 自己的区块，不承诺任何含义

规则：

- **缺席不是零。** 什么都没流式输出时，`ttft_ms` 是缺席，不是 `0`；未知的成本不是免费；缺失的值是 `null` 或不写，绝不是读起来像一次测量的默认值。
- **`stop` 不是判定。** `outcome.stop` 的取值是 `final`、`budget`、`step_limit`、`blocked`、`timeout`、`error`、`cancelled`。`final` 和 `error` 是方向相反的两类事件；`stop` 与 `grade.solved` 谁也不从谁算出来。
- **`grade` 在 harness 之外算出来**，方式是在工作副本里运行 `grade.command`；运行前后各对目录树做一次哈希，所以被削弱的测试会变成 `tampered`，靠它买来的通过不算通过。
- 一次尝试拿一份全新的工作副本和一个全新的状态目录；原始轨迹保留下来并记下摘要。

## 报告——`spec/report.md`

报告是给人读的东西，也是后来一次运行拿来比较的东西。`spec/report.md` 让它成为该 harness 基线文件的严格超集，并要求：去掉新增字段后，必须能投影回那份基线。

- `generated_at`、`spec`、`harness`、`knobs`：每一个会改变数字的旋钮（knob）
- `reps`、`runs`、`models`
- `configurations`：每个臂的区块——`name`、`mode`、`tasks[]`、`tiers[]`、`solved`、`task_count`、`passes`、`runs`、`agreement`、`median_steps`、`median_tokens`、`tokens_per_solved`、`stops`、`tools`、`missing_records`、`pass_at_k`、`pass_hat_k`、`ci`、`latency`、`coverage`
- `results[]`：每次尝试一条；`pass` 对应 `grade.solved`，`tests_modified` 对应 `grade.tampered`，另加事件级字段
- `stats`：`pass_at_k`、`pass_hat_k`、`ci`、`latency`、`pareto`
- `coverage`：每个臂声明过、用过、从未调用过的工具
- `failure_classes`：每次尝试一个，取自封闭列表
- 原样带过的字段：`verdict`、`gradient`、`headroom`、`difficulty`、`ab`、`regression`

规则：

- **聚合值从行重新算出来，从不取平均。** `pass@k`（至少一次解出）和 `pass^k`（k 次全部解出）都要报，谁也不从谁推导；k 超过可用尝试数时是 `null`，不是 0。
- 区间（interval）重采样的单位是任务，不是尝试；重复一致率（agreement）仍然是各次重复结果一致的题占比，区间从不替代它。
- 报告里不出现没有尝试次数的比率、没有旋钮的数字、把 `unknown` 折成零的成本、从 `stop` 推出来的判定，也不做跨版本比较。
- 读到更高的 `spec` 就拒绝，不做尽力而为；两份 `knobs` 不同的报告不可比较。

## 改动一样东西会牵动什么

| 如果你改 | 还必须改 | 在哪一章讲过 |
| --- | --- | --- |
| `grade.command` | `grade.timeout_s`、`hidden` 测试与 `reference`、篡改检查的模式，以及每一行携带 `solved` 和 `tampered` 的 `results[]`；此前的报告不再可比较 | 第 14 章、第 19 章 |
| `stop` 词表 | 记录的 `spec` 版本（破坏性改动）、每个适配器的投影、报告里的 `stops` 汇总，以及由它搭起来的失败分类 | 第 13 章 |
| `outcome` 字段 | 记录的 `spec` 版本、`results[]` 行的形状、每个配置的中位数与成本数字，以及帕累托区块 | 第 13 章 |
| 聚合规则 | `stats` 区块、`agreement`、每个配置的比率，以及由它们说出的每一句主张；要从 `results[]` 的行重新算，而不是对总数再取整 | 第 13 章，以及第 16 章讲的那几个比率 |

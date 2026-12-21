<!-- status: review -->
<!-- evidence: D -->

# 附录 C — 命令参考

这一页是参考资料，不是实验。它列出伴随仓库（`../agent-harness-eval`，钉在 `facts/pins.toml` 里那次提交）的命令，以及本书为自己写的模块；对每一条说清它回答什么、在盘上需要什么、又写出什么。它不引入任何自己测量出来的数字；为什么要真的把命令跑一遍而不是转引它，这个论证只在第 2 章讲一次。

伴随仓库只有一个入口：`python3 -m heval`。它的 `--help` 输出就是名字与那一句话问题的契约：

```
usage: heval [-h]
             {run,render,project,verify,compare,headroom,paired,repro} ...

Harness evaluation

positional arguments:
  {run,render,project,verify,compare,headroom,paired,repro}
    run                 run one or more arms over a corpus
    render              re-derive a report from a stored baseline
    project             project a report back to a baseline
    verify              check a report's round trip against its baseline
    compare             compare two reports under the pre-registered rule
    headroom            how many tasks separate anything, per arm
    paired              paired tests across two arms, with a verdict
    repro               config drift and repeat stability

options:
  -h, --help            show this help message and exit
```

## 每条命令回答什么

| 命令 | 它回答的问题 | 需要什么 | 只读已提交报告？ | 写出什么 |
|---|---|---|---|---|
| `heval run` | 这个臂（或这一组臂）在这份语料上得多少？ | 语料目录、被测的 harness 二进制，以及任何真臂都要的模型路由与密钥；默认的 `tinycode` 适配器还要驱动一个 TinyCode 克隆。不离线。 | 否 | `--out` 里的 `report.json`；`--dry-run` 只印解析后的计划，什么都不写 |
| `heval render` | 一份存下的基线（或一份存下的报告）重新推出来是什么报告？ | 已经在盘上的 `baseline.json` 或 `report.json` | 是——读盘上的文件，不跑真活 | `--out` 里的 `report.json` 与 `report.md` |
| `heval project` | 这份报告投影回基线的形状之后是什么样？ | 一份 `report.json` | 是 | 一份基线 JSON，写到 `--out` 或标准输出 |
| `heval verify` | `report.json` 能不能一点不剩地投影回 `baseline.json`？ | 原始的 `baseline.json`——TinyCode 的 `eval/baseline.json`，所以要一个 TinyCode 克隆——以及由它建出来的那份报告 | 否——它要用那份参考基线 | 什么都不写；印出 `0 differences` 或差异清单，有任何差异就以非零码退出 |
| `heval compare` | 在数据之前就定好的规则下，这个配置在两次运行之间退化（或变好）了吗？ | 两份共享同一个配置名（configuration name）的报告 | 是 | `--out` 里的 `compare.md` 与 `compare.json`，或标准输出上的 markdown；出现退化就以非零码退出 |
| `heval headroom` | 对这个臂来说，多少道题能分出任何东西，又是哪些题击败了它？ | 一份 `report.json` 或 `baseline.json`；门槛默认是 3（`--min`） | 是 | `--out` 里的 `headroom.md`，或标准输出；某个臂低于门槛时以非零码退出 |
| `heval paired` | 这两个臂在这份语料上有没有差别——以及这份语料本来能不能说出差别？ | 两份单臂报告 | 是 | `--out` 里的 `paired.md` 与 `paired.json`，或标准输出 |
| `heval repro` | 这次运行的配置相对一份参考漂移了吗，它的重复之间一致吗？ | 一份 `report.json`；`--reference` 再加一份用来对比设置的报告 | 是——一份报告，带 `--reference` 时两份 | `--out` 里的 `repro.md` 与 `repro.json`，或标准输出；有漂移或某个臂重复不稳定时以非零码退出 |

这张表自然分成两半，而分界正是要点。**离线那一半（offline half）**——`compare`、`headroom`、`paired` 以及 `repro`（带不带 `--reference` 都一样，它只读已提交的报告 JSON）——只读已提交的报告 JSON，别的什么都不读：不需要模型，不需要密钥，不需要网络。它在一台笔记本上就能跑，本书各章与实验脚本引用的就是这一半。**可选那一半（optional half）**——只有 `run` 和 `verify`——要的不止是检出目录：`run` 要一份语料和一次带模型路由与密钥的 harness 真跑；`verify` 要 `baseline.json`——已提交的那份是 TinyCode 的 `eval/baseline.json`，所以要一个 TinyCode 克隆（clone）。

由这个分界得出一条本书的规矩：可选那一半永远不是一章唯一的实验。`labs/<slug>/` 下属于一章的实验只读已提交的文件，所以 `bash scripts/verify.sh` 能在没有凭据的机器上把每个实验都跑一遍；读者想用自己的密钥重跑的那次运行，是附录里的练习，不是那一章的证明。这条论证在第 2 章，那里也点出最常见故障的那一个前缀：`env -u PYTHONPATH`。

## 本书自己的模块

`booklab/` 是本书自己的算术：一些只用标准库的小程序，从伴随仓库提交的行里把一章声称的东西重新算出来，对不上就以非零码退出。每个模块都在书的根目录下用 `python3 -m booklab.<module>` 运行。下表给出每个模块的用途，以及粘贴了它印出内容的章。

| 模块 | 一句话用途 | 粘贴其输出的章 |
|---|---|---|
| `adapters` | 把两个适配器并排读，以及两个 harness 的成本行 | 26 |
| `batches` | 按行把一份合并报告与它列出的分批文件核对一遍 | 22 |
| `cost` | 从行里复算每解出一题的成本：臂级与层级两种定义，以及两者的差距 | 17 |
| `headroom` | 从一份合并报告的逐次尝试行复算余量（headroom） | 2、6 |
| `latency` | 按结果分类汇总一个臂的模型调用——这是谁的延迟？ | 29 |
| `mcnemar_table` | 从二项尾算精确的 McNemar 检验，排成一张分歧数阶梯 | 1、10 |
| `milestones` | 从伴随仓库自己的 `PLAN.md` 重新数它的里程碑状态 | 25 |
| `power` | 语料算术：给定分歧率，配对检验需要多少道题 | 23 |
| `prob` | 第 3 章需要的统计概念，在一个小例子上算一遍 | 3 |
| `rates` | 一份报告带的三个率，从它的逐次尝试行重新算出来 | 16 |
| `record` | 把一段 TinyCode 轨迹投影成与 harness 无关的 Attempt 记录 | 13 |
| `recount` | 从一份报告自己的逐次尝试行复算头条计数，并与它的配置块核对 | 1、6 |
| `reliability` | 一个二分结果的方差里，题内与题间各占多少 | 5 |
| `resample` | 更多次重采样让区间更精细（但不改变它有多宽）；更多次重复不多出一个证据单位 | 24 |
| `sixdim` | 从一份已提交报告自己的行填出六维表，沉默的维度印成「未测量」 | 20 |
| `variance` | 一张小平衡表的方差成分：模型、harness、任务以及它们的交互 | 7 |
| `wilson` | Wilson 得分区间，以及按题与按次尝试的百分位自助法（bootstrap） | 8 |

还有一个模块挂在它们旁边，但它不是实验：`booklab.companion` 是路径助手（path helper）。它找到钉住的检出目录（`AGENT_HARNESS_EVAL`，默认 `../agent-harness-eval`），并加载其中一份报告，好让本书去读伴随仓库提交的文件，而不是把它们复制过来。`__init__.py` 只带包的说明，不印任何东西。

## 实验住在各章旁边

实验不是上表里的一条命令。它们住在各章旁边，放在 `labs/<slug>/` 下：每章的头行声明自己那一个（`<!-- lab: labs/NN-slug/labN_name.py -->`），脚本不带参数（或只带本章点名的那一个）就能跑，印出本章声称的数字，对不上就以非零码退出。用纸面练习的章则以 `labs/<slug>/NO_CODE.md` 代替脚本——第 4、21、30 章。`bash scripts/verify.sh` 会跑每一个实验，并拿它的退出码当判决。附录 C 列的是命令，不是实验：要找一个章让你做的练习，读那一章的头行和 `labs/<slug>/` 下的文件。

<!-- status: review -->
<!-- evidence: D -->
<!-- lab: labs/02-run-it-yourself/lab2_run_it_yourself.py -->

# 第 2 章　先把它跑起来：零花费的第一次测量

> **论点**：本书从伴随仓库报告里引用的每个测量数字，都能在一条不需要模型、不需要密钥、不需要网络的命令里重新算出来——伴随仓库的 {{num:companion_tests}}、两条读已提交 JSON 的 `heval` 命令，以及本书自己的 `booklab` 复算。
>
> **本章交付**：把钉住的检出放到书旁边，三条命令与它们各自印出的行，以及一条规矩——没重新跑过的数字只是引文。

## 这一章讲什么

第 1 章引用了一份报告和一个配对裁决。引用是便宜的；这一章要让你两样都能自己查，在一台笔记本上，不花一分钱。

整套东西只有两个仓库和一个程序。本书是一个仓库；它讲的测量住在第二个仓库 `agent-harness-eval` 里，那个仓库用 MIT 许可，除 Python 标准库之外没有任何依赖，并且把它跑过的每份报告都放在 `reports/` 下。一次测量就是一份逐次尝试一行的 JSON 文件；一个统计量就是作用在这些行上的一个小函数；而测试这些函数的套件离线就跑得完，比读一页书还快。

这是一个刻意的选择，也是本章要教的第一件事。一个除了再跑一遍模型之外无法复算输出的评估工具，只能靠信任它——而信任恰恰是第 1 章告诉你不该花在一张平表上的东西。当你能从眼前这些行里重新推出裁决，问题就从「我信不信这份报告」变成了「这些行真的这么说吗」——后者一个下午就能弄明白。

- [ ] 把伴随仓库放到书旁边
- [ ] 跑测试套件
- [ ] 问两个臂一个问题
- [ ] 数余量
- [ ] 不用那两条命令也能复算
- [ ] 哪些东西离不开伴随仓库之外

### 要点 1 · 把伴随仓库放到书旁边

首先要看的是目录布局，因为后面提到的每条路径都假设了它。把伴随仓库放在本书旁边，并检出到钉住的那次提交：

```bash
git clone https://github.com/yusiwen/agent-harness-eval.git ../agent-harness-eval
git -C ../agent-harness-eval checkout 87c4dc8
```

如果你把它克隆在别处，告诉 `booklab` 它在哪：`export AGENT_HARNESS_EVAL=/path/to/agent-harness-eval`。本书里的每条命令都用 Python 3.11 或更新版本，别的什么都不需要。

| 伴随仓库里的路径 | 住着什么 |
|---|---|
| `heval/` | 契约（`spec.py`）、投影（`project.py`）、统计（`stats.py`、`paired.py`、`headroom.py`、`repro.py`）、语料加载器、两个 harness 的适配器、判分器、CLI |
| `reports/` | 这个项目跑过的每一次测量，每次运行一个目录，JSON 加上它渲染出的 markdown |
| `tests/` | 离线套件——夹具与录下来的轨迹，没有模型，没有网络 |
| `spec/` | 整本书赖以站住的三个契约：一道任务、一次尝试、一份报告 |

为什么要钉住：`87c4dc8` 之后的提交可能挪动某个数字或新增一份报告，而引用一棵树的书写出来就必须说清是哪棵树。检查本书数字的门禁先查钉点；一旦伴随仓库的 HEAD 不再匹配 `facts/pins.toml`，数字检查在别的事情跑起来之前就失败。

两个仓库，两种寿命。伴随仓库是产出数字的代码，也是它产出过这些数字的证据；书是教这些数字的文字。把两者分开，工具就能按自己的节奏继续变化，而书只在某条引文被重新推出来的时候才动；读者也不必怀疑：自己被要求去跑的代码，是不是为了配某句话而改过。

**命名的失败模式——没有钉住的伴随仓库。** 症状：今天还存在的一份报告目录，明天换了一行，而有一章已经把这行教错了。修法是钉点加哈希：本书引用的每个报告文件都在 `facts/numbers.toml` 里带着 sha256，改过的文件会让门禁把记下的哈希和新的哈希并排报出来。

### 要点 2 · 跑测试套件

在伴随仓库的检出目录里：

```bash
cd ../agent-harness-eval
python3 -m unittest discover -s tests -t .
```

它最后几行是真实输出，里面那一个数字就是本书引用的那个：

```
Ran 191 tests in 1.494s

OK
```

秒数每次都不一样——不要拿你的时钟去比这一行——但数目不变：{{num:companion_tests}}。这些测试覆盖的是「在任何统计量能被相信之前必须先对」的那部分机器：录下来的轨迹能投影成中立记录的样子；汇总能从自己的行里重新推出来；配对检验和区间在答案已知的夹具上行为正确；语料加载器读两份语料而不写它们；适配器从两个不同产品里填出同一种记录。

拿投影测试当例子，看看一份夹具买到了什么。伴随仓库里放着一次真实运行录下来的轨迹，以及它应该变成的那条中立记录。测试把轨迹喂进投影函数，逐字段比对。一个适配器改动如果悄悄丢掉一个字段、改掉一个结束分类的名字，或者往一条本没有该字段的记录里填了默认值，这个比对就会断——在改动遇到任何服务商之前。

它一条也不需要模型或网络——这也是为什么同一套测试在 CI 上对每次推送到 `main` 和每个 pull request 跑三个 Python 版本。一个需要服务商的测试不是在测这个工具，它测的是服务商在不在线，失败的原因和代码一点关系都没有。

**命名的失败模式——不带密钥就跑不起来的套件。** 症状：新来的人听到的第一句话是先 export 一个 API key 再跑测试，而且不这么做就有一半被跳过。修法是让离线的那一半成为真正的那一半：每个适配器一份录下来的夹具，实跑只作为可选的集成检查。

### 要点 3 · 问两个臂一个问题

现在是从已提交数据里产出裁决的第一条命令。跨厂商那次运行的两份单臂报告——每个厂商一个模型、十六道题、一次重复——被变成一次配对比较：

```bash
python3 -m heval paired reports/m7-2026-11-24/arm-flash.json reports/m7-2026-11-24/arm-glm.json
```

```
# Paired comparison

`flash` against `glm`, paired by task. Both tests resample **tasks**: repetitions of one task are correlated, so resampling attempts would report an interval narrower than the data supports.

- tasks in common: **16**

## Verdict

**Indistinguishable.** The 95% interval on the pass-rate difference contains zero, so this data does not say one arm is better than the other — which is a statement about the corpus as much as about the arms.

**And it could not have said otherwise**: 3 task(s) disagreed, and exact McNemar needs 6 before an all-one-way split reaches p < 0.05. This corpus is too small for the question, not the models too close.

| Test | Statistic | Reading |
| --- | --- | --- |
| Pass-rate difference | +0.188 | 95% interval [+0.000, +0.375], 16 tasks |
| McNemar (exact) | p = 0.250 | 3 task(s) `flash` solved alone, 0 `glm` |
```

把那段裁决读仔细，它同时做了两件事。它说这两个臂分辨不出来，也说了这份语料本来就小到分辨不出来：{{num:m7_discordant}} 道题有分歧，需要 {{num:m7_needed}} 道，检验给的是 {{num:m7_p}}，差值区间一直伸到 {{num:m7_diff_interval}}。让这个裁决一点都不意外的每臂解出数是 `flash` {{num:m7_flash_solved}}、`glm` {{num:m7_glm_solved}}，两个数都印在同一份运行的渲染报告里。

配对检验其实一次算了两样东西，在相信那个裁决之前值得把两样都点出来。精确 McNemar 只看两个臂有分歧的那些题，问这么多分歧全朝同一个方向出现，是不是偶然；自助法重采样任务，在通过率之差上给出一个区间——重采样的单位是任务不是尝试，因为同一道题的重复是相关的。一项检验可以说「分歧有倾向」，另一项可以说「区间仍然贴着零」，工具把两项都印出来，好让它们之间的不一致被看见，而不是被平均掉。

有一个说法要读得紧一点：这里的「无法区分」是一句关于这份语料的话。第 27 章会把一张平表的三种含义分开——真的没差别、小到说不出话、配置弄坏了——而上面这段输出是第二种，工具把它印出来，就是为了不让人误读成第一种。

**命名的失败模式——把「无法区分」读成「一样」。** 症状：一句「两个模型表现相同」写在某个检验旁边，而那个检验自己的输出就点名了撑不起这句话的样本量。修法是每次把阈值那行和裁决一起引：三道有分歧，需要六道。

### 要点 4 · 数余量

第二条命令回答的是关于语料的问题，不是关于臂的。合并报告装着两个臂在十六道题上的记录；问每个臂有多少道题在任何一次重复里都没解出：

```bash
python3 -m heval headroom reports/m7-2026-11-24/merged.json
```

```
Headroom: tasks the arm did not solve in every repetition. The floor shown is **3**; report only — see `readiness()` for the gate.

| Arm | Headroom | Total | Verdict |
| --- | --- | --- | --- |
| `flash` | 0 | 16 | **too saturated** |
| `glm` | 3 | 16 | enough |

`glm` headroom tasks: `bowling`, `connect`, `palindrome-products` — defeated by final, timeout.

  Of those, 2 were defeated by a budget or a harness failure alone (`connect`, `palindrome-products`): the agent ran out, which is a statement about the budget.

  **1 were answered wrongly** (`bowling`): the run reached `final`, so the agent believed it was done. That is the only failure class that is evidence about capability rather than about a limit.
```

看数字之前先注意两件事。第一，这条命令的退出码是 1 不是 0：有臂低于三条题的门槛，它拒绝把这个运行叫作「就绪」。那是一个关于「就绪」的拒绝，不是崩溃——而从不看退出码的读者会漏掉工具其实是有意见的。症状是只读表格的脚本：它看到 `glm` 是 3/16，就把这次运行记成「就绪」，而工具已经拒绝了。第二，余量是单向的：`flash` 报 {{num:m7_headroom_flash}}，`glm` 报 {{num:m7_headroom_glm}}。一个饱和的臂什么也不说明语料还能不能分辨，它只说明这个臂把它全解了。打败 `glm` 的三道题是 {{num:m7_headroom_tasks}}——一道答错，两道跑干了。

留意余量回答的是谁的问题。它是语料主人为了问「有没有哪道题能打败默认 agent」而引入的——一个关于语料的好问题，和「这份语料能不能把两个臂分开」不是同一个问题。本书有意把两者分开：一份参考臂已经饱和的语料（那个臂的余量是零），对一个更弱的臂仍然可能有分辨力，因为更弱那个臂的失败根本没有被数进参考臂的那个数里。

**命名的失败模式——把余量读成能力分。** 症状：某个臂旁边印着一个 0 的余量，被引成「这个臂更强」；或者一个 3 被引成「这份语料很难」。余量数是相对于某个臂的题数；修法是读它的时候把臂名一起读，并且把失败类别一起读。

### 要点 5 · 不用那两条命令也能复算

上面两条命令信任的是 `heval` 自己的渲染。本书自己的算术不这么做：它读同一份 JSON，用你坐下就能读完的代码从行里重新算。对余量这个问题：

```bash
python3 -m booklab.headroom reports/m7-2026-11-24/merged.json
```

```
arm flash: headroom 0 of 16 (too saturated)
arm glm: headroom 3 of 16 (enough)
  glm headroom tasks: `bowling` (final), `connect` (timeout), `palindrome-products` (timeout)
summary: flash 0/16 · glm 3/16
```

同样的计数、同样的题，还多了一道对合并报告配置块的核对：如果行和配置块对不上，命令会印一行 `MISMATCH` 并以非零码退出。第 1 章的 `booklab.recount` 对另一份报告做的是同一件事。

想看这项检查的价值，可以自己试一次失败：复制一份报告，把其中一行的 `pass` 改掉，重新跑复算——每臂的计数动了，配置块对不上了，命令带着指名道姓的 mismatch 以非零码退出。一个拿到什么就印什么的渲染器，会照样印出一张干净的表。

正是这种独立性让这一对都有价值。一个工具和一本书口径一致，只因为书 import 了工具，那什么也证明不了；一本书用自己一个很小的程序从同一批行里重新算出同一个数，才算真的检验了这批行。两边一旦不一致，其中一个是错的，而不一致本身就是屏幕上最有用的信息。

**命名的失败模式——只会跟着工具重复的检查。** 症状：两份输出一模一样，因为其中一份是从另一份抄来的，而且没有任何东西能注意到同一行在两边同时错掉。修法是针对原始行写一份独立的复算，带上它自己的断言和它自己的退出码。

### 要点 6 · 哪些东西离不开伴随仓库之外

`heval` 里有两样东西单靠已提交的 JSON 跑不起来，知道具体是哪两样值得，这样「离线」才是一个你能查证的断言而不是一种气氛：

| 命令 | 额外需要什么 | 本书什么时候用到 |
|---|---|---|
| `heval run` | 一个语料目录，以及真实臂所需的模型路由与密钥 | 可选；附录 C |
| `heval verify` 与 `heval repro --reference` | TinyCode `eval/` 里的参考基线 | 可选；附录 C |

其余全部——`paired`、`headroom`、`render --out`、`project`、同一臂两份报告的 `compare`，以及整套离线测试——读的都是检出里已经有的文件。如果你的 shell 从别的解释器里导出了 `PYTHONPATH`，在命令前面加 `env -u PYTHONPATH`；这是一个健康的检出看起来坏掉的最常见原因。

这一章留给你的规矩就是这条。一个你重新跑过的数字才轮到你引用；一个你只是读到的数字是引文，而这两者的区别会在第一次重新生成报告、某个数字动了的时候现出来。第 30 章会把这个习惯变成一次审计：六项检查，告诉你一份评估没测什么。

## 自测

1. 本章三条命令里哪几条能在一台没有网络的笔记本上跑，各自还需要什么？
2. `heval headroom` 在合并报告上退出码是 1。这是命令失败，还是关于这次运行的一个裁决？
3. `heval` 已经印出同样的计数了，本书为什么还要留一份自己的 `booklab` 复算？

## 和前后章的关系

第 1 章用了那张平矩阵和那道阈值；这一章把两条命令交到你手里，让你能把两者都复现。从这里开始书回到理论：第 3 章推导后面每一章都要借用的五个统计概念，第 4 章问「解出」到底是一次什么测量。

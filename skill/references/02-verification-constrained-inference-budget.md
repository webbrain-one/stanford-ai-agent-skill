# 02 · 验证约束下的测试时预算分配

**中文** | [English](en/02-verification-constrained-inference-budget.md)

> 路由问题：固定延迟、token 或成本下，推理预算应花在并行采样、顺序修订、验证还是融合上？
>
> 证据候选：core `f04`, `p09`；support `f03`, `f05`, `f06`, `p04`, `p05`, `p07`, `p08`；cases `c01`, `c04`, `c05`, `c06`, `c20`, `c21`；boundaries `ce04`, `ce05`, `ce06`, `ce07`, `ce08`, `ce26`；terms `g04`, `g05`, `g06`。

## R — 原文（Reading）

> “If you have a bunch of samples, we still need to know which one of them are the correct ones... there is a large difference between majority voting... and what we could possibly get if we had a perfect verifier.”
>
> 自译：得到一批样本后，仍然必须知道哪些才正确；多数投票的效果，与拥有完美验证器时可能达到的效果之间存在巨大差距。
>
> — Stanford CS329A, Part 2, 00:12:20（候选 `f04`）· [官方视频](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=740s)

> “After that, they're not getting a lot of benefit... the verifier fails to track what's best... the precision of the verifier drops.”
>
> 自译：超过某一点后，继续增加候选已没有多少收益；验证器无法继续识别最优答案，其精度开始下降。
>
> — Stanford CS329A, Part 3, 00:14:26（候选 `p09`）· [官方视频](https://www.youtube.com/watch?v=p7TdPUcPoik&t=866s)

## I — 方法论骨架（Interpretation）

测试时扩展不是“让模型多想一会儿”，而是在不更新权重的前提下，把有限预算分配给生成、修订、搜索、验证、排序和融合。

预算决策必须同时观察两条曲线：`coverage/pass@k` 表示 k 个候选里是否至少出现过正确答案；`selected accuracy` 表示真实系统能否把正确答案交付出来。两者的差就是 generation–verification gap。只看 coverage，会把“答案藏在候选池里”误报成端到端能力。

并行采样负责扩大路径多样性，顺序修订负责深化已有路径。困难任务通常更需要探索，简单任务可能一条路径修正就够，但没有适用于所有任务的固定比例。真正的优化目标是在质量、延迟、token 和成本约束下找到经验前沿。

验证器是预算分配的约束，而不是免费常量。候选池越大，极端误评分和近邻误判越容易被放大；当 selected accuracy 饱和或下降时，应停止增加候选，把预算转去改善证据或验证器。

## A1 — 课程中的应用（Past Application）

### 案例 1：Large Language Monkeys 与多数投票（`c01`, `c05`）

- **问题**：模型单次答错，不代表它在生成分布中完全没有正确解；但多采样后如何找到正确解仍未知。
- **使用**：课程把数学和代码任务的每题采样规模逐步扩大，比较 oracle coverage 与多数投票交付结果。
- **结论**：多数投票把频率当正确性；困难题的正确路径很稀有，因此在约 10–50 个样本后就会平台化。
- **结果**：coverage 继续增长而真实选择器落后，形成 generation–verification gap；大 N 只有配合可靠验证才有价值。[Part 1, 00:20:46](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1246s) · [Part 2, 00:16:36](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=996s)

### 案例 2：AlphaCode 从一百万程序筛到十个（`c20`）

- **问题**：竞赛每题只能提交少量答案，大量生成本身无法转化为比赛成绩。
- **使用**：AlphaCode 先大规模生成程序，再用测试过滤和语义行为聚类保留不同解法，最后压缩为很小的提交集合。
- **结论**：生成预算必须与测试、去重和选择预算共同设计；同质候选不增加有效覆盖。
- **结果**：课程用其端到端竞赛表现说明大规模采样的收益来自“生成 + 验证 + 多样性策展”，不是候选数量本身。[Part 7, 00:04:41](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=281s)

## A2 — 触发场景（Future Trigger）

### 何时使用

1. 为 best-of-N、self-consistency、并行 reviewer、反思或搜索选择 N、深度和预算。
2. 在固定 SLA 下比较“一条长推理”与“多条短候选”。
3. 发现 pass@k 在涨，但最终 top-1、用户成功率或 verifier precision 没涨。
4. 组合 generator、critic、ranker、verifier、fuser 时寻找质量—成本前沿。

### 语言信号

- “best-of-N 的 N 应该设多少？”
- “parallel sampling 还是 sequential revision？”
- “为什么采样越多，最终准确率没有提高？”
- “怎么分配 test-time compute / inference budget？”
- “如何在 latency、tokens、cost 和 quality 之间选配置？”

### 与相邻模块的边界

- 与 `01-agent-minimum-loop`：01 定义 agent 的目标、动作、反馈和停止；本模块只优化一个已定义推理任务的运行时计算。
- 与 `03-verification-signal-and-judge-audit`：本模块把 verifier 的实测性能当作预算约束；若要设计 ORM/PRM、校准 judge 或做 meta-verification，转到 03。
- 与 `05-verified-trajectory-training-gate`：本模块不更新模型权重；把筛出的轨迹用于 SFT/RL 属于 05。

## E — 可执行步骤（Execution）

1. **冻结任务、预算和交付指标**
   - 建立代表性留出集，记录单次生成 baseline；声明最大延迟、token、调用成本，以及最终交付质量指标。
   - **完成标准**：每个方案都能在同一数据、同一预算口径下与 baseline 比较。
   - **判停点**：若没有可复现的质量判据，不做大规模采样；先路由模块 03 建立或审计验证信号。

2. **测量验证器的可用区间**
   - 在已知标签的候选上测 precision、recall、排序稳定性和覆盖盲区；记录候选相似度或池大小变化时的性能。
   - **完成标准**：得到 verifier 可接受的最小精度和开始失准的候选规模，而不是只知道平均 judge 分。
   - **判停点**：若 verifier 不能优于简单基线，或高风险错误无法被检出，禁止扩大 N；转去补验证器或保留人工选择。

3. **画出生成与交付的双曲线**
   - 在 `k = 1, 2, 4, 8...` 等预算点同时测 oracle coverage/pass@k、selected accuracy、延迟、token 和成本；至少重复多次以估计方差。
   - **完成标准**：能够指出 coverage 的边际收益、generation–verification gap，以及 selected accuracy 的饱和点。
   - **判停点**：若 coverage 本身几乎不随 k 增长，停止测试时扩展；当前瓶颈更可能是基础模型能力或缺失知识。

4. **比较并行探索与顺序修订**
   - 在相同总预算下测试至少三个配置：更多独立候选、更多单路径修订、二者混合；如使用 fusion，必须重新验证融合产物。
   - **完成标准**：每个任务难度区间都有一个非支配配置，或有证据表明 baseline 已足够。
   - **判停点**：若某配置只增加成本而不改善 selected accuracy，将其从候选前沿移除，不继续调参。

5. **选择上限并设置线上熔断**
   - 选择满足 SLA 的质量—成本前沿点，写明最大 N/深度、预算分流规则，以及 verifier 精度或 selected accuracy 下降时的降级方案。
   - **完成标准**：配置包含可执行阈值、对照 baseline、预期增益、成本和回滚条件，并能在留出集复现。
   - **判停点**：达到 N 上限、边际增益低于预设阈值、verifier 饱和或 SLA 预算耗尽时立即交付当前最佳已验证结果。

## B — 边界（Boundary）

### 不要在以下情况单独使用

- 输出高度主观、反馈慢或没有可信标签：增加候选无法证明质量提高，应先解决验证问题。
- 正确路径不在基础模型支持域：pass@k 曲线近乎水平时，继续采样不能替代更强模型、检索或训练。
- 高风险且不可逆的决策：即使 best-of-N 提升，也不能替代人工门禁和执行控制。
- 目标是把经验写回权重：测试时预算实验可提供数据，但训练准入与稳定性应交给模块 05。

### 失败模式与局限

- **多数投票漏掉稀有正确解（`ce04`）**：一致不等于正确，尤其在困难长尾任务上。
- **单元测试伪覆盖（`ce05`）**：通过现有测试只证明覆盖到的行为；需隐藏测试或独立审查。
- **基础能力上限（`ce06`）**：测试时搜索主要开采已有分布，不能假定无限预算会创造缺失能力。
- **架构搜索成本陷阱（`ce07`）**：generator/critic/ranker/fuser 的组合呈乘法增长，并可能过拟合留出集。
- **大候选池放大 verifier 错误（`ce08`）**：取最高分会放大少量极端误评分，selected accuracy 可能随 N 下降。
- **同质化与选择瓶颈（`ce26`）**：十倍样本若没有增加独立语义路径，就没有增加有效搜索空间。
- 课程中的强结果主要来自数学、代码和竞赛等快速验证领域；不要把其收益率直接外推到创作、法律、政策或社会互动。

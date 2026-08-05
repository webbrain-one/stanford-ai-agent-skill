# 验证信号分层与 Judge 审计

**中文** | [English](en/03-verification-signal-and-judge-audit.md)

## R — Reading（课程原文）

> “It's about the correctness of the solution, of the entire solution, whereas the process one assigns a different reward per step of the optimization problem.”

— Part 3, [00:22:20](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1340s)

自译：结果奖励判断整个解答是否正确；过程奖励则对求解过程中的不同步骤分别给出奖励。

> “The assumption in Weaver is that each verifier captures independent aspect of the correctness.”

— Part 3, [00:58:10](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3490s)

自译：Weaver 的前提是，每个验证器捕捉的是正确性的不同且独立的侧面。

> “Do these identified issues actually exist? Does the score follow from the issue?”

— Part 9, [00:19:17](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1157s)

自译：这些被指出的问题真的存在吗？给出的分数确实能由这些问题推出吗？

## I — Interpretation（方法解释）

验证不是一个统一的“打分器”，而是一组针对不同对象的信号。
先分清要验证的是最终结果、过程步骤，还是验证器自己的判断。
终局清晰、过程短时，ORM 可以做低成本基线；错误会沿步骤传播时，需要 PRM 或执行证据。
可计算、可执行的部分优先交给测试、编译器、计算器或环境，而不是全交给语言模型判断。
多个弱验证器只有在错误来源足够不同、并经过校准时，组合结果才增加证据。
高风险场景中，还要审计 judge 指出的缺陷是否存在，以及评分是否与缺陷相称。
因此目标不是叠更多 judge，而是构造一条能暴露盲区、可追溯、可校准的验证链。

## A1 — Past Application（课程案例）

1. **Math-Shepherd（c09）**：逐步人工标注昂贵，于是从中间步骤继续 rollout，用最终成功率生成过程标签并训练 PRM；它在 MATH 上改善候选选择与 RL，但课程同时指出，小样本会漏掉稀有正确路径，错误步骤也可能被后续挽救。
2. **Weaver（c10）**：单个 ORM、PRM 或 LLM judge 都不够稳定，系统先归一化、过滤并估计多个弱验证器的可靠性，再加权选答案；收益依赖错误近似独立，同源 judge 的一致不能算新增证据。
3. **DeepSeekMath-V2（c27）**：定理证明的 verifier 可能编造缺陷或给出无依据分数，于是加入 meta-verifier 检查“问题是否真实”和“评分是否由问题推出”；迭代训练中证明表现继续改善，但证据仍主要来自易验证的数学领域。

## A2 — Future Trigger（何时调用）

### 适用情境

- 正在选择 ORM、PRM、规则、执行器、LLM-as-a-Judge 或人工复核的组合。
- 自动评测分数很好，但人工抽检发现理由错误、引用无关或隐藏测试失败。
- 多个 judge 一致通过，需要判断这是独立证据还是共享模型偏差造成的虚假共识。
- 准备把 judge 分数用作候选选择、训练奖励或自动审批依据。
- 高风险输出需要检查“批评是否属实”和“分数是否有证据支撑”。

### 语言信号

“这个 judge 靠谱吗”“ORM 还是 PRM”“怎么设计 reward/verifier”“通过测试就算正确吗”“多个评审都同意能信吗”“audit the judge”“verify the verifier”“reward hacking”。

### 与相邻模块的区别

- 要决定**推理时计算预算**如何分给生成、搜索和选择，使用 `verification-constrained-inference-budget`；本模块把验证器质量当作待设计和审计的对象。
- 要决定**验证后的轨迹能否进入 SFT/RL**，使用 `verified-trajectory-training-gate`；本模块只判断信号是否可信。
- 要做**检索报告的来源覆盖和 claim–citation 审计**，使用 `evidence-gap-research`；本模块处理一般 reward、judge 与 verifier。

## E — Execution（执行步骤）

1. **定义被验证对象。** 写清最终结果、关键中间步骤、外部事实与 judge 理由各自需要什么证明。完成标准：形成“对象—错误代价—验收信号”表，每个高风险对象至少有一个信号。若连可观察结果都无法定义，停止自动化验证并请求领域负责人给出验收标准。
2. **建立最便宜的外部基线。** 为可执行部分接入单元测试、编译器、计算器、模拟器、数据库约束或隐藏样例；为主观部分写明 rubric。完成标准：每个信号都有输入、输出、覆盖范围和失败含义。若只有模型自评分，标记为弱证据，不允许直接高风险放行。
3. **按错误传播选择粒度。** 短任务先用 ORM；多步任务在不可恢复的关键节点加入 PRM、状态断言或工具观察，并保留终局检查。完成标准：能说明每个过程检查将阻断哪类“过程错但结果碰巧对”的路径。若过程不可观察且终局也不可可靠判断，停止扩展生成或训练。
4. **校准单个验证器。** 用独立保留集统计误报、漏报、置信度校准和分群表现，并人工审阅高分错误。完成标准：阈值、适用域和不可接受错误率被记录。若高风险漏报超过业务上限，停止自动审批，转人工或补强外部验证。
5. **审计组合信号。** 记录各 verifier 的模型家族、数据、提示和工具来源，测量分歧与相关错误；只对能提供新增信息的信号加权。完成标准：每个新增 verifier 都能在保留集上纠正一类现有系统漏检。若所有信号高度相关，停止增加投票数量。
6. **对高风险判断做元验证。** 逐条定位 verifier 指出的缺陷，检查证据是否存在、严重度是否支持分数，并用专家小样本持续校准。完成标准：结论可回溯到原输出与证据，且 meta-verifier 的错误也被记录。达到预设置信度才放行；否则返回“不确定”并升级人工处理。

## B — Boundary（边界与失败模式）

- 不要把“最终答案正确”当作“推理过程正确”；这会把捷径、幻觉或不可迁移理由写成正样本（ce09）。
- rollout 不是天然真值：样本太少会误伤稀有正确路径，错误步骤也可能被后续步骤救回来（ce10）。
- 多个同源 judge 的共识不等于独立验证；共享基座、训练数据和 rubric 会制造虚假信心（ce11）。
- 自我批评可能只做表面改写并过度自信，必须保留外部工具证据或人类校准（ce16）。
- meta-verifier 仍可能与 verifier 共享盲点；它是高风险升级层，不是无限套娃或通用真值机（ce34）。
- 本模块不决定采样次数或搜索预算，那是 `verification-constrained-inference-budget`；不决定训练算法或是否更新权重，那是 `verified-trajectory-training-gate`。

来源映射：`f08`, `f10`, `f28`, `p06`, `p10`, `p11`, `p12`, `p16`, `p35`; 案例 `c07`, `c09`, `c10`, `c13`, `c27`; 反例 `ce09`, `ce10`, `ce11`, `ce16`, `ce24`, `ce34`。

# 01 · 可验证停止的 Agent 最小闭环

**中文** | [English](en/01-agent-minimum-loop.md)

> 路由问题：这个系统是否形成了 agent？它的最小闭环缺了什么？
>
> 证据候选：core `f01`, `p02`；support `f02`, `f11`, `f12`, `f13`, `p01`, `p03`, `p13`, `p15`, `p21`；cases `c02`, `c11`, `c12`；boundaries `ce02`, `ce12`, `ce13`, `ce14`, `ce15`；terms `g01`, `g02`, `g10`, `g11`。

## R — 原文（Reading）

> “The model can be given a goal. And it will plan out the steps that it will go interact with the environment. And based on the feedback, it will correct its steps until it achieves the goals or it will come back and say, I cannot achieve the goal.”
>
> 自译：模型接到目标后，会规划步骤、与环境交互，并根据反馈修正行动，直到达成目标，或明确返回“无法达成”。
>
> — Stanford CS329A, Part 1, 00:42:34（候选 `f01`）· [官方视频](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2554s)

> “Even when you give the model a goal, it has to clarify the user intent... Oftentimes, it needs some form of verification... clarifying the user intent so that it knows what to go look for and how to verify starts to become important.”
>
> 自译：即使已经给出目标，模型仍要澄清用户意图，而且通常需要某种验证；先弄清要找什么、如何验证，越来越重要。
>
> — Stanford CS329A, Part 1, 00:53:01（候选 `p02`）· [官方视频](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3181s)

## I — 方法论骨架（Interpretation）

Agent 不是“多调用几次 LLM”，而是一个有状态、受约束、能判停的控制系统。

最小闭环由六个对象组成：可执行的目标规格、允许的动作、环境状态、动作后的观察、验证规则和终止状态。目标先从用户语言转成可验收规格；动作只能从明确许可的集合中选择；每次行动都必须产生可被后续决策读取的外部观察。系统据此更新状态、纠正下一步，而不是继续沿最初计划盲走。

闭环必须同时定义成功出口和失败出口。`completed` 需要证据满足完成标准；`blocked` 要说明缺少的信息或权限；`failed` 要保存最后状态和失败证据。没有显式终止协议的“自我纠错”只是无界重试。

工作流可以是人工预设的 agentic workflow；不必夸大为完全自主 agent。关键判断不是名称，而是系统能否在反馈后改变后续行动，并可靠地停止。

## A1 — 课程中的应用（Past Application）

### 案例 1：Claude Code 式编码工作流（`c02`）

- **问题**：单次代码生成无法保证修改符合意图，也无法知道代码是否可运行。
- **使用**：中央 LLM 先规划，再发起后续调用，最后用单元测试等 verifier 读取真实执行反馈。
- **结论**：计划、行动和测试必须连成控制流；模型自评不能替代环境观察。
- **结果**：课程用它说明单次模型调用如何升级为可纠错的编码 agent 工作流。[Part 1, 00:46:34](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2794s)

### 案例 2：ReAct 在 WebShop 中行动（`c11`）

- **问题**：购物任务要求连续搜索、选择和环境交互，纯内部推理没有当前页面状态。
- **使用**：ReAct 交替生成 reasoning、受约束 action 和 observation，把环境结果送回下一步。
- **结论**：外部观察能提供 grounding，但动作空间和步骤数仍会造成误差级联。
- **结果**：课程展示 ReAct 优于纯行动等基线，但仍落后于人类专家，证明“形成闭环”不等于“已经可靠”。[Part 4, 00:05:03](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=303s)

## A2 — 触发场景（Future Trigger）

### 何时使用

1. 从零设计带工具、检索、文件修改或环境交互的 agent。
2. 审查现有“agent”为什么会偏航、循环、过早结束，或无法报告阻塞。
3. 把模糊请求转成可执行目标，并定义完成、失败和升级人工的条件。
4. 判断一串 LLM 调用究竟是静态 workflow，还是能依据观察重规划的 agent。

### 语言信号

- “帮我设计一个最小 agent loop / minimum viable agent。”
- “这个 agent 应该怎么判断做完了？”
- “为什么它一直重试 / 不会根据工具结果改计划？”
- “需要哪些 state、action、observation 和 stop condition？”

### 与相邻模块的边界

- 与 `02-verification-constrained-inference-budget`：本模块定义闭环是否完整；02 在闭环已经存在后，决定一次请求该花多少推理预算。
- 与 `03-verification-signal-and-judge-audit`：本模块只要求存在可信完成判据；验证器的选型、分层和 judge 审计由 03 处理。
- 与 `04-dependency-reversibility-execution-control`：本模块解决最小单循环；多分支依赖、回滚和不可逆外部动作交给 04。

## E — 可执行步骤（Execution）

1. **把请求写成目标契约**
   - 记录期望产物、硬约束、非目标、所需输入和可观察的完成标准；对关键歧义提出最少量澄清问题。
   - **完成标准**：每个目标都能被一个测试、证据条件或明确人工验收动作判定。
   - **判停点**：若关键意图仍有两种会导致不同外部动作的解释，停止执行，返回 `blocked: ambiguous_intent`。

2. **限定动作面并建立状态**
   - 列出允许的工具/动作、参数约束、权限、每个动作可能改变的对象，以及需跨步骤保留的状态字段。
   - **完成标准**：每个计划步骤都映射到一个获准动作，动作结果有确定的状态更新位置。
   - **判停点**：若完成目标需要未授权、不可观察或无法约束的动作，停止并请求权限或改写目标。

3. **在行动前绑定反馈和验收**
   - 为每类动作定义预期 observation；为最终产物定义独立于模型自述的 verifier，并标出验证盲区。
   - **完成标准**：每个动作都有“成功/失败/未知”三态反馈，最终完成标准至少有一个可执行检查或指定的人类验收者。
   - **判停点**：若关键结果没有可信反馈源，不进入自动循环；返回 `blocked: unverifiable_outcome`，必要时路由到模块 03。

4. **运行有界的 act → observe → update 循环**
   - 每轮只选择一个当前获准动作，记录输入与观察，更新状态，再决定继续、改路或终止；预先设置轮次、时间、token 和成本上限。
   - **完成标准**：轨迹中的每次状态变化都能追溯到环境观察，且预算计数持续更新。
   - **判停点**：验证通过则进入步骤 5；同一失败状态重复、预算耗尽或安全边界触发时，立即停止，不再让模型自由重试。

5. **输出可审计的终态**
   - 返回 `completed`、`blocked` 或 `failed`，附完成证据、最后状态、已执行动作、剩余缺口和建议下一步。
   - **完成标准**：状态标签与证据一致；接手者无需重放整段对话即可判断为何停止。
   - **判停点**：写出终态记录后结束调用；不得在同一轮重新开启隐式循环。

## B — 边界（Boundary）

### 不要在以下情况单独使用

- 纯信息查询或一次确定性工具调用：普通函数/工作流更简单，不必包装成 agent。
- 已经明确是复杂 DAG、并行分支或不可逆外部动作：最小闭环不提供足够的依赖、回滚和审批控制，应组合模块 04。
- 主要问题是“该相信哪个 judge”或“如何分配 best-of-N”：分别路由模块 03 或 02。

### 失败模式与局限

- **静态工作流冒充自主 agent（`ce02`）**：固定图能自动化已知分支，却未必能处理新状态；如实标注 autonomy 水平。
- **无外部观察的推理幻觉（`ce12`）**：更长的 chain of thought 不能提供当前环境事实。
- **动作空间过大与误差级联（`ce13`）**：先路由、分层或缩小动作集合；不要把所有工具一次性交给模型。
- **噪声反馈导致重复循环（`ce14`）**：观察需带来源和置信度；重复状态必须触发回退或停止。
- **公开测试泄漏（`ce15`）**：可见反馈适合修复，不应同时充当唯一的最终质量证明。
- 课程案例偏向代码、数学、检索等快速反馈环境；在创作、政策或社会互动等慢反馈/主观领域，闭环结构仍适用，但 verifier 可能贵、慢且意见不一致，不能宣称自动自我改进已经成立。

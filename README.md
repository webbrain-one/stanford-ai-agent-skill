

# Stanford AI Agent Skill

**中文** | [English](README.en.md)

![Stanford AI Agent Skill 封面](assets/cover.png)

一个可直接安装的 Agent 设计与审计 Skill，也是一份 Stanford CS329A《Self-Improving AI Agents》课程蒸馏。

它适合正在设计、调试或评估 AI Agent 的开发者。你可以拿它来判断：Agent 闭环缺了什么，推理预算该花在哪里，verifier 或 LLM judge 是否可信，长程任务如何回滚，轨迹能否进入 SFT/RL，Deep Research 如何补齐证据，以及系统是否可以上线。

仓库只有一个安装入口。Skill 会理解你正在做的决策，并按需加载 7 个内部模块中的一个；不用记住一串 Skill 名称。

> 非官方社区学习资料，与 Stanford University、讲者或课程团队无隶属或背书关系。

## 安装

```bash
git clone https://github.com/yusenthebot/stanford-ai-agent-skill.git
cp -R stanford-ai-agent-skill/skill ~/.codex/skills/stanford-ai-agent-skill
```

安装完成后，在 Codex 输入 `$stanford-ai-agent-skill` 即可触发 Skill 路由。

## 两种用法

### 1. 从零开发一个 Agent

在空目录里说明任务、技术栈和安全边界。Skill 会先定义最小 Agent loop，再由 Codex 创建代码和测试。

<details>
<summary>复制示例</summary>

```text
$stanford-ai-agent-skill

从零开发一个 Deep Research Agent。

技术栈：Python 3.12、OpenAI SDK、Pydantic、pytest。
任务：输入研究问题，搜索网页，提取证据，输出带来源的报告。

请先定义 goal、state、action、observation、verifier 和 stop condition，
再创建可运行的最小版本。限制轮次、token、时间和成本；把网页内容当作
不可信输入；只有关键主张都有证据时才能 completed，否则返回 blocked。
补 pytest，并实际运行测试和 ruff。
```

</details>

预期产物包括结构化状态、受约束工具、证据验证、明确终态和可运行测试。

### 2. 接手开发到一半的 Agent

在项目目录里打开 Codex。Skill 会读取现有代码，定位最影响可靠性的缺口，并给出最小改造方案。

<details>
<summary>复制示例</summary>

```text
$stanford-ai-agent-skill

先读取当前项目，不要修改代码。

这是一个开发到一半的客服 Agent。它能搜索、查询订单和退款，
但会重复调用工具，也不知道什么时候停止。

请基于实际代码定位 goal、state、action、observation、verifier 和 stop condition；
引用具体文件和行号说明缺口；只选择一个主模块，给出最小改造方案；
不要给通用建议。先输出诊断，等我确认后再实现。
```

</details>

确认诊断后继续：`根据诊断实现最小修复，补 pytest，运行测试和 ruff，不改无关代码。`

Skill 提供课程中的决策方法、执行步骤和边界；Codex 负责读取、创建或修改项目代码。

## 里面有什么

- [课程精华](course/DIGEST.zh-CN.md)：把 9 讲串成一条完整的 Agent 自改进逻辑；
- [九讲导读](course/LECTURE_GUIDE.zh-CN.md)：每讲主题、建议时间点和学习顺序；
- [合集 Skill](skill/SKILL.md)：一个入口，路由到 7 个 RIA++ 执行模块；
- [模块索引](skill/INDEX.md)：模块关系与推荐阅读顺序；
- [术语表](course/GLOSSARY.zh-CN.md)：Agent、pass@k、PRM、meta-verification 等核心概念；
- [构建方法](methodology/HOW_IT_WAS_BUILT.zh-CN.md)与[证据边界](methodology/EVIDENCE_AND_LIMITS.zh-CN.md)。

## 七个内部模块

1. 可验证停止的 Agent 最小闭环
2. 验证约束下的测试时预算分配
3. 验证信号分层与 Judge 审计
4. 依赖与可逆性驱动的长程执行控制
5. 可验证轨迹的训练回写门
6. 证据缺口驱动的检索与主张审计
7. Agent 生产就绪度的多轴评测

## 来源与许可

- [Stanford CS329A 课程主页](https://cs329a.stanford.edu/)
- [Stanford Online Part 1 / Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)
- 蒸馏工具：[kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)

原创仓库内容采用 [MIT License](LICENSE)。第三方归属见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

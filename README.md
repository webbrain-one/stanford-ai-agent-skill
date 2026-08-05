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

## 在开发到一半的 Agent 项目里使用

在项目目录里打开 Codex，先让 Skill 阅读现有实现并定位主要缺口：

```text
$stanford-ai-agent-skill

先读取当前项目，不要修改代码。

这是一个开发到一半的客服 Agent。目前可以调用搜索、订单查询和退款工具，
但经常重复调用工具，也不知道什么时候应该停止。

请基于实际代码：

1. 判断最小 Agent loop 是否完整；
2. 找出目标、状态、动作、观察、验证和停止条件分别在哪里；
3. 引用具体文件和行号说明缺口；
4. 只选择一个主模块，给出最小改造方案；
5. 不要给通用建议。
```

它会从真实代码中指出类似这些问题：缺少结构化 `AgentState`、工具结果没有写回状态、完成条件依赖模型自述、循环没有预算上限，或者退款动作没有证据和审批门禁。

确认诊断后，让 Codex 直接修改当前项目：

```text
$stanford-ai-agent-skill

根据刚才的审计，直接实现最小闭环：

- 新增结构化 AgentState；
- 为工具结果定义 success / failed / unknown；
- 增加 completed / blocked / failed 三种终态；
- 设置最大轮次、token 和时间限制；
- 缺少订单证据或人工批准时禁止 refund_order；
- 补 pytest，并运行测试和 ruff；
- 不要修改无关代码。
```

Skill 提供课程中的决策方法、执行步骤和边界；Codex 负责读取并修改你当前项目里的代码。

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

<details>
<summary>维护与验证</summary>

- `scripts/validate_release.py` 由 GitHub Actions 调用，检查双语文件、引用、相对链接和发布边界。
- `audit/` 保存模块筛选、路由盲测和宿主加载记录，不参与 Skill 运行。

</details>

## 来源与许可

- [Stanford CS329A 课程主页](https://cs329a.stanford.edu/)
- [Stanford Online Part 1 / Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)
- 蒸馏工具：[kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)

原创仓库内容采用 [MIT License](LICENSE)。第三方归属见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

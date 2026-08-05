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

调用示例：

```text
$stanford-ai-agent-skill 我们的 pass@16 很高，但 best-of-16 反而变差。推理预算应该怎么分？
```

## 里面有什么

- [课程精华](course/DIGEST.zh-CN.md)：把 9 讲串成一条完整的 Agent 自改进逻辑；
- [九讲导读](course/LECTURE_GUIDE.zh-CN.md)：每讲主题、建议时间点和学习顺序；
- [合集 Skill](skill/SKILL.md)：一个入口，路由到 7 个 RIA++ 执行模块；
- [模块索引](skill/INDEX.md)：模块关系与推荐阅读顺序；
- [术语表](course/GLOSSARY.zh-CN.md)：Agent、pass@k、PRM、meta-verification 等核心概念；
- [构建方法](methodology/HOW_IT_WAS_BUILT.zh-CN.md)与[证据边界](methodology/EVIDENCE_AND_LIMITS.zh-CN.md)。

```text
stanford-ai-agent-skill/
├── course/       # 中英双语课程、导读、术语
├── skill/        # 单一入口、双语 reference、路由测试
├── methodology/  # 构建方法与证据边界
├── audit/        # 通过与淘汰记录
└── assets/       # 原创封面
```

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

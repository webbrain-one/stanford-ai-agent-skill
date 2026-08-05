# Stanford AI Agent Skill

![Stanford AI Agent Skill cover](assets/cover.png)

一个可安装的 AI agent 设计与审计 Skill，也是一份 Stanford CS329A《Self-Improving AI Agents》中文课程蒸馏。

适合正在做 agent workflow、tool use、test-time scaling、verifier、post-training、Deep Research 或 agent eval 的开发者。仓库包含一个合集 Skill、7 个按需加载的方法模块、9 讲中文导读、带时间戳的证据链接，以及完整蒸馏方法。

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

合集会先判断你正在做哪类决策，只加载对应 reference；不需要安装或记住 7 个 Skill 名称。

## 里面有什么

- [中文课程精华](course/DIGEST.zh-CN.md)：按课程论证链整理的 9 讲蒸馏；
- [九讲导读](course/LECTURE_GUIDE.zh-CN.md)：每讲主题、建议时间点和学习顺序；
- [合集 Skill](skill/SKILL.md)：一个入口，路由到 7 个 RIA++ 执行模块；
- [模块索引](skill/INDEX.md)：依赖关系与推荐阅读顺序；
- [术语表](course/GLOSSARY.zh-CN.md)：Agent、pass@k、PRM、meta-verification 等 20 个术语；
- [蒸馏技术栈](methodology/HOW_IT_WAS_BUILT.zh-CN.md)：字幕、五路提取、三重验证、时间窗检查和盲测；
- [证据与局限](methodology/EVIDENCE_AND_LIMITS.zh-CN.md)：哪些结论有证据，哪些不能从课程外推。

```text
stanford-ai-agent-skill/
├── course/       # 中文课程、导读、术语
├── skill/        # 单一入口、7 个 reference、路由测试
├── methodology/  # 蒸馏流程与证据边界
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

## 如何蒸馏

先确认 Stanford Online 的完整 9 讲，再处理 93,684 词官方英文 CC。`cangjie-skill` 用五路 extractor 得到 155 个候选；三重验证把 68 个方法候选收敛为 7 个模块。自动校验确认 155/155 条短引文能回到对应视频，412/412 个引文片段落在声明的时间窗。

仓库不发布完整字幕、幻灯片或视频副本。公开内容只保留原创中文综合、短引文、官方链接、时间戳和审计记录。

## 来源与许可

- [Stanford CS329A 课程主页](https://cs329a.stanford.edu/)
- [Stanford Online Part 1 / Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)
- 蒸馏流程：[kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)

原创仓库内容采用 [MIT License](LICENSE)。第三方归属见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

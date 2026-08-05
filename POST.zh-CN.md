我把 Stanford CS329A《Self-Improving AI Agents》9 讲整理成了一份中文课程，也做成了一个能直接安装的 Agent Skill。

处理过程没有停在视频摘要：93,684 词字幕先保留时间轴，再用 `cangjie-skill` 做五路提取、三重验证和 RIA++ 构造。155 个候选最后收敛成 7 个内部模块，覆盖 agent loop、推理预算、verifier、长程执行、训练回写、Deep Research 和生产评测。对外只装一个 `stanford-ai-agent-skill`，需要哪个模块就加载哪个。

仓库也放了这套蒸馏的技术栈、触发测试和审计记录。完整字幕没有公开，课程结论都尽量回到 Stanford Online 原视频时间戳。

项目：https://github.com/yusenthebot/stanford-ai-agent-skill

课程来自 Stanford CS329A；蒸馏流程使用了 [`kangarooking/cangjie-skill`](https://github.com/kangarooking/cangjie-skill)。这是非官方社区学习资料。

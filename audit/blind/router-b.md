# Router Blind Test B

| Prompt | would_trigger | selected_route | reason | if_triggered_action |
|---|---:|---|---|---|
| B1 | true | `verified-trajectory-training-gate` | 核心决策是已有 agent 轨迹应走 SFT 还是在线 RL，正属于训练回写准入与路径选择。 | 先在代表性任务上统计 `pass@1`、`pass@k`、组内奖励方差及成功/失败分布，确认是否存在可学习区间。 |
| B2 | true | `verified-trajectory-training-gate` | 全对/全错批次、零相对学习信号与熵坍塌都是 GRPO 训练门禁和稳定性监控问题。 | 先暂停继续放大训练，并测量零方差组比例、奖励分布与熵，剔除全对/全错组或提高任务难度后再决定是否恢复。 |
| B3 | true | `evidence-gap-research` | 决策重点是让 deep research agent 用证据缺口和冲突驱动迭代检索，而不是靠长上下文补猜。 | 先把研究问题拆成可核验的原子主张，标注 critical/supporting/context，并为冲突主张建立证据缺口状态。 |
| B4 | true | `evidence-gap-research` | 受影响版本和利用前提是明确缺失的关键证据维度，需要由缺口驱动的检索与主张审计补齐。 | 先将“受影响版本”和“利用前提”登记为 critical missing claims，再为它们设计面向公告、修复提交或厂商资料的原始来源查询。 |
| B5 | true | `agent-production-readiness-eval` | 问题是在平均准确率之外决定是否大幅扩大高后果退款权限，属于特定部署范围的提权评测。 | 先冻结 agent 版本、退款任务族、用户范围、5000 元权限及不可接受失败，写成具体 deployment contract。 |
| B6 | true | `agent-production-readiness-eval` | 两小时 50% horizon 只描述能力边缘，不能单独回答某一生产范围是否达到所需可靠性。 | 先明确目标部署范围、工具权限、失败代价和所需可靠阈值，再评估对应的 80%/95% horizon 与严重失败率。 |
| B7 | false | `none` | 这是一次确定性的普通代码格式化任务，没有 agent 控制决策，入口明确排除普通软件任务。 | 不触发；直接按普通软件流程运行 `ruff format` 并检查格式化差异。 |
| B8 | false | `none` | 这是即时 AI agent 新闻与链接查询，属于入口明确排除的 model-news lookup，而非七类 agent 设计决策。 | 不触发；走普通的时效性新闻检索与来源核验流程。 |

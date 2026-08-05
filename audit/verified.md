# 通过验证的模块

**中文** | [English](verified.en.md)

## 筛选口径

- **V1 跨域证据**：至少两个独立课程语境支持同一稳定机制；
- **V2 预测力**：方法能回答课程未直接给出的新问题；
- **V3 独特性**：方法不只是换一种说法重复常识。

68 个框架/原则候选经主审、对抗复核和证据审计后，收敛为 7 个合集内部模块。它们不是 7 个独立安装的 Skill。

| 模块 | V1 | V2 | V3 | 主要跨域证据 |
|---|---|---|---|---|
| [Agent 最小闭环](../skill/references/01-agent-minimum-loop.md) | 通过 | 通过 | 通过 | 编码 workflow、ReAct、SWiRL |
| [验证约束下的推理预算](../skill/references/02-verification-constrained-inference-budget.md) | 通过 | 通过 | 通过 | sampling law、Archon、AlphaCode |
| [验证信号与 Judge 审计](../skill/references/03-verification-signal-and-judge-audit.md) | 通过 | 通过 | 通过 | 数学过程监督、执行反馈、meta-verification |
| [依赖与可逆性执行控制](../skill/references/04-dependency-reversibility-execution-control.md) | 通过 | 通过 | 通过 | LATS、SPRINT、SWiRL |
| [可验证轨迹训练回写门](../skill/references/05-verified-trajectory-training-gate.md) | 通过 | 通过 | 通过 | 工具轨迹、STaR/GRPO/DAPO、多 agent 训练 |
| [证据缺口驱动研究](../skill/references/06-evidence-gap-research.md) | 通过 | 通过 | 通过 | Search-o1、DeepScholar-Bench |
| [Agent 生产就绪度评测](../skill/references/07-agent-production-readiness-eval.md) | 通过 | 通过 | 通过 | METR、GDPVal、DeepScholar-Bench、资源效率 |

## 证据检查

- 五路候选总数：155；
- 引文记录：155/155 在所标视频 Part 中逐字找到；
- 拆分后的引文片段：412/412 落在声明的时间窗；
- 方法候选：68/68 均被接受、合并或淘汰，没有悬空 ID；
- 独立模块：7 个，全部通过 V1/V2/V3。

构建时使用的原始字幕和规范化全文不进入公开仓库；公开内容只保留原创中文综合、短引文、官方链接和时间戳。

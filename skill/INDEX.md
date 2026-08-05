# Stanford AI Agent Skill · 模块索引

**中文** | [English](INDEX.en.md)

这个合集只有一个安装入口：[`SKILL.md`](./SKILL.md)。下面 7 个 reference 不单独注册，由入口根据当前决策按需加载。

## 模块

1. [`agent-minimum-loop`](./references/01-agent-minimum-loop.md)：定义目标、动作、观察、状态和可验证停止。
2. [`verification-constrained-inference-budget`](./references/02-verification-constrained-inference-budget.md)：在验证能力约束下分配推理时计算。
3. [`verification-signal-and-judge-audit`](./references/03-verification-signal-and-judge-audit.md)：分层验证结果、过程与 judge 自身。
4. [`dependency-reversibility-execution-control`](./references/04-dependency-reversibility-execution-control.md)：用依赖和可逆性控制并行、回滚与外部动作。
5. [`verified-trajectory-training-gate`](./references/05-verified-trajectory-training-gate.md)：决定轨迹何时以及如何进入 SFT/RL。
6. [`evidence-gap-research`](./references/06-evidence-gap-research.md)：以知识缺口驱动检索、证据压缩和主张审计。
7. [`agent-production-readiness-eval`](./references/07-agent-production-readiness-eval.md)：用可靠性、价值、证据、尾部风险和资源判断部署范围。

## 关系图

```mermaid
graph LR
    M1["01 最小闭环"] -->|depends-on| M3["03 验证审计"]
    M2["02 推理预算"] -->|depends-on| M3
    M4["04 长程执行"] -->|depends-on| M1
    M4 ==>|composes-with| M3
    M5["05 训练回写"] -->|depends-on| M3
    M5 ==>|composes-with| M2
    M6["06 证据研究"] ==>|composes-with| M3
    M7["07 生产评测"] -->|depends-on| M3
    M7 ==>|composes-with| M4
    M7 ==>|composes-with| M6
```

## 建议学习顺序

先读 01 理解 agent 闭环，再读 03 理解“反馈为什么可信”。之后按工作选择：运行时扩展读 02，长程执行读 04，post-training 读 05，research agent 读 06。07 最后读，因为生产授权需要消费前面各模块产生的指标。

## 共享词典

课程术语见 [`course/GLOSSARY.zh-CN.md`](https://github.com/yusenthebot/stanford-ai-agent-skill/blob/main/course/GLOSSARY.zh-CN.md)。验证记录见 [`audit/verified.md`](https://github.com/yusenthebot/stanford-ai-agent-skill/blob/main/audit/verified.md)。

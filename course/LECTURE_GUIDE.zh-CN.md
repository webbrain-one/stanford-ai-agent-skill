# Stanford CS329A 九讲导读

**中文** | [English](LECTURE_GUIDE.en.md)

课程：**Self-Improving AI Agents**，Stanford Autumn 2025。视频由 Stanford Online 于 2026-08-03 发布。下面不是逐字稿，而是带原始入口的学习路线。

## Part 1 · Course Overview

[从测试时扩展开始观看](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1200s)

建立全课坐标：预训练、测试时计算、训练时扩展和 agent workflow。最重要的区分是 `pass@k` 与最终交付准确率不同；一个候选池里“出现过正确答案”，不代表系统能找出它。

## Part 2 · Test-Time Compute Scaling

[从 coverage 与采样规律开始观看](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=180s)

比较并行采样、顺序修订、搜索、排序与融合。课程把测试时扩展写成一个受预算和验证器共同约束的优化问题，而不是“多想一会儿”。

## Part 3 · Robust Verification

[从验证问题开始观看](https://www.youtube.com/watch?v=p7TdPUcPoik&t=0s)

从最终结果奖励 ORM 走向过程奖励 PRM，再讨论弱验证器集成。重点不是选一个最潮的 judge，而是明确验证对象、信号粒度、标注成本和相关错误。

## Part 4 · Learning from Feedback with Tools and Code

[从工具反馈开始观看](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=45s)

ReAct 把 reasoning、action、observation 放进同一控制循环；代码执行和测试让反馈落到环境事实。语言批评仍然有用，但不能冒充外部真值。

## Part 5 · Planning and Multi-Step Reasoning

[从长程规划问题开始观看](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=330s)

LATS、SPRINT 与 SWiRL 分别展示搜索式规划、依赖图并行和多工具轨迹学习。可迁移的核心是：依据依赖关系和动作可逆性决定探索、并行、检查点与审批权。

## Part 6 · Train-Time Scaling and Scaling RL

[从 self-improvement loop 开始观看](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=0s)

STaR、GRPO、DAPO 说明如何把经验证轨迹回写模型。需要同时检查可发现的成功、验证可信度、有效梯度、熵、长度和奖励投机；训练损失不是唯一仪表盘。

## Part 7 · Self-Improvement and Deep Research Agents

[从 Deep Research 部分开始观看](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2580s)

研究 agent 不应只做一次 RAG。它要在推理中显式发现知识缺口，反复检索，在文档内抽取与当前主张有关的证据，再压缩回上下文。

## Part 8 · Agentic Evaluations and Long-Horizon Tasks

[从长程评测开始观看](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=0s)

METR、GDPVal 与 DeepScholar-Bench 分别从任务时长、经济价值和研究证据衡量 agent。50% 成功边界是能力测量，不是生产授权；平均分也不能掩盖尾部事故。

## Part 9 · Future Research Areas

[从 agent 与 self-improvement 回顾开始观看](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=150s)

讨论合成数据多样性、meta-verification、自适应课程、持续学习、intelligence per watt 与端云协同。多数方向仍是研究问题，本合集只把已有足够证据的机制做成操作模块。

## 推荐顺序

第一次学，按 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9。只想做应用，可以先看 1、3、4、5、8；准备做 post-training，再补 2、6、9；做 research agent，则重点看 3、7、8。

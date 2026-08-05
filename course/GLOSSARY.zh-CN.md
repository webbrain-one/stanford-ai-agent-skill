# 术语表

**中文** | [English](GLOSSARY.en.md)

这些定义按课程语境重写，不是通用百科释义。

| 术语 | 本课程中的含义 | 最容易混淆的地方 |
|---|---|---|
| Agent | 围绕目标规划、行动、观察反馈、纠错并停止的系统 | 不是一次 LLM 调用，也不是“接了工具”的聊天机器人 |
| Agentic workflow | 人预先编排模型、工具、judge 和路由的执行图 | 自动化程度较高，但不等于开放式自主 agent |
| Self-improvement loop | 生成或行动后，经验证、筛选、修正或训练形成的闭环 | 不一定更新权重；推理时搜索也算改进 |
| Test-time compute scaling | 推理时增加采样、搜索、修订、验证、排序或融合 | 不是单纯输出更长的思维链 |
| Coverage / pass@k | k 个候选里至少有一个正确答案的概率 | 它是潜在能力，不是交付正确率 |
| Generation–verification gap | 正确候选已出现，但选择器找不到它所造成的差距 | 更多采样可能把差距放大 |
| Verifier | 为候选正确性提供可用反馈的机制 | LLM judge 只是其中一种，而且未必可靠 |
| ORM | 根据最终结果给整条输出打分的奖励模型 | 成本低，但看不见中间过程错误 |
| PRM | 对中间推理步骤分别提供标签或奖励 | 信号更细，标注更贵，也可能误判可恢复步骤 |
| Meta-verification | 审计验证器指出的问题是否存在、评分是否由证据推出 | 不是把同一 judge 再跑一次 |
| ReAct | reasoning、action、observation 交替推进的工具循环 | 关键是环境反馈和受约束动作，不是提示词格式 |
| Execution feedback | 动作在真实或沙箱环境执行后返回的测试、异常或状态 | 比模型自评更接近事实，但仍受测试覆盖限制 |
| LATS | 把语言动作组织成搜索树，并结合评价、回传和反思 | 不适合未经门禁的不可逆动作 |
| Parallel reasoning / SPRINT | 从依赖图中识别独立子任务并行执行 | 不是把同一完整答案重复生成多次 |
| Train-time scaling | 把推理时生成且验证过的轨迹通过 SFT/RL 写回权重 | 错误过滤器会把偏差永久放大 |
| GRPO | 用同题一组答案的相对奖励估计 advantage | 全对或全错的组不能提供有效学习信号 |
| Deep Research agent | 发现知识缺口、迭代检索、文档内推理、证据压缩与引用审计 | 不等于一次检索后塞入长上下文 |
| Time horizon | 以人类任务时长为刻度，在指定成功率下的 agent 能力边界 | 50% horizon 不代表生产可靠 |
| Adaptive curriculum | 根据当前 solver 成功率动态生成能力边缘任务 | 太易没有梯度，太难没有有效信号 |
| Intelligence per watt | 平均任务准确率除以完成任务的平均功耗 | 不能只看 benchmark 或硬件峰值吞吐 |

原始出处可从 [九讲导读](./LECTURE_GUIDE.zh-CN.md) 和各个 skill 模块继续回看。

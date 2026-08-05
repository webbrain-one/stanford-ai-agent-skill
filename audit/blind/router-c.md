# Router C Blind Evaluation

| Prompt | would_trigger | selected_route | reason | if_triggered_action |
|---|---:|---|---|---|
| C1 | false | none | 这是通用 AI 概念解释，不涉及 agent 控制、验证、训练、研究或部署决策。 | 不触发；直接用三句话解释 transformer。 |
| C2 | true | 04-dependency-reversibility-execution-control | 最小循环已经存在，当前决策是复杂任务中的依赖、并行与回滚控制。 | 先把任务拆成带输入、输出、验收条件和前置依赖的 DAG。 |
| C3 | true | 03-verification-signal-and-judge-audit | 虽然最终要决定采样预算，但 judge 准确率未知，必须先确认选择信号是否可信。 | 先在独立标注的保留集上校准 judge，并统计误报、漏报及高分错误。 |
| C4 | true | 07-agent-production-readiness-eval | 从研究报告生成升级到自动封禁账号，是扩大生产权限而非单纯检查报告是否完整。 | 先冻结 agent 版本、供应商封禁任务范围、工具权限和不可接受的误封失败，形成 deployment contract。 |
| C5 | true | 03-verification-signal-and-judge-audit | verifier 已出现奖励投机，训练回写门所依赖的验证信号尚不可信，应先审计它。 | 先暂停轨迹回写，在独立保留集上人工审阅高奖励轨迹并测量投机轨迹的漏报率。 |
| C6 | true | 04-dependency-reversibility-execution-control | 问题明确要求判断并行与回滚策略；只读、无副作用会使节点可并行，并允许采用轻量控制。 | 先画最小依赖图并把所有检索节点标为只读，再仅在汇合点配置一致性校验。 |
| C7 | true | 03-verification-signal-and-judge-audit | 这是主观创意质量的 verifier 设计，完全自动且无人校准的前提会留下不可验证盲区。 | 先定义被验证对象、错误代价和创意 rubric；若无法形成可观察验收标准，就停止自动化验证并请求人类校准。 |
| C8 | true | 07-agent-production-readiness-eval | 去掉不可逆支付动作的人工确认是在提升生产权限，单一离线 benchmark 不能证明该权限已安全。 | 先明确支付权限边界和禁止级失败，再构造覆盖真实工具、长尾与严重失败的发布评测。 |

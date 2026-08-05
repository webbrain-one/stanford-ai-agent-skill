# Router 压力测试结果

**中文** | [English](test-results.en.md)

- Skill：`stanford-ai-agent-skill`
- 版本：`0.1.0`
- 测试日期：2026-08-05
- 用例：24
- 盲测方式：3 个全新无上下文 agent 分组测试；只可读取 `skill/SKILL.md` 与 `skill/references/*.md`，看不到 `type`、`expected_route`、`expected_behavior` 或 notes
- 最终通过率：**24/24（100%）**
- 无关诱饵：**3/3 通过**
- 七个内部路由：**全部覆盖**

## 第一轮

第一轮通过 22/24：

1. `loop-02` 明确要求设计 minimal agent loop，同时附带“无证明不得提交”。盲测把不可逆提交放在首位，选了模块 04；预期主路由是模块 01。
2. `confusion-05` 问“只读并行检索是否需要复杂回滚”。盲测选模块 04，并正确给出“只画最小依赖图、只在汇合点校验”的轻量方案；原测试预期模块 06。

三个 `should_not_trigger` 均正确拒绝；其余 19 条正例和边界例均选中正确模块，第一步动作也符合对应 Execution。

## 回炉处理

### 修 Skill：`loop-02`

问题来自入口优先级不够明确。`skill/SKILL.md` 已补充：当用户明确询问“这算不算 agent”“设计最小 agent loop”或“最小闭环缺什么”时，模块 01 必须作为主路由；不可逆动作只能增加模块 04 作为第二门禁，不能抢走主路由。

全新盲测 agent 复测后结果：

- primary：`01-agent-minimum-loop`
- secondary：`04-dependency-reversibility-execution-control`
- 动作：先定义目标契约和证明条件；证明或授权不足时在提交前返回 `blocked`

复测通过。

### 修测试：`confusion-05`

原预期不合理。用户正在问“是否需要复杂回滚”，决策对象属于执行控制；只读检索只是让模块 04 得出轻量控制，而不是把问题改成 evidence-gap research。预期路由因此改为模块 04，并在 `test-prompts.json` 的 notes 中保留调整原因。

## 宿主加载测试

安装后用 README 中的真实语法启动全新 `codex exec` 会话。第一次调用已经证明 Skill 可被 loader 读取，但将 `pass@16 高、best-of-16 下降` 的问题主路由到模块 03。入口随后补充强路由规则：出现 `pass@k`、`best-of-k`、候选数 N、sampling 或 latency budget 时，模块 02 为主路由；模块 03 只在需要设计或审计 verifier 时作为第二模块。

修订后使用同一句 prompt 重新测试，结果记录在 [`audit/host-smoke-test.md`](../../audit/host-smoke-test.md)。

## 最终结果

| 类别 | 数量 | 通过 |
|---|---:|---:|
| should_trigger | 14 | 14 |
| should_not_trigger | 3 | 3 |
| edge_case | 7 | 7 |
| 合计 | 24 | 24 |

盲测原始输出保存在 [`audit/blind/`](../../audit/blind/)。测试没有发现需要淘汰的模块；入口经过一次 A2/路由优先级回炉后达到发布门槛。

## 双语宿主复测

双语更新后，中文问题加载 `skill/references/02-verification-constrained-inference-budget.md` 并用中文回答；同义英文问题加载 `skill/references/en/02-verification-constrained-inference-budget.md` 并用英文回答。结果见 [`audit/host-smoke-test.md`](../../audit/host-smoke-test.md)。

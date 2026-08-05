# 可验证轨迹的训练回写门

**中文** | [English](en/05-verified-trajectory-training-gate.md)

## R — Reading（课程原文）

> “If you take what the model output filter after applying this test time scaling and then use that to fine-tune further, that's roughly what train time scaling is.”

— Part 6, [00:05:24](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=324s)

自译：把测试时扩展产生的模型输出过滤后，再用来继续微调，大体上就是训练时扩展。

> “This closed feedback loop has to have enough successes for the train-time scaling to work well ... you still need verification of the loop.”

— Part 6, [00:13:26](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=806s)

自译：训练时扩展要有效，闭环中必须有足够多的成功样本，而且整个循环仍然需要验证。

> “RL does provide you in the domains where you do have a strong reward signal ... the ability to hill climb with fewer number of examples.”

— Part 6, [01:01:21](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3681s)

自译：在奖励信号足够强的领域，RL 能用更少样本通过探索继续爬升性能。

> “But none of these will yet improve the fundamental capability, or just teach the model to solve new problems, or generalize a lot out of domain.”

— Part 6, [01:03:31](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3811s)

自译：但这些方法都还不能证明基础能力获得提升，或能在分布外大幅泛化。

## I — Interpretation（方法解释）

生成出来的轨迹不是训练数据，只有通过一道明确的回写门后才是。
第一道门是可学习性：当前模型必须偶尔成功，任务组中要有能形成差异的奖励。
第二道门是可信验证：最终结果、关键过程和数据来源都要经得起独立检查。
第三道门是训练路径匹配：高质量示范多时先 SFT，少量理由样例可用 STaR，自主探索只在强奖励与 RL 基础设施齐备时启用。
进入训练后仍要监控熵、响应长度、奖励分布、满分样本比例和隐藏评测，而不只看 loss。
每轮训练都必须重新测 pass@1 与 pass@k，区分“更稳定命中已有解”与“能力边界真的外扩”。
任何一扇门不通过，都应留在推理、数据修复或验证器建设阶段，而不是强行更新权重。

## A1 — Past Application（课程案例）

1. **SWiRL（c16）**：多步工具经验包含工具失败和错误恢复，仅看最终答案会丢失过程信号；课程案例先离线记录轨迹、用 judge 对步骤评分，再筛选进入训练，过程过滤优于只保留终局正确，并产生跨工具迁移。
2. **STaR（c17）**：高质量推理示范稀缺时，模型生成理由并只保留答案正确的样本，对失败题用正确答案提示反向生成理由；它能自举已有能力，但多轮后平台化，且“答案对”不能保证理由对。
3. **DAPO（c19）**：放大 GRPO 后出现熵坍塌、长度失控和无效梯度，DAPO 用非对称 clipping、动态采样、token-level loss 和软长度惩罚稳定训练；课程报告性能提升，同时强调必须联合监控熵、长度和满分比例。

## A2 — Future Trigger（何时调用）

### 适用情境

- 已积累 agent 成功/失败轨迹，正在决定是否用它们更新模型权重。
- 在 SFT、STaR、GRPO/DAPO 类 RL 之间选择训练路径。
- 合成数据循环若干轮后停滞、模式变窄，或 reward 上升但人工质量下降。
- 需要设计轨迹过滤、动态采样、训练监控和每轮晋级门槛。
- 想判断某次 post-training 是提高一致性，还是创造了新的可泛化能力。

### 语言信号

“这些轨迹能拿去训练吗”“SFT 还是 RL”“要不要做 STaR/GRPO”“reward 没梯度”“entropy collapse”“训练后 pass@1 提升算新能力吗”“verified trajectories”“synthetic data flywheel”。

### 与相邻模块的区别

- 只想在**不更新权重**的前提下增加采样、搜索或反思，使用 `verification-constrained-inference-budget`。
- 需要构造或审计 reward、PRM、judge 本身，使用 `verification-signal-and-judge-audit`；本模块消费已校准的验证信号。
- 需要决定 agent 是否能扩大生产权限，使用 `agent-production-readiness-eval`；训练指标不能替代部署评测。

## E — Execution（执行步骤）

1. **测量可学习区间。** 在代表性任务上采样多条轨迹，统计 pass@1、pass@k、组内奖励方差和成功分布。完成标准：存在非零成功，且至少一部分任务同时包含成功与失败。若全部失败，停止训练并补能力、工具或数据；若全部成功，停止在该批次上做 RL，提升难度或改用 SFT 压缩。
2. **执行数据验真。** 分开验证终局、关键过程、工具状态与数据来源；对自生成任务做合法性、确定性和安全检查。完成标准：每条入选轨迹带 verifier 版本、证据和过滤原因。理由与答案冲突、任务无效或验证不可追溯时，隔离而不是回写。
3. **选择训练路径。** 大量高质量示范优先 SFT；少量推理示范且无 RL 栈时先做 STaR 小实验；只有强、快速、抗投机奖励和足够探索空间时才用 RL。完成标准：选择写成包含数据量、奖励质量、基础设施和预期增益的决策记录。条件不足时停在数据/验证建设阶段。
4. **冻结基线与晋级指标。** 保留未参与生成和调参的隐藏集，同时定义 pass@1、pass@k、过程正确率、OOD、工具成功率与成本指标。完成标准：训练前基线可复现，晋级阈值与回退条件预先写定。没有隐藏集时不允许宣称能力提升。
5. **受控训练并监控。** SFT 监控对错误轨迹的模仿；RL 联合监控 reward、loss、熵、响应长度、满分比例、零方差组比例和抽样人工质量。完成标准：指标在安全区间且隐藏质量同步改善。出现熵坍塌、长度爆炸、reward 饱和或人工质量倒退时立即停训并回滚 checkpoint。
6. **复测并决定是否继续回写。** 用同一协议比较新旧模型的 pass@1 与 pass@k，并测试未见任务和相邻领域。完成标准：预设晋级指标通过，且增益未以多样性、可靠性或成本恶化为代价。若只提高 pass@1 而 pass@k/OOD 不变，报告为一致性蒸馏；若连续两轮无新增收益，停止飞轮并检查数据、验证器或能力上限。

## B — Boundary（边界与失败模式）

- 终局正确不保证理由正确；未经过程验证的 STaR 或 SFT 会把事后编造的理由写回模型（ce20、ce21）。
- 全对或全错的 RL 组没有相对学习信号；继续消耗梯度不会自动产生能力（ce22）。
- 熵快速下降、输出长度不断增加或频繁截断，表示探索坍缩或奖励被长度投机（ce23）。
- reward 上升但隐藏评测或人评下降，说明奖励投机；reward 近常数则可能已经饱和（ce24）。
- pass@1 提升可能只是更稳定地采到基础模型已有解，不能据此宣称基础能力或 OOD 泛化增强（ce25）。
- 单模型反复自训会造成轨迹多样性坍缩；慢到数天才返回的奖励也不适合直接在线 RL（ce33、ce35）。
- 自生成课程若没有任务合法性与安全验证，会制造垃圾题或对 reward 投机（ce36）。本模块不负责设计 verifier，那是 `verification-signal-and-judge-audit`；也不负责推理时预算，那是 `verification-constrained-inference-budget`。

来源映射：`f18`, `f20`, `f21`, `f22`, `f27`, `f29`, `p22`, `p23`, `p24`, `p25`, `p26`, `p27`, `p34`, `p36`, `p37`; 案例 `c16`, `c17`, `c18`, `c19`, `c20`, `c26`, `c28`; 反例 `ce20`, `ce21`, `ce22`, `ce23`, `ce24`, `ce25`, `ce33`, `ce35`, `ce36`。

已加载。

主模块 slug：`02-verification-constrained-inference-budget`

第一项诊断动作：先测 `generation-verification gap`，也就是把 16 个候选的真实可通过情况和当前 best-of-16 选择器/验证器选中的候选对齐，看问题是“候选里有好答案但选错了”，还是“采样分布本身在扩大后引入了更多劣质/偏移候选”。
# Host smoke test

## 中文调用

- 主路由：`02-verification-constrained-inference-budget`
- 加载路径：`skill/references/02-verification-constrained-inference-budget.md`
- 回答语言：中文

测试问题：`我们的 pass@16 很高，但 best-of-16 反而变差。`

## English invocation

- Primary route: `02-verification-constrained-inference-budget`
- Loaded path: `skill/references/en/02-verification-constrained-inference-budget.md`
- Response language: English

Test prompt: `Our pass@16 is high but best-of-16 gets worse.`

Both tests invoked the installed `$stanford-ai-agent-skill` through the local Codex host after the bilingual routing update.

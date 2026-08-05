# Router Stress-Test Results

[中文](test-results.md) | **English**

- Skill: `stanford-ai-agent-skill`
- Version: `0.1.0`
- Test date: 2026-08-05
- Cases: 24
- Blind-test method: three fresh agents read only `skill/SKILL.md` and the references; expected routes and notes were hidden
- Final result: **24/24**
- Unrelated distractors: **3/3 passed**
- Internal routes: **all seven covered**

## First round

The first round passed 22 of 24 cases.

1. `loop-02` explicitly requested a minimum agent loop but also prohibited unverified submission. The blind test prioritized the irreversible submission and selected module 04; module 01 should have remained primary.
2. `confusion-05` asked whether read-only parallel retrieval needed complex rollback. The blind test selected module 04 and correctly returned lightweight dependency control; the original expected route, module 06, was wrong.

All three `should_not_trigger` cases were correctly rejected. The other positive and boundary cases selected the intended module and a valid first execution step.

## Corrections

For `loop-02`, routing priority now makes module 01 primary when the user explicitly asks whether a system is an agent, requests a minimum agent loop, or asks what the loop lacks. Module 04 can be a secondary gate for irreversible actions but cannot take over the primary route.

For `confusion-05`, the expected route was corrected to module 04. The decision concerns rollback policy; read-only retrieval makes the control lighter but does not change the decision into evidence-gap research.

## Host loading and bilingual routing

The installed skill was invoked through fresh `codex exec` sessions. A Chinese pass@16/best-of-16 question loaded `skill/references/02-verification-constrained-inference-budget.md` and answered in Chinese. The equivalent English question loaded `skill/references/en/02-verification-constrained-inference-budget.md` and answered in English.

See [`audit/host-smoke-test.md`](../../audit/host-smoke-test.md) for the recorded result. Raw blind-test outputs remain in [`audit/blind/`](../../audit/blind/).

## Final table

| Category | Cases | Passed |
|---|---:|---:|
| should_trigger | 14 | 14 |
| should_not_trigger | 3 | 3 |
| edge_case | 7 | 7 |
| Total | 24 | 24 |

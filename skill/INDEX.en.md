# Stanford AI Agent Skill · Module Index

[中文](INDEX.md) | **English**

The collection has one installable entry point: [`SKILL.md`](./SKILL.md). The seven references below are not registered as separate skills. The entry point loads one according to the current decision.

## Modules

1. [`agent-minimum-loop`](./references/en/01-agent-minimum-loop.md): define goals, actions, observations, state, and verifiable stopping.
2. [`verification-constrained-inference-budget`](./references/en/02-verification-constrained-inference-budget.md): allocate inference-time compute under verifier limits.
3. [`verification-signal-and-judge-audit`](./references/en/03-verification-signal-and-judge-audit.md): verify outcomes, processes, and judges at separate layers.
4. [`dependency-reversibility-execution-control`](./references/en/04-dependency-reversibility-execution-control.md): control parallelism, rollback, and side effects through dependencies and reversibility.
5. [`verified-trajectory-training-gate`](./references/en/05-verified-trajectory-training-gate.md): decide when and how trajectories may enter SFT/RL.
6. [`evidence-gap-research`](./references/en/06-evidence-gap-research.md): drive retrieval, evidence compression, and claim auditing from explicit gaps.
7. [`agent-production-readiness-eval`](./references/en/07-agent-production-readiness-eval.md): decide deployment scope from reliability, value, evidence, tail risk, and resources.

## Relationships

```mermaid
graph LR
    M1["01 Minimum loop"] -->|depends on| M3["03 Verification audit"]
    M2["02 Inference budget"] -->|depends on| M3
    M4["04 Long-horizon control"] -->|depends on| M1
    M4 ==>|composes with| M3
    M5["05 Training gate"] -->|depends on| M3
    M5 ==>|composes with| M2
    M6["06 Evidence research"] ==>|composes with| M3
    M7["07 Production evaluation"] -->|depends on| M3
    M7 ==>|composes with| M4
    M7 ==>|composes with| M6
```

## Suggested order

Read 01 for the control loop and 03 for trustworthy feedback. Then choose 02 for runtime scaling, 04 for long-horizon execution, 05 for post-training, or 06 for research agents. Read 07 last because production authorization consumes metrics produced by the other modules.

See the course [glossary](../course/GLOSSARY.en.md) and [verification record](../audit/verified.en.md).

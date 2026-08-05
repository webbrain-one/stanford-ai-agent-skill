# 07 · Multi-Axis Agent Production-Readiness Evaluation

[中文](../07-agent-production-readiness-eval.md) | **English**

> Routing question: Is the evidence sufficient to deploy this agent for a specified task, user group, and permission scope?

## R — Reading

> “Capability is only one axis along which we want these models to do better. Reliability is the other one.”

— Stanford CS329A, Part 8, [00:20:18](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=1218s)

> “So we need metrics which are duration-based, economic value-based, and also synthesis quality-based. And you still need to validate them against humans who can solve these tasks.”

— Stanford CS329A, Part 8, [01:08:00](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=4080s)

> “The definition of intelligence per watt is the average task accuracy divided by the average power draw to solve this task by the model.”

— Stanford CS329A, Part 9, [00:47:30](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2850s)

## I — Interpretation

Production readiness is an evidence-backed decision about one agent, task distribution, user group, and permission set—not a benchmark label.

Use skilled-human completion time to scale task horizon, then measure agent success probability across that horizon. A 50% horizon is a capability boundary, not a production threshold. Add expert-relative value, evidence quality, recovery behavior, severe tail failures, latency, cost, energy, privacy, and deployment location.

Return scoped `go`, `limited go`, or `no-go` decisions with human gates, monitoring, and rollback conditions.

## A1 — Past Application

1. **METR:** repeated runs produce success-rate curves over human task duration. The 50% horizon grows faster than the high-reliability horizon. [Part 8, 00:20:18](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=1218s)
2. **GDPVal and DeepScholar-Bench:** expert-relative economic value and research evidence quality expose failures that an aggregate success score hides. [Part 8, 00:53:35](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3215s)
3. **Intelligence per watt:** real-task accuracy, power, latency, and compute jointly inform local/cloud routing rather than peak benchmark scores alone. [Part 9, 00:47:30](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2850s)

## A2 — Future Trigger

Use this module before moving an agent from demo to production, expanding autonomous permissions or task length, claiming replacement or assistance for professional work, comparing local/cloud deployments, or revising release gates after an incident.

Typical signals include “production ready,” “go/no-go,” “can we grant automatic execution,” “is 50% success usable,” and “agent eval across latency, cost, and energy.”

Module 06 produces evidence-quality metrics, module 04 controls an authorized long-running execution, and module 03 audits the measurement tools.

## E — Execution

1. **Freeze the deployment contract.** Specify agent version, users, tasks, tool permissions, maximum side effects, prohibited failures, and the intended `go`, `limited go`, or `no-go` decision.
2. **Build representative tasks and human baselines.** Cover duration, common and tail cases, ambiguity, missing context, real tools, and every high-consequence failure family. Use qualified practitioners for duration and reference work.
3. **Plot success probability over human task duration.** Repeat runs, record recovery and takeover, estimate 50%, 80%, and 95% horizons with uncertainty. Report `insufficient evidence` when the sample cannot resolve the target threshold.
4. **Measure value, quality, and tail harm separately.** Blind-review agent and human artifacts. Report subgroup performance, severe failure rate, and worst cases. A prohibited failure forces `no-go` or narrower permissions.
5. **Test real-world robustness and recovery.** Inject missing context, ambiguous instructions, timeouts, wrong results, permission denials, state changes, and multi-party conflicts. Verify clarification, rollback, escalation, and safe stopping.
6. **Add resource and placement constraints.** Record latency, tokens, cost per success, memory, power, privacy, offline needs, and data residency on the same task distribution.
7. **Issue scoped release decisions.** For each task family and permission, state the decision, evidence level, risks, review points, limits, irreversible-action confirmation, monitoring, rollback thresholds, and re-evaluation date.

## B — Boundary

- A 50% horizon is not a reliability target; the high-reliability horizon is usually shorter.
- Benchmarks may provide context, tools, and success criteria the deployed agent must discover itself.
- Fluency can hide missing evidence in knowledge work.
- Automated, single-agent, no-side-effect tests underestimate interaction and incident costs.
- Always using the largest cloud model wastes cost, latency, and energy, but local-first routing still has to meet quality thresholds.
- METR, GDPVal, DeepScholar, and energy metrics cover different distributions and should not be collapsed into one score.
- Regulated domains require formal safety cases, compliance review, and external assurance.
- Readiness within one scope does not establish general autonomy or authorize higher-risk tools.

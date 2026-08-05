# 04 · Dependency- and Reversibility-Aware Execution Control

[中文](../04-dependency-reversibility-execution-control.md) | **English**

> Routing question: How should a long-horizon agent schedule dependencies, parallel work, rollback, and irreversible actions?

## R — Reading

> “This method concretely has six types of stages, selection, expansion, evaluation, simulation, back propagation, and reflection.”

— Stanford CS329A, Part 5, [00:07:57](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=477s)

> “Given that, then we can create a DAG of these steps.”

— Stanford CS329A, Part 5, [00:29:15](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1755s)

> “The downside, of course, is the cost. ... taking an action may be irreversible.”

— Stanford CS329A, Part 5, [00:19:42](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1182s)

> “Learn how to recover from an error and learn when to stop.”

— Stanford CS329A, Part 5, [00:53:51](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3231s)

## I — Interpretation

Long-horizon execution continuously maintains dependencies, real state, and action authority. Build a task graph and parallelize only nodes without data or side-effect dependencies. Use reversibility to set exploration rights: read-only, sandboxed, and rollback-safe actions may branch; payments, messages, deletion, deployment, and permission changes need gated paths.

Every tool result must update state. Invalidated premises cancel downstream plans. Parallel branches require an integration check at their join point, and all search, reflection, and retry loops need explicit budgets.

## A1 — Past Application

1. **LATS:** tree search reuses environmental feedback through selection, expansion, evaluation, simulation, backpropagation, and reflection. Real-world cost and irreversible actions limit free exploration. [Part 5, 00:07:57](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=477s)
2. **SPRINT:** plan steps and dependencies form a DAG; only independent nodes execute in parallel, reducing wall-clock delay. [Part 5, 00:29:15](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1755s)
3. **SWiRL:** multi-tool trajectories preserve reasoning, tool calls, observations, recovery, and stopping rather than only the final answer. [Part 5, 00:53:24](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3204s)

## A2 — Future Trigger

Use this module for tasks with several dependent steps, parallel research or test branches, external side effects, partial tool failure, stale state, conflicting branch outputs, or success rates that collapse with task length.

Typical signals include “DAG execution,” “which steps can run in parallel,” “rollback/checkpoint,” “recover after tool failure,” and “irreversible action.”

Use module 01 if the minimum loop does not yet exist. Use module 02 for reasoning-budget allocation and module 07 for production authorization.

## E — Execution

1. **Build the task graph.** Give every node inputs, outputs, acceptance criteria, dependencies, and shared resources. Stop if the goal remains ambiguous.
2. **Classify reversibility.** Mark actions read-only, sandboxed/rollback-safe, limited-side-effect, or irreversible. Record the target, scope, and accountable owner. Treat unclassified actions as irreversible.
3. **Assign authority and gates.** Parallelize independent reversible nodes. Require checkpoints for limited side effects and preview, hidden verification, and explicit approval for irreversible actions.
4. **Execute against real state.** Record requests, observations, versions, timestamps, artifacts, and side effects. On timeout, drift, or partial success, freeze dependent nodes and enter recovery.
5. **Verify at joins.** Check versions, invariants, shared resources, duplicated side effects, and integration tests before releasing downstream work.
6. **Recover, re-plan, and stop.** Roll back or isolate from the latest checkpoint, rebuild the DAG from current state, and enforce iteration, time, and cost caps. Return completed nodes, the last reliable state, unresolved side effects, and evidence.

## B — Boundary

- Do not run unconstrained tree search over transfers, messages, deployments, deletion, or permission changes.
- Locally valid branches can conflict after merging; integration checks are mandatory.
- Tool failures and partial results compound when state is not refreshed.
- SFT can imitate bad tool calls; unverified process and outcome trajectories are unsafe execution policies.
- More search and reflection are not always better; all loops need caps and explicit failure returns.
- This module controls one execution. It does not prove verifier quality or production readiness.

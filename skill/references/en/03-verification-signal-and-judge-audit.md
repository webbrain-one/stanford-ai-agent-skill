# 03 · Verification Signals and LLM-Judge Auditing

[中文](../03-verification-signal-and-judge-audit.md) | **English**

> Routing question: Can this reward, verifier, or LLM judge be trusted for selection, training, or approval?

## R — Reading

> “It's about the correctness of the solution, of the entire solution, whereas the process one assigns a different reward per step of the optimization problem.”

— Stanford CS329A, Part 3, [00:22:20](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1340s)

> “The assumption in Weaver is that each verifier captures independent aspect of the correctness.”

— Stanford CS329A, Part 3, [00:58:10](https://www.youtube.com/watch?v=p7TdPUcPoik&t=3490s)

> “Do these identified issues actually exist? Does the score follow from the issue?”

— Stanford CS329A, Part 9, [00:19:17](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1157s)

## I — Interpretation

Verification is a chain of signals aimed at different objects, not one universal quality score. Separate final-outcome verification, process-step verification, and meta-verification of the judge's own claims.

Use executable or computable evidence—tests, compilers, calculators, environment state—before model opinion. Combine weak verifiers only when their errors are sufficiently different and measured. For high-risk decisions, check whether a judge's alleged defect exists and whether its severity supports the score.

## A1 — Past Application

1. **Math-Shepherd:** rollouts from intermediate steps turn final success rates into process labels. This improves selection but can miss rare valid paths or mislabel recoverable errors.
2. **Weaver:** normalized and reliability-weighted weak verifiers improve selection only under the assumption that they capture different aspects of correctness.
3. **DeepSeekMath-V2:** a meta-verifier checks whether a theorem-proving critique is real and whether the assigned score follows from it. The evidence remains concentrated in verifiable mathematics.

## A2 — Future Trigger

Use this module when selecting among ORM, PRM, rules, executors, LLM judges, and human review; when automated scores disagree with hidden tests or human inspection; when several judges agree but may share a model bias; or before using scores as rewards or automatic approvals.

Typical signals include “is this judge reliable,” “ORM versus PRM,” “audit the judge,” “verify the verifier,” and “reward hacking.”

Module 02 allocates inference compute, module 05 decides whether verified trajectories enter training, and module 06 audits evidence for research claims.

## E — Execution

1. **Define the verification target.** Map each outcome, critical step, external fact, and judge rationale to its error cost and acceptance signal.
2. **Build the cheapest external baseline.** Use tests, compilers, calculators, simulators, database constraints, hidden cases, or a written rubric. Model self-scores are weak evidence.
3. **Choose granularity by error propagation.** Use outcome checks for short tasks; add process checks or state assertions where an unrecoverable step could corrupt the rest.
4. **Calibrate each verifier.** On an independent holdout set, measure false positives, false negatives, confidence calibration, subgroup behavior, and high-scoring errors. Record thresholds and scope.
5. **Audit combined signals.** Record model family, data, prompts, and tools for each verifier. Add a signal only if it catches an error class the existing chain misses.
6. **Meta-verify high-risk judgments.** Locate each alleged defect in the original output, verify its evidence and severity, and preserve an `uncertain` path with human escalation.

## B — Boundary

- A correct final answer does not prove a correct or transferable process.
- Rollout labels are not ground truth; small samples miss rare paths and later steps can repair earlier errors.
- Agreement among same-family judges is correlated evidence, not independent verification.
- Self-critique may produce cosmetic revisions with unwarranted confidence.
- A meta-verifier may share the verifier's blind spots; it is an escalation layer, not a universal truth machine.
- This module does not choose sample count or search budget, and it does not authorize training updates.

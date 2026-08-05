# 05 · Training Gate for Verified Trajectories

[中文](../05-verified-trajectory-training-gate.md) | **English**

> Routing question: Should generated agent trajectories update model weights, and through SFT, STaR, or RL?

## R — Reading

> “If you take what the model output filter after applying this test time scaling and then use that to fine-tune further, that's roughly what train time scaling is.”

— Stanford CS329A, Part 6, [00:05:24](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=324s)

> “This closed feedback loop has to have enough successes for the train-time scaling to work well ... you still need verification of the loop.”

— Stanford CS329A, Part 6, [00:13:26](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=806s)

> “RL does provide you in the domains where you do have a strong reward signal ... the ability to hill climb with fewer number of examples.”

— Stanford CS329A, Part 6, [01:01:21](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3681s)

## I — Interpretation

A generated trajectory becomes training data only after passing explicit gates. The task must have a learnable success region, the outcome and critical process must be independently verifiable, and the training method must fit the data and reward.

Prefer SFT when strong demonstrations are available. Use STaR for a bounded rationale-bootstrapping experiment. Use RL only with fast, calibrated, hard-to-game rewards and enough useful variation. During training, monitor reward, entropy, response length, zero-variance groups, sample quality, and hidden evaluation—not loss alone.

Re-test both pass@1 and pass@k after every round to distinguish consistency gains from an expanded capability frontier.

## A1 — Past Application

1. **SWiRL:** step-level filtering of multi-tool trajectories preserves recovery behavior better than filtering only final outcomes.
2. **STaR:** models generate rationales, keep successful examples, and regenerate failed items with answer hints. It bootstraps existing ability but plateaus, and a correct answer does not prove a faithful rationale. [Part 6, 00:03:25](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=205s)
3. **DAPO:** asymmetric clipping, dynamic sampling, token-level loss, and soft length penalties address entropy collapse, useless groups, and length gaming. Training health requires several simultaneous signals. [Part 6, 01:00:25](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3625s)

## A2 — Future Trigger

Use this module when deciding whether accumulated success/failure trajectories should update weights; choosing among SFT, STaR, GRPO, or DAPO; diagnosing synthetic-data stagnation, narrowing diversity, or reward/quality divergence; or defining filtering and promotion gates.

Typical signals include “can we train on these trajectories,” “SFT or RL,” “entropy collapse,” “reward has no gradient,” and “does higher pass@1 mean a new capability?”

Use module 02 for test-time scaling without weight updates, module 03 to build the reward or verifier, and module 07 for deployment authorization.

## E — Execution

1. **Measure the learnable region.** Sample multiple trajectories and record pass@1, pass@k, within-group reward variance, and success distribution. If all fail, improve capability, tools, or data. If all succeed, raise difficulty or use SFT rather than relative-reward RL.
2. **Verify the data.** Check final outcomes, critical steps, tool states, provenance, task validity, determinism, and safety. Store verifier version, evidence, and filtering reason with every accepted trajectory.
3. **Choose the training path.** Prefer SFT for plentiful demonstrations, a small STaR experiment for scarce rationale examples, and RL only for strong rewards and meaningful exploration. Document the decision.
4. **Freeze baselines and promotion metrics.** Preserve a hidden set and predefine pass@1, pass@k, process correctness, OOD, tool success, cost, and rollback thresholds.
5. **Train under controls.** Monitor reward, loss, entropy, length, perfect-score rate, zero-variance groups, and sampled human quality. Stop and roll back on collapse, length explosion, saturation, or hidden-quality regression.
6. **Re-test and decide.** Compare old and new models under the same protocol. Label a pass@1-only gain as consistency distillation; stop the flywheel after repeated rounds without new gains.

## B — Boundary

- Correct outcomes can hide false rationales; do not train on unverified reasoning.
- All-correct or all-wrong RL groups provide no relative learning signal.
- Falling entropy and rising output length can indicate collapse or reward gaming.
- Rising reward with falling hidden or human quality is reward hacking.
- Higher pass@1 with unchanged pass@k/OOD does not establish new underlying capability.
- Repeated self-training can collapse trajectory diversity, and multi-day rewards are unsuitable for direct online RL.
- Self-generated curricula need task-validity and safety checks.

# 02 · Verification-Constrained Inference-Time Compute

[中文](../02-verification-constrained-inference-budget.md) | **English**

> Routing question: Under a fixed latency, token, or cost budget, how much compute should go to parallel sampling, sequential revision, verification, or fusion?

## R — Reading

> “If you have a bunch of samples, we still need to know which one of them are the correct ones... there is a large difference between majority voting... and what we could possibly get if we had a perfect verifier.”

— Stanford CS329A, Part 2, [00:12:20](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=740s)

> “After that, they're not getting a lot of benefit... the verifier fails to track what's best... the precision of the verifier drops.”

— Stanford CS329A, Part 3, [00:14:26](https://www.youtube.com/watch?v=p7TdPUcPoik&t=866s)

## I — Interpretation

Test-time scaling allocates a finite budget across generation, revision, search, verification, ranking, and fusion without changing model weights.

Track two curves. `coverage/pass@k` asks whether at least one of k candidates is correct; `selected accuracy` asks whether the deployed selector returns a correct answer. Their difference is the generation–verification gap. Coverage alone mistakes a hidden correct candidate for end-to-end capability.

Parallel samples widen exploration; sequential revisions deepen an existing path. The useful mix depends on task difficulty and must be measured under the same total budget. A verifier is a constraint, not a constant: large pools amplify extreme scoring errors. When selected accuracy saturates or falls, move budget away from candidate generation.

## A1 — Past Application

1. **Large Language Monkeys:** oracle coverage kept growing with more math and code samples, while majority vote plateaued because rare correct paths were outnumbered by similar errors. [Part 1, 00:20:46](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1246s) · [Part 2, 00:16:36](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=996s)
2. **AlphaCode:** large-scale program generation became useful only after test filtering, semantic clustering, and a small final submission set. Diversity curation and verification converted sampling into performance. [Part 7, 00:04:41](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=281s)

## A2 — Future Trigger

Use this module to choose N or depth for best-of-N, self-consistency, reviewers, reflection, or search; compare one long trajectory with many short candidates; diagnose rising pass@k with flat top-1 performance; or find a quality–cost frontier across generators, critics, rankers, and fusers.

Typical signals include “best-of-N,” “parallel sampling versus sequential revision,” “sampling more makes accuracy worse,” and “allocate test-time compute under latency and cost limits.”

Use module 03 when verifier design or trust is the main decision, and module 05 when selected trajectories will update model weights.

## E — Execution

1. **Freeze the task, budget, and delivery metric.** Use one representative holdout set and one budget accounting scheme. If quality cannot be judged reproducibly, stop and build a verification signal first.
2. **Measure the verifier's operating range.** Test precision, recall, ranking stability, blind spots, and performance as pool size or similarity changes. Do not increase N if the verifier cannot beat a simple baseline.
3. **Plot generation and delivery curves.** At `k = 1, 2, 4, 8...`, record pass@k, selected accuracy, latency, tokens, cost, and variance. Stop scaling when coverage itself is flat.
4. **Compare budget topologies.** Under equal total compute, test independent candidates, sequential revisions, and a hybrid. Re-verify any fused answer.
5. **Choose a cap and circuit breaker.** Publish maximum N/depth, routing thresholds, expected gain, cost, and rollback behavior. Stop at the cap, below the minimum marginal gain, when verifier precision degrades, or when the SLA is exhausted.

## B — Boundary

- More candidates do not prove higher quality for subjective, slow-feedback, or unlabeled outputs.
- Flat pass@k usually signals a model-capability or knowledge bottleneck, not an insufficient sample count.
- Best-of-N does not replace human gates for high-risk irreversible decisions.
- Majority agreement can miss a rare correct solution.
- Existing unit tests only verify covered behavior; use hidden tests or independent review.
- Searching generator/critic/ranker/fuser combinations can cost more than the business gain and overfit the holdout set.
- Selecting the maximum score from a large pool amplifies rare verifier mistakes.
- Ten times more near-duplicate candidates do not create ten times more useful search space.

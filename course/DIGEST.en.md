# Stanford CS329A: *Self-Improving AI Agents* — Course Digest

[中文](DIGEST.zh-CN.md) | **English**

The course is not about wrapping a model in an “agent” label or making it reflect forever. It asks a more concrete question: as the marginal returns from pre-training slow, can a system improve by using its own inference traces, tool interactions, and training experience? If so, which feedback demonstrates real improvement, which compute is worth spending, and how do we prevent the system from reinforcing its mistakes more efficiently?

Across nine lectures, the material moves through test-time compute, verification, tool feedback, planning, reinforcement learning, Deep Research, long-horizon evaluation, and future systems. Together, the lectures form one causal chain: **turn a goal into a verifiable specification; take constrained actions; observe the environment; use a verifier to select, correct, or reject; feed successful and failed trajectories into search or training; then audit the whole loop on real tasks, reliability, and resource cost.** Self-improvement happens inside this system loop. It is not mysterious autonomous evolution.

## 1. From model to agent: close the goal–action–feedback loop

A single model call can produce a polished answer without knowing the user's actual intent, the current environment state, or when the task is complete. A static chain of prompts does not automatically become autonomous; when the environment leaves the designer's expected path, the graph may have no way to re-plan.

The course's minimum definition is operational: the system receives a goal, plans and interacts with the environment, corrects its steps from feedback, and stops when the goal is achieved or explicitly reports that it cannot be achieved. [Part 1 defines the agent loop](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2554s) as a stateful control system rather than a reasoning model with a new label.

At design time, define an executable goal, allowed actions, environment state, observations after actions, completion verification, and terminal states. Completion requires external evidence, not the model's statement that it is done. Failure should expose missing information, the last reliable state, and the reason no safe next step exists.

Coding agents make the loop visible: a central model plans, edits through tools or delegated calls, then runs tests and revises from execution feedback. [The Part 1 coding workflow](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2794s) demonstrates plan–execute–test–revise. ReAct extends the same structure to an open environment by alternating reasoning, constrained action, and observation. [ReAct in WebShop](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=303s) improves on several baselines but remains below human experts. A loop can be valid without being reliable.

Longer chain-of-thought without external observation is still internal guessing. Large action spaces propagate mistakes. Noisy feedback can trap a system in repeated states. Public tests used during repair cannot also be the sole final proof. Simple information retrieval or one deterministic function call usually does not need an agent at all.

For implementation, see [Minimum Agent Loop with Verifiable Stopping](../skill/references/en/01-agent-minimum-loop.md).

## 2. Test-time scaling: compute becomes quality only through verification

If a model occasionally solves a problem, sampling more, revising, or searching seems attractive. Yet “a correct answer appeared somewhere” differs from “the system delivered a correct answer.” Larger candidate pools also contain more near-misses and more chances for an extreme verifier error.

The course separates parallel exploration, sequential revision, search, ranking, fusion, and verification. Track `coverage/pass@k`, the chance that a correct candidate appears among k samples, and `selected accuracy`, the chance that the deployed selector returns it. Their difference is the generation–verification gap. [Part 2 explains the verification prerequisite](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=740s): majority vote treats frequency as truth, although hard-problem solutions may be rare.

Parallel sampling broadens the path distribution. Sequential revision deepens a path. Simple tasks may benefit from a few revisions; difficult tasks may need diversity. The useful mixture must be measured on one holdout set under a shared latency, token, and cost budget. Stop when selected accuracy saturates, verifier precision degrades, or coverage itself stops growing.

Large Language Monkeys shows latent coverage growing with sample count while majority vote plateaus. [The generation–verification gap in Part 2](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=996s) makes clear that generation and delivery are separate capabilities. AlphaCode goes further: it generates many programs, filters with tests, clusters by semantic behavior, and submits a small diverse set. [The AlphaCode pipeline](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=281s) succeeds through the combination of generation, verification, and diversity curation.

If pass@k is flat, the solution may be outside the base model's distribution; search cannot substitute for knowledge, training, or a stronger model. Weak tests create false verification, and many near-duplicates do not expand the effective search space.

For implementation, see [Verification-Constrained Inference-Time Compute](../skill/references/en/02-verification-constrained-inference-budget.md).

## 3. Verification is not one score

Having a verifier does not make feedback trustworthy. An outcome reward model sees the final result but may miss where the trajectory went wrong. A process reward model locates steps but may reject paths that later recover. An LLM judge may invent a defect and assign a confident score. Once a flawed score drives search or training, the loop systematizes the bias.

Use three layers. Outcome verification asks whether the final artifact passes an executable test, formal proof, or explicit rule. Process verification asks whether intermediate reasoning, tool calls, and state transitions are sound. Meta-verification checks whether the judge's alleged defect exists and whether it supports the score. [Part 3 separates outcome and process reward](https://www.youtube.com/watch?v=p7TdPUcPoik&t=1285s); they inspect different objects at different cost.

Do not manufacture reliability through same-family voting. Judges that share foundation models, training data, and prompts can agree through correlated error. Prefer heterogeneous evidence: code execution, database state, retrieved sources, rule engines, independent human review, or at least models calibrated on an independent labeled set.

Math-Shepherd derives process labels by rolling out from intermediate steps, but rare valid continuations can be missed. Weaver combines weak verifiers under an independence assumption. In theorem proving, a verifier can hallucinate a flaw; [Part 9's meta-verification example](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1157s) checks both the existence of the issue and the justification of the score. This is a useful escalation pattern, not a universal safety proof.

For implementation, see [Verification Signals and LLM-Judge Auditing](../skill/references/en/03-verification-signal-and-judge-audit.md).

## 4. Long-horizon agents: dependencies and reversibility determine authority

A loop that succeeds over three steps may fail over three hundred. Errors propagate through state; tools time out; branches share dependencies; some external actions cannot be undone. A generated plan is not evidence that the system can safely execute it.

Replace a linear checklist with explicit state search and a dependency graph. Parallelize nodes only when they have no data or side-effect dependency. Allow broad exploration only for read-only, sandboxed, or reversible actions. Payments, messages, deletion, deployments, and permission changes need hidden verification, explicit approval, and rollback planning. Every failed action must update real state and invalidate downstream assumptions.

LATS stores environment state in a search tree, branches from feedback, and backpropagates results, while the course notes that real actions may be costly or irreversible. [Part 5 on LATS](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=330s). SPRINT turns dependencies into a DAG and executes only independent nodes in parallel. [Part 5 on SPRINT](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=1409s). SWiRL learns when to call tools, recover, and stop rather than preserving only final answers. [Part 5 on multi-tool control](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=3204s).

Real deployments add concerns the course covers less deeply: least privilege, idempotency keys, audit logs, privacy, adversarial input, incident ownership, and human authorization.

For implementation, see [Dependency- and Reversibility-Aware Execution Control](../skill/references/en/04-dependency-reversibility-execution-control.md).

## 5. Train-time scaling: only admitted trajectories should update weights

Test-time search may find a successful trajectory, but repeating that search is expensive. Distilling success into the model is tempting—and dangerous. Verifier mistakes, reward hacking, homogeneous synthetic data, and unstable RL can turn transient errors into durable behavior. A correct outcome may still contain a false rationale.

Use a training gate. The base system must find some valid successes; those successes must be independently verifiable; the trajectory must contain the decisions you intend to teach; and post-training evaluation must improve pass@1, pass@k, out-of-distribution behavior, and safety without unacceptable cost. Prefer SFT for clear demonstrations. Consider RL only when rewards are fast, calibrated, difficult to game, and exploration is useful.

STaR generates rationales, filters successful outcomes, and fine-tunes on them. [Part 6 introduces STaR and the self-improvement loop](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=205s). GRPO and DAPO use verifiable rewards, but the course devotes substantial attention to zero-gradient groups, entropy collapse, length bias, and instability. [Part 6 on RL monitoring](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=3625s) warns against using training loss as the only dashboard.

A pass@1 gain with unchanged pass@k may indicate that training compressed an existing capability into more consistent behavior, not that it created new knowledge. Reward improvements that do not survive hidden evaluation or human inspection are reward hacking.

For implementation, see [Training Gate for Verified Trajectories](../skill/references/en/05-verified-trajectory-training-gate.md).

## 6. Open-world work turns verification into an evidence problem

Open research has no fixed answer key. An agent may retrieve many pages while missing a foundational source, cite a real document that does not support the adjacent claim, or produce a fluent report without the facts needed for a decision.

Start Deep Research from explicit knowledge gaps. List which facts each intended claim lacks, query for one gap at a time, reason inside each document, extract only claim-relevant evidence, and maintain a claim–evidence map. Stop when critical claims are supported, refuted, conflicted, or blocked—or when the evidence budget is exhausted.

Search-o1 detects gaps during scientific reasoning, creates queries, and compresses relevant evidence back into the main chain rather than inserting whole documents. [The knowledge-gap loop in Part 7](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2995s). DeepScholar-Bench separates important-source retrieval, key-fact coverage, synthesis quality, and citation support. [Part 8 on DeepScholar-Bench](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=3097s) shows that even oracle retrieval does not guarantee correct extraction.

Retrieved content is untrusted input: it may be stale, conflicting, biased, or prompt-injected. Citation count is not evidence coverage. Preserve source identity, time, support strength, and contradictions.

For implementation, see [Evidence-Gap-Driven Research and Claim Auditing](../skill/references/en/06-evidence-gap-research.md).

## 7. Production readiness needs several axes

Capability and deployment authorization are different decisions. METR measures a 50% success boundary using skilled-human task duration. [Part 8 on long-horizon evaluation](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=240s) shows a capability frontier, not a production SLA. GDPVal compares model work with experienced professionals. DeepScholar-Bench adds evidence quality for research. Production evaluation therefore needs task duration, target reliability, severe tail failures, expert-relative value, evidence quality, latency, cost, and energy.

Average scores cannot offset catastrophic failures. Evaluate repeated runs, subgroup and tail cases, recovery from tool faults and missing context, and the exact permission scope. Return scoped `go`, `limited go`, or `no-go` decisions with human review, monitoring, and rollback conditions.

Resource use is also part of the system. Part 9 introduces intelligence per watt and discusses edge/cloud routing based on complexity, privacy, latency, and energy. [Part 9 on resource efficiency](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=2850s). This is one evaluation axis, not a reason to sacrifice the required reliability.

For implementation, see [Multi-Axis Agent Production-Readiness Evaluation](../skill/references/en/07-agent-production-readiness-eval.md).

## Research frontier

The final lecture emphasizes unresolved constraints rather than declaring self-improvement solved.

- **Diversity:** a model that generates, filters, and retrains on its own traces can converge on increasingly similar behavior. Multiple agents help only if their errors and data are meaningfully different.
- **Verifying verifiers:** judge hallucination becomes a system bottleneck in proofs, research, and open decisions. Extra model layers do not automatically remove shared blind spots.
- **Adaptive curricula:** useful tasks lie near the solver's frontier. Tasks that are too easy provide no gradient; tasks that are unreachable provide no valid success signal. [The proposer–solver curriculum](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=1691s) is a research direction, not a turnkey universal curriculum.
- **Continual learning and efficiency:** systems still lack a general answer for when to update weights, write memory, or use an external database. Compute cannot scale without limit, so capability must be evaluated alongside resource use.

The practical order remains conservative: establish a minimum loop and credible verification, then optimize inference compute. Admit trajectories to training only after they carry auditable evidence. Grant production permissions from real-task reliability and resource constraints, not from the phrase “self-improving.”

## Common traps

1. Calling any tool-using chatbot an agent without state, correction, and stopping.
2. Reporting pass@k as delivered accuracy.
3. Increasing candidate count after verifier precision starts falling.
4. Treating agreement among same-family judges as independent evidence.
5. Running tree search over irreversible actions without gates.
6. Training on successful outcomes whose process or provenance was not verified.
7. Equating more citations with evidence coverage.
8. Using a 50% time horizon or average benchmark as production authorization.
9. Treating model confidence as a calibrated stopping rule.
10. Presenting future research directions as production-ready methods.

The collection skill turns these ideas into decision procedures with triggers, execution steps, stopping conditions, and boundaries. Start from the [module index](../skill/INDEX.en.md).

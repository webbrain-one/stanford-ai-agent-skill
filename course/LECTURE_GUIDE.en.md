# Stanford CS329A: Nine-Lecture Guide

[中文](LECTURE_GUIDE.zh-CN.md) | **English**

Course: **Self-Improving AI Agents**, Stanford Autumn 2025. Stanford Online published the videos on August 3, 2026. This is a learning path with links to the original lectures, not a transcript.

## Part 1 · Course Overview

[Start with test-time scaling](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=1200s)

The map for the course: pre-training, test-time compute, train-time scaling, and agent workflows. The central distinction is that `pass@k` is not final delivery accuracy. A correct candidate somewhere in a pool does not mean the system can identify it.

## Part 2 · Test-Time Compute Scaling

[Start with coverage and sampling laws](https://www.youtube.com/watch?v=-Ggc37xLj_Y&t=180s)

Compares parallel sampling, sequential revision, search, ranking, and fusion. Test-time scaling is treated as an optimization problem constrained by budget and verification quality.

## Part 3 · Robust Verification

[Start with the verification problem](https://www.youtube.com/watch?v=p7TdPUcPoik&t=0s)

Moves from outcome reward models to process reward models, then to ensembles of weak verifiers. The key decision is what to verify, at which granularity, at what labeling cost, and with which correlated errors.

## Part 4 · Learning from Feedback with Tools and Code

[Start with tool feedback](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=45s)

ReAct places reasoning, action, and observation in one control loop. Code execution and tests ground feedback in environment state. Language critique remains useful, but it is not external truth.

## Part 5 · Planning and Multi-Step Reasoning

[Start with long-horizon planning](https://www.youtube.com/watch?v=Ml_fp9XkB8Y&t=330s)

LATS, SPRINT, and SWiRL illustrate search-based planning, dependency-graph parallelism, and multi-tool trajectory learning. Dependencies and action reversibility should determine exploration, parallelism, checkpoints, and approval.

## Part 6 · Train-Time Scaling and Scaling RL

[Start with the self-improvement loop](https://www.youtube.com/watch?v=yVnmHSAy3ck&t=0s)

STaR, GRPO, and DAPO show how verified trajectories can update model weights. Useful training requires discoverable successes, trustworthy verification, effective gradients, and monitoring of entropy, length, and reward gaming.

## Part 7 · Self-Improvement and Deep Research Agents

[Start with Deep Research](https://www.youtube.com/watch?v=Uni9dqyuuDM&t=2580s)

A research agent should identify knowledge gaps during reasoning, retrieve iteratively, extract evidence inside documents, and compress only claim-relevant information back into context.

## Part 8 · Agentic Evaluations and Long-Horizon Tasks

[Start with long-horizon evaluation](https://www.youtube.com/watch?v=8JAqLnTaZu4&t=0s)

METR, GDPVal, and DeepScholar-Bench measure task duration, economic value, and research evidence. A 50% time horizon is a capability measure, not production authorization; aggregate scores can hide tail failures.

## Part 9 · Future Research Areas

[Start with the agent and self-improvement review](https://www.youtube.com/watch?v=AyO6wyu4DEg&t=150s)

Covers synthetic-data diversity, meta-verification, adaptive curricula, continual learning, intelligence per watt, and edge/cloud routing. Most remain research directions; this collection operationalizes only mechanisms with enough support.

## Suggested paths

For a first pass, follow 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9. Application builders can start with 1, 3, 4, 5, and 8. Add 2, 6, and 9 for post-training. Research-agent builders should focus on 3, 7, and 8.

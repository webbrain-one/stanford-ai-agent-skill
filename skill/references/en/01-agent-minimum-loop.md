# 01 · Minimum Agent Loop with Verifiable Stopping

[中文](../01-agent-minimum-loop.md) | **English**

> Routing question: Does this system form an agent loop, and what is missing from that loop?

## R — Reading

> “The model can be given a goal. And it will plan out the steps that it will go interact with the environment. And based on the feedback, it will correct its steps until it achieves the goals or it will come back and say, I cannot achieve the goal.”

— Stanford CS329A, Part 1, [00:42:34](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2554s)

> “Even when you give the model a goal, it has to clarify the user intent... Oftentimes, it needs some form of verification... clarifying the user intent so that it knows what to go look for and how to verify starts to become important.”

— Stanford CS329A, Part 1, [00:53:01](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=3181s)

## I — Interpretation

An agent is not simply an LLM called several times. It is a stateful, bounded control system that can stop for a verifiable reason.

The minimum loop has six parts: an executable goal specification, allowed actions, environment state, observations after each action, verification rules, and terminal states. Translate the user's goal into acceptance criteria, limit actions to an explicit set, and feed every external observation back into state before choosing the next action.

Define both success and failure exits. `completed` requires evidence that the acceptance criteria hold. `blocked` identifies missing information or authority. `failed` preserves the last reliable state and the evidence of failure. Self-correction without a termination protocol is an unbounded retry loop.

## A1 — Past Application

1. **Coding-agent workflow:** a central model plans, delegates edits, then uses unit tests or execution results as external feedback. The lesson is the plan–act–test–revise control flow, not a particular product. [Part 1, 00:46:34](https://www.youtube.com/watch?v=6YnLB0XbTnI&t=2794s)
2. **ReAct in WebShop:** reasoning selects a constrained action and the environment returns an observation for the next step. ReAct beats several baselines but remains below human experts, showing that a closed loop can still be unreliable. [Part 4, 00:05:03](https://www.youtube.com/watch?v=Lxh9RF5S-K0&t=303s)

## A2 — Future Trigger

Use this module when you are designing a tool-using agent, diagnosing loops or premature termination, converting a vague request into an executable contract, or deciding whether a chain of LLM calls can re-plan from observations.

Typical signals include “minimum agent loop,” “how does the agent know it is done,” “why does it keep retrying,” and “which state, action, observation, and stop conditions do I need?”

Use module 02 for inference-budget allocation, module 03 to audit the verifier itself, and module 04 for dependency graphs, rollback, or irreversible side effects.

## E — Execution

1. **Write a goal contract.** Record the deliverable, hard constraints, non-goals, required inputs, and observable acceptance criteria. Stop with `blocked: ambiguous_intent` if two plausible interpretations would cause different external actions.
2. **Bound the action surface and state.** List tools, parameter limits, permissions, possible mutations, and state fields. Stop if success requires an unauthorized, unobservable, or unconstrained action.
3. **Bind feedback before acting.** Give every action a success/failure/unknown observation and define a final verifier independent of the model's own claim. Stop with `blocked: unverifiable_outcome` if no credible feedback source exists.
4. **Run a bounded act → observe → update loop.** Record each action and observation, update state, then continue, re-plan, or stop. Set iteration, time, token, and cost limits before starting.
5. **Return an auditable terminal state.** Output `completed`, `blocked`, or `failed`, plus evidence, the last reliable state, actions taken, remaining gaps, and a next step.

## B — Boundary

- Use a normal function or workflow for a simple information request or one deterministic tool call.
- A fixed graph may automate known branches without being an autonomous agent; label its autonomy honestly.
- Longer internal reasoning cannot replace current environment observations.
- Large action spaces amplify routing errors; narrow or tier tools before exposing them.
- Noisy observations can create loops; repeated states must trigger fallback or stopping.
- Public tests used for iterative repair cannot also serve as the only final proof of quality.
- The course evidence is strongest in code, mathematics, and retrieval. Subjective or slow-feedback domains still need costly, contested human verification.

# Stanford AI Agent Skill

[中文](README.md) | **English**

![Stanford AI Agent Skill cover](assets/cover.png)

An installable skill for designing and auditing AI agents, distilled from Stanford CS329A, *Self-Improving AI Agents*.

It is built for developers who design, debug, or evaluate agents. Use it to diagnose a broken agent loop, allocate inference-time compute, audit a verifier or LLM judge, control long-horizon actions and rollbacks, decide whether trajectories are safe to use for SFT/RL, close evidence gaps in Deep Research, or assess production readiness.

The repository has one installable entry point. The skill identifies the decision you are making and loads one of seven internal modules as needed, so you do not have to remember a collection of skill names.

> This is an unofficial community learning resource. It is not affiliated with or endorsed by Stanford University, the speakers, or the course staff.

## Install

```bash
git clone https://github.com/yusenthebot/stanford-ai-agent-skill.git
cp -R stanford-ai-agent-skill/skill ~/.codex/skills/stanford-ai-agent-skill
```

## Two ways to use it

### 1. Build an agent from scratch

Describe the task, stack, and safety boundaries in an empty directory. The skill defines the minimum agent loop; Codex then creates the code and tests.

<details>
<summary>Copy this example</summary>

```text
$stanford-ai-agent-skill

Build a Deep Research Agent from scratch.

Stack: Python 3.12, OpenAI SDK, Pydantic, and pytest.
Task: accept a research question, search the web, extract evidence, and write
a cited report.

First define the goal, state, actions, observations, verifier, and stop condition.
Then create a runnable minimum version. Bound iterations, tokens, time, and cost.
Treat web content as untrusted input. Return completed only when every key claim
has evidence; otherwise return blocked. Add pytest coverage, then run tests and ruff.
```

</details>

Expected outputs include structured state, constrained tools, evidence checks, explicit terminal states, and runnable tests.

### 2. Continue a half-built agent

Open Codex in the project directory. The skill reads the existing implementation, locates the reliability gap with the most leverage, and proposes the smallest useful change.

<details>
<summary>Copy this example</summary>

```text
$stanford-ai-agent-skill

Read the current project first. Do not modify code yet.

This is a half-built customer-support agent. It can search, query orders, and issue
refunds, but it repeats tool calls and does not know when to stop.

Using the actual code, locate the goal, state, actions, observations, verifier, and
stop conditions. Cite specific files and lines for each gap. Choose one primary
module and propose the smallest useful change. Do not give generic advice.
Diagnose first and wait for my confirmation before implementing.
```

</details>

After reviewing the diagnosis, continue with: `Implement the smallest fix, add pytest coverage, run tests and ruff, and do not change unrelated code.`

The skill supplies the course-derived decision method, execution steps, and boundaries. Codex reads, creates, or edits the project code.

## What is included

- [Course digest](course/DIGEST.en.md): one coherent argument across all nine lectures;
- [Lecture guide](course/LECTURE_GUIDE.en.md): topics, recommended timestamps, and learning paths;
- [Collection skill](skill/SKILL.md): one router for seven RIA++ execution modules;
- [Module index](skill/INDEX.en.md): dependencies and a recommended reading order;
- [Glossary](course/GLOSSARY.en.md): agent, pass@k, PRM, meta-verification, and other core concepts;
- [Build methodology](methodology/HOW_IT_WAS_BUILT.en.md) and [evidence boundaries](methodology/EVIDENCE_AND_LIMITS.en.md).

## Seven internal modules

1. Minimum agent loop with verifiable stopping
2. Verification-constrained inference-time compute allocation
3. Verification-signal and LLM-judge auditing
4. Dependency- and reversibility-aware long-horizon control
5. A training gate for verified trajectories
6. Evidence-gap-driven research and claim auditing
7. Multi-axis production-readiness evaluation

## Sources and license

- [Stanford CS329A course](https://cs329a.stanford.edu/)
- [Stanford Online Part 1 / Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)
- Distillation tool: [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)

Original repository content is released under the [MIT License](LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for third-party attribution.

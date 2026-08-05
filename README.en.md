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

## Use it in a half-built agent project

Open Codex in the project directory. Start by asking the skill to inspect the existing implementation and locate the main gap:

```text
$stanford-ai-agent-skill

Read the current project first. Do not modify code yet.

This is a half-built customer-support agent. It can call search, order lookup,
and refund tools, but it repeats tool calls and does not know when to stop.

Using the actual code:

1. Decide whether the minimum agent loop is complete.
2. Locate the goal, state, actions, observations, verification, and stop conditions.
3. Cite specific files and lines for every gap.
4. Choose one primary module and propose the smallest useful change.
5. Do not give generic advice.
```

The result should identify concrete problems in the repository: a missing structured `AgentState`, tool results that never update state, completion based only on model self-report, an unbounded loop, or a refund action without evidence and approval gates.

After reviewing the diagnosis, ask Codex to implement it in the current project:

```text
$stanford-ai-agent-skill

Implement the minimum loop from the audit:

- add a structured AgentState;
- define success / failed / unknown tool results;
- add completed / blocked / failed terminal states;
- enforce iteration, token, and time limits;
- block refund_order without order evidence and human approval;
- add pytest coverage and run tests and ruff;
- do not change unrelated code.
```

The skill supplies the course-derived decision method, execution steps, and boundaries. Codex reads and edits the code in your current project.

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

<details>
<summary>Maintenance and validation</summary>

- `scripts/validate_release.py` runs in GitHub Actions and checks bilingual files, citations, relative links, and release boundaries.
- `audit/` stores module-selection records, blind routing tests, and host-loading checks. It is not part of skill runtime.

</details>

## Sources and license

- [Stanford CS329A course](https://cs329a.stanford.edu/)
- [Stanford Online Part 1 / Course Overview](https://www.youtube.com/watch?v=6YnLB0XbTnI)
- Distillation tool: [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill)

Original repository content is released under the [MIT License](LICENSE). See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for third-party attribution.

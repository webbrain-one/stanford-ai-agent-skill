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

Example:

```text
$stanford-ai-agent-skill Our pass@16 is high, but best-of-16 gets worse. How should we allocate the inference budget?
```

## What is included

- [Course digest](course/DIGEST.en.md): one coherent argument across all nine lectures;
- [Lecture guide](course/LECTURE_GUIDE.en.md): topics, recommended timestamps, and learning paths;
- [Collection skill](skill/SKILL.md): one router for seven RIA++ execution modules;
- [Module index](skill/INDEX.en.md): dependencies and a recommended reading order;
- [Glossary](course/GLOSSARY.en.md): agent, pass@k, PRM, meta-verification, and other core concepts;
- [Build methodology](methodology/HOW_IT_WAS_BUILT.en.md) and [evidence boundaries](methodology/EVIDENCE_AND_LIMITS.en.md).

```text
stanford-ai-agent-skill/
├── course/       # Bilingual course digest, guide, and glossary
├── skill/        # One entry point, bilingual references, routing tests
├── methodology/  # Build method and evidence boundaries
├── audit/        # Accepted and rejected module records
└── assets/       # Original cover art
```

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

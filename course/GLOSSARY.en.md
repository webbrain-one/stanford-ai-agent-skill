# Glossary

[中文](GLOSSARY.zh-CN.md) | **English**

These definitions follow the course context rather than serving as universal encyclopedia entries.

| Term | Meaning in this course | Common confusion |
|---|---|---|
| Agent | A system that plans around a goal, acts, observes feedback, corrects, and stops | Not one LLM call or any chatbot with a tool |
| Agentic workflow | A human-designed execution graph of models, tools, judges, and routes | It may be highly automated without being an open-ended autonomous agent |
| Self-improvement loop | A loop that verifies, selects, revises, searches, or trains on generated actions and trajectories | It need not update weights; inference-time search also improves outputs |
| Test-time compute scaling | More sampling, search, revision, verification, ranking, or fusion during inference | Not simply a longer chain of thought |
| Coverage / pass@k | Probability that at least one of k candidates is correct | Measures latent coverage, not delivered correctness |
| Generation–verification gap | The gap caused when a correct candidate exists but the selector misses it | More samples can widen it |
| Verifier | A mechanism that supplies usable feedback about correctness | An LLM judge is only one possible verifier |
| ORM | An outcome reward model that scores the complete output | Cheaper, but blind to where the process failed |
| PRM | A process reward model that labels intermediate reasoning steps | Finer signal, higher labeling cost, and possible errors on recoverable steps |
| Meta-verification | Checking whether a verifier's alleged defect exists and supports its score | Not merely asking the same judge twice |
| ReAct | An alternating loop of reasoning, action, and observation | Its value comes from grounded observations and constrained actions, not prompt formatting |
| Execution feedback | Tests, exceptions, or state returned by a real or sandboxed action | Closer to fact than self-evaluation, but limited by test coverage |
| LATS | A tree search over language actions with evaluation, backpropagation, and reflection | Unsafe for ungated irreversible actions |
| Parallel reasoning / SPRINT | Parallel execution of independent nodes found from a dependency graph | Not duplicate generation of the entire answer |
| Train-time scaling | Updating weights with trajectories generated and verified at inference time | A faulty filter can permanently amplify bias |
| GRPO | Relative-advantage estimation over a group of answers to the same task | All-correct and all-wrong groups provide no useful relative signal |
| Deep Research agent | A system that finds knowledge gaps, retrieves iteratively, reasons within sources, compresses evidence, and audits citations | Not one retrieval followed by a long-context dump |
| Time horizon | Agent capability at a specified success rate, measured by skilled-human task duration | A 50% horizon is not production reliability |
| Adaptive curriculum | Tasks generated around the current solver's capability frontier | Too easy gives no gradient; too hard gives no valid success signal |
| Intelligence per watt | Average task accuracy divided by average power used for the task | Cannot be reduced to benchmark score or peak hardware throughput |

Use the [lecture guide](LECTURE_GUIDE.en.md) and the skill modules for the original context.

# How the Distillation Was Built

[中文](HOW_IT_WAS_BUILT.zh-CN.md) | **English**

This repository combines course notes with a reusable long-video distillation pipeline.

## Stack

| Stage | Method | Purpose |
|---|---|---|
| Course discovery | Official course page and Stanford Online metadata | Confirm all nine lectures instead of summarizing only the overview |
| Captions | Official English CC retrieved with `yt-dlp` | Preserve provenance and timing; raw captions stay outside the public repository |
| Normalization | Python converts deduplicated VTT into timestamped Markdown | Support chunked reading, citation location, and automated checks |
| Whole-course reading | The four Adler passes in `cangjie-skill`: structure, interpretation, critique, application | Understand the course before splitting it into methods |
| Candidate extraction | Five independent views: frameworks, principles, cases, counterexamples, glossary | Reduce omissions from any one extraction path |
| Selection | V1 cross-domain evidence, V2 predictive use on new problems, V3 non-obvious distinctiveness | Merge the useful candidates into seven operational modules |
| Evidence checks | Python checks lecture part, verbatim quotation, and timestamp window | Keep published claims traceable to the original lectures |
| Skill construction | RIA++: Reading, Interpretation, Past Application, Future Trigger, Execution, Boundary | Turn understanding into trigger and execution guidance |
| Product shape | One entry skill plus seven on-demand references | Install once and avoid loading every module into context |
| Stress tests | Positives, distractors, routing collisions, boundary cases, and blind agent tests | Test triggering, routing, and safety boundaries |
| Public copy | `shuorenhua` review for the README and post | Keep names, links, commands, and facts while removing template language |

## Pipeline

```mermaid
flowchart LR
    A[Official lectures and captions] --> B[Timestamped normalization]
    B --> C[Whole-course reading]
    C --> D[Five-view extraction]
    D --> E[Three selection gates]
    E --> F[Seven RIA++ modules]
    F --> G[Collection router]
    G --> H[Blind tests and revision]
    H --> I[Bilingual course and public release]
```

## Automated validation

Build-side checks verify that all lectures are present, candidate records are complete, quotations occur in the attributed lecture, and quoted fragments fall inside their declared time windows.

The public repository runs `scripts/validate_release.py` to check the README, course, skill, tests, audit files, bilingual pairs, and the exclusion of caption or private transcript directories.

```bash
python scripts/validate_release.py
```

GitHub Actions repeats release validation and `ruff` checks on pushes and pull requests.

## Why one skill

The course contains many useful techniques, but registering them all as top-level skills creates naming and routing collisions. The atomic methods remain separate references under `skill/references/`, while one entry point routes by the decision being made. This keeps the methods auditable without loading unnecessary context.

## Reusing the method

For another course, reuse the sequence rather than copying the conclusions: confirm the complete source → preserve timestamps → understand the whole → extract from several views → apply selection gates → construct RIA++ modules → blind-test routing → enforce public-release boundaries.

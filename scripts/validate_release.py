from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "README.en.md",
    "POST.zh-CN.md",
    "POST.en.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "assets/cover.png",
    "course/DIGEST.zh-CN.md",
    "course/DIGEST.en.md",
    "course/LECTURE_GUIDE.zh-CN.md",
    "course/LECTURE_GUIDE.en.md",
    "course/GLOSSARY.zh-CN.md",
    "course/GLOSSARY.en.md",
    "methodology/HOW_IT_WAS_BUILT.zh-CN.md",
    "methodology/HOW_IT_WAS_BUILT.en.md",
    "methodology/EVIDENCE_AND_LIMITS.zh-CN.md",
    "methodology/EVIDENCE_AND_LIMITS.en.md",
    "skill/SKILL.md",
    "skill/INDEX.md",
    "skill/INDEX.en.md",
    "skill/tests/test-prompts.json",
    "skill/tests/test-results.md",
    "skill/tests/test-results.en.md",
    "audit/verified.md",
    "audit/verified.en.md",
    "audit/rejected-summary.md",
    "audit/rejected-summary.en.md",
)

MODULES = (
    "01-agent-minimum-loop.md",
    "02-verification-constrained-inference-budget.md",
    "03-verification-signal-and-judge-audit.md",
    "04-dependency-reversibility-execution-control.md",
    "05-verified-trajectory-training-gate.md",
    "06-evidence-gap-research.md",
    "07-agent-production-readiness-eval.md",
)

BILINGUAL_PAIRS = (
    ("README.md", "README.en.md"),
    ("POST.zh-CN.md", "POST.en.md"),
    ("course/DIGEST.zh-CN.md", "course/DIGEST.en.md"),
    ("course/LECTURE_GUIDE.zh-CN.md", "course/LECTURE_GUIDE.en.md"),
    ("course/GLOSSARY.zh-CN.md", "course/GLOSSARY.en.md"),
    (
        "methodology/HOW_IT_WAS_BUILT.zh-CN.md",
        "methodology/HOW_IT_WAS_BUILT.en.md",
    ),
    (
        "methodology/EVIDENCE_AND_LIMITS.zh-CN.md",
        "methodology/EVIDENCE_AND_LIMITS.en.md",
    ),
    ("skill/INDEX.md", "skill/INDEX.en.md"),
    ("skill/tests/test-results.md", "skill/tests/test-results.en.md"),
    ("audit/verified.md", "audit/verified.en.md"),
    ("audit/rejected-summary.md", "audit/rejected-summary.en.md"),
)

ROUTES = {
    "agent-minimum-loop",
    "verification-constrained-inference-budget",
    "verification-signal-and-judge-audit",
    "dependency-reversibility-execution-control",
    "verified-trajectory-training-gate",
    "evidence-gap-research",
    "agent-production-readiness-eval",
}

VIDEO_IDS = {
    "6YnLB0XbTnI",
    "-Ggc37xLj_Y",
    "p7TdPUcPoik",
    "Lxh9RF5S-K0",
    "Ml_fp9XkB8Y",
    "yVnmHSAy3ck",
    "Uni9dqyuuDM",
    "8JAqLnTaZu4",
    "AyO6wyu4DEg",
}

FORBIDDEN_SUFFIXES = {".srt", ".vtt"}
FORBIDDEN_PARTS = {"transcripts", "normalized"}
COURSE_CITATION = re.compile(
    r"https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}&t=\d+s"
)
VIDEO_ID = re.compile(r"youtube\.com/watch\?v=([A-Za-z0-9_-]{11})&t=\d+s")
RIA_SECTIONS = ("R", "I", "A1", "A2", "E", "B")
ENGLISH_QUOTE = re.compile(r"^> [“\"](.+?)[”\"]$", re.MULTILINE)
MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def fail(message: str, failures: list[str]) -> None:
    failures.append(message)


def main() -> int:
    failures: list[str] = []

    for relative_path in REQUIRED_FILES:
        path = ROOT / relative_path
        if not path.is_file() or path.stat().st_size == 0:
            fail(f"missing or empty: {relative_path}", failures)

    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        relative = path.relative_to(ROOT)
        if path.suffix.lower() in FORBIDDEN_SUFFIXES:
            fail(f"caption file must not be published: {relative}", failures)
        if FORBIDDEN_PARTS.intersection(relative.parts):
            fail(
                f"private source directory must not be published: {relative}", failures
            )
        if path.suffix.lower() == ".md":
            markdown = path.read_text(encoding="utf-8")
            if "/Users/" in markdown:
                fail(f"local absolute path leaked into {relative}", failures)
            for target in MARKDOWN_LINK.findall(markdown):
                if target.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                link_path = target.split("#", maxsplit=1)[0]
                resolved = (path.parent / link_path).resolve()
                if not resolved.exists():
                    fail(f"broken relative link in {relative}: {target}", failures)

    for chinese_path, english_path in BILINGUAL_PAIRS:
        chinese = ROOT / chinese_path
        english = ROOT / english_path
        if not chinese.is_file() or not english.is_file():
            continue
        chinese_text = chinese.read_text(encoding="utf-8")
        english_text = english.read_text(encoding="utf-8")
        if Path(english_path).name not in chinese_text:
            fail(f"missing English switch in {chinese_path}", failures)
        if Path(chinese_path).name not in english_text:
            fail(f"missing Chinese switch in {english_path}", failures)

    for public_intro in ("README.md", "README.en.md", "POST.zh-CN.md", "POST.en.md"):
        intro_text = (ROOT / public_intro).read_text(encoding="utf-8")
        if re.search(r"93[,.]?684|93[,.]?000", intro_text):
            fail(f"internal transcript word count leaked into {public_intro}", failures)

    for digest_name in ("DIGEST.zh-CN.md", "DIGEST.en.md"):
        digest = ROOT / "course" / digest_name
        if digest.is_file():
            digest_text = digest.read_text(encoding="utf-8")
            citations = COURSE_CITATION.findall(digest_text)
            if len(citations) < 9:
                fail(
                    f"{digest_name} must include at least one timestamped source per lecture",
                    failures,
                )
            cited_video_ids = set(VIDEO_ID.findall(digest_text))
            if cited_video_ids != VIDEO_IDS:
                missing = sorted(VIDEO_IDS - cited_video_ids)
                fail(f"{digest_name} is missing lecture video IDs: {missing}", failures)

    reference_dir = ROOT / "skill" / "references"
    found_modules = {path.name for path in reference_dir.glob("*.md")}
    if found_modules != set(MODULES):
        fail(
            f"expected exactly seven reference modules; found {sorted(found_modules)}",
            failures,
        )

    for module_name in MODULES:
        chinese_module = reference_dir / module_name
        english_module = reference_dir / "en" / module_name
        if chinese_module.is_file() and english_module.is_file():
            chinese_text = chinese_module.read_text(encoding="utf-8")
            english_text = english_module.read_text(encoding="utf-8")
            if f"en/{module_name}" not in chinese_text:
                fail(f"missing English switch in references/{module_name}", failures)
            if f"../{module_name}" not in english_text:
                fail(f"missing Chinese switch in references/en/{module_name}", failures)
        for language_dir in (reference_dir, reference_dir / "en"):
            module_path = language_dir / module_name
            relative_module = module_path.relative_to(ROOT)
            if not module_path.is_file():
                fail(f"missing bilingual module: {relative_module}", failures)
                continue
            module_text = module_path.read_text(encoding="utf-8")
            for section in RIA_SECTIONS:
                if not re.search(
                    rf"^## {re.escape(section)}\s+—", module_text, re.MULTILINE
                ):
                    fail(f"{relative_module} missing RIA++ section {section}", failures)
            if len(COURSE_CITATION.findall(module_text)) < 2:
                fail(
                    f"{relative_module} needs at least two timestamped sources",
                    failures,
                )
            for quote in ENGLISH_QUOTE.findall(module_text):
                word_count = len(re.findall(r"[A-Za-z0-9'-]+", quote))
                if word_count > 100:
                    fail(
                        f"{relative_module} contains an English quote of {word_count} words",
                        failures,
                    )

    tests_path = ROOT / "skill" / "tests" / "test-prompts.json"
    if tests_path.is_file():
        try:
            test_payload = json.loads(tests_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            fail(f"test-prompts.json is invalid: {error}", failures)
        else:
            test_cases = test_payload.get("test_cases", [])
            covered_routes = {
                case.get("expected_route")
                for case in test_cases
                if case.get("expected_route") in ROUTES
            }
            if covered_routes != ROUTES:
                fail("test suite does not cover all seven routes", failures)
            negative_count = sum(
                case.get("type") == "should_not_trigger" for case in test_cases
            )
            edge_count = sum(case.get("type") == "edge_case" for case in test_cases)
            if negative_count < 2 or edge_count < 1:
                fail(
                    "test suite needs at least two negatives and one edge case",
                    failures,
                )

    skill_path = ROOT / "skill" / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        parts = skill_text.split("---", maxsplit=2)
        if len(parts) != 3:
            fail("SKILL.md must contain YAML frontmatter", failures)
        else:
            frontmatter = parts[1]
            if not re.search(
                r"^name: stanford-ai-agent-skill$", frontmatter, re.MULTILINE
            ):
                fail("SKILL.md has an invalid name", failures)
            description = re.search(
                r"^description: \|\n(?P<body>(?:  .+\n?)+)",
                frontmatter,
                re.MULTILINE,
            )
            if description is None or not description.group("body").strip():
                fail(
                    "SKILL.md description must be a non-empty YAML block scalar",
                    failures,
                )

    if failures:
        print("release_validation=failed")
        for message in failures:
            print(f"- {message}")
        return 1

    print("release_validation=passed")
    print(f"required_files={len(REQUIRED_FILES)}")
    print(f"reference_modules={len(MODULES)}")
    print("reference_languages=2")
    return 0


if __name__ == "__main__":
    sys.exit(main())

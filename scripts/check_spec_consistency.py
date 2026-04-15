#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / ".agents" / "skills"
SHARED_DIR = ROOT / ".agents" / "shared"
EXPECTED_SKILLS = {
    "deep-research",
    "academic-paper",
    "academic-paper-reviewer",
    "academic-pipeline",
}
ERRORS: list[str] = []
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def read(rel_path: str) -> str:
    return (ROOT / rel_path).read_text(encoding="utf-8")


def fail(message: str) -> None:
    ERRORS.append(message)


def expect_contains(rel_path: str, needle: str) -> None:
    if needle not in read(rel_path):
        fail(f"{rel_path}: missing expected text: {needle!r}")


def expect_absent(rel_path: str, needle: str) -> None:
    if needle in read(rel_path):
        fail(f"{rel_path}: forbidden text still present: {needle!r}")


def check_relative_markdown_links(rel_path: str) -> None:
    text = read(rel_path)
    doc_path = ROOT / rel_path
    for raw_target in MARKDOWN_LINK_RE.findall(text):
        if raw_target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = raw_target.split("#", 1)[0]
        if not target or target in {"url", "path"}:
            continue
        resolved = (doc_path.parent / target).resolve()
        if not resolved.exists():
            fail(f"{rel_path}: broken relative markdown link {raw_target!r}")


def check_project_root() -> None:
    if not (ROOT / ".git").exists():
        fail("repo root is missing .git; project root detection will be ambiguous")
    if not (ROOT / "AGENTS.md").is_file():
        fail("repo root is missing AGENTS.md")


def check_codex_layout() -> None:
    if not SKILLS_DIR.is_dir():
        fail(".agents/skills directory is missing")
        return
    if not SHARED_DIR.is_dir():
        fail(".agents/shared directory is missing")
        return

    skill_names = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
    if skill_names != EXPECTED_SKILLS:
        fail(f"discoverable skills mismatch: expected {sorted(EXPECTED_SKILLS)}, got {sorted(skill_names)}")

    for skill in EXPECTED_SKILLS:
        if not (SKILLS_DIR / skill / "SKILL.md").is_file():
            fail(f".agents/skills/{skill}/SKILL.md is missing")

    if (SHARED_DIR / "SKILL.md").exists():
        fail(".agents/shared must not contain SKILL.md")


def check_agents_md() -> None:
    rel_path = "AGENTS.md"
    expect_contains(rel_path, ".agents/shared/")
    expect_contains(rel_path, "support assets, not discoverable skills")
    expect_contains(rel_path, "MODE_REGISTRY.md")
    expect_absent(rel_path, ".claude/CLAUDE.md")
    check_relative_markdown_links(rel_path)


def check_mode_registry() -> None:
    rel_path = "MODE_REGISTRY.md"
    expect_contains(rel_path, "Last updated: v3.3.5 (2026-04-15)")
    expect_contains(rel_path, "`AGENTS.md` and the skill-local `SKILL.md` files should reference this registry.")
    for heading in (
        "## deep-research (7 modes)",
        "## academic-paper (10 modes)",
        "## academic-paper-reviewer (6 modes)",
    ):
        expect_contains(rel_path, heading)


def check_review_skill_version_block() -> None:
    rel_path = ".agents/skills/academic-paper-reviewer/SKILL.md"
    text = read(rel_path)
    frontmatter_match = re.search(
        r'metadata:\s*[\s\S]*?\n\s+version:\s"([^"]+)"\n\s+last_updated:\s"([^"]+)"',
        text,
    )
    if not frontmatter_match:
        fail(f"{rel_path}: could not parse frontmatter version/last_updated")
        return

    version, last_updated = frontmatter_match.groups()
    version_block_match = re.search(r"\| Skill Version \| ([^|]+) \|", text)
    updated_block_match = re.search(r"\| Last Updated \| ([^|]+) \|", text)
    if not version_block_match or not updated_block_match:
        fail(f"{rel_path}: missing Version Info table rows")
        return

    if version != version_block_match.group(1).strip():
        fail(f"{rel_path}: frontmatter version does not match Version Info table")
    if last_updated != updated_block_match.group(1).strip():
        fail(f"{rel_path}: frontmatter last_updated does not match Version Info table")


def check_pipeline_docs() -> None:
    for rel_path in (
        ".agents/skills/academic-pipeline/SKILL.md",
        ".agents/skills/academic-pipeline/agents/pipeline_orchestrator_agent.md",
    ):
        expect_absent(rel_path, "auto-continue in 5 seconds")
        expect_contains(rel_path, "One-line status + explicit continue/pause prompt")

    expect_contains(
        ".agents/skills/academic-pipeline/agents/pipeline_orchestrator_agent.md",
        "Stage 2.5 can NEVER be skipped",
    )
    expect_contains(
        ".agents/skills/academic-pipeline/agents/pipeline_orchestrator_agent.md",
        "Stage 4.5 can NEVER be skipped",
    )


def check_docx_contract() -> None:
    expect_contains(".agents/skills/academic-paper/SKILL.md", "LaTeX/DOCX-via-Pandoc/PDF output")
    expect_contains(
        ".agents/skills/academic-paper/agents/formatter_agent.md",
        "If Pandoc is available, generate the `.docx` file directly",
    )
    expect_contains(
        ".agents/skills/academic-paper/agents/formatter_agent.md",
        "If Pandoc is unavailable, provide complete markdown + DOCX conversion instructions",
    )
    expect_contains(
        ".agents/skills/academic-pipeline/SKILL.md",
        "DOCX via Pandoc when available, otherwise conversion instructions",
    )
    expect_contains(
        ".agents/skills/academic-pipeline/agents/pipeline_orchestrator_agent.md",
        "DOCX via Pandoc when available (otherwise instructions)",
    )


def check_codex_docs() -> None:
    for rel_path in ("README.md", "README.zh-TW.md", "QUICKSTART.md", "CONTRIBUTING.md"):
        expect_absent(rel_path, ".claude/skills")
        expect_absent(rel_path, ".claude/CLAUDE.md")
        expect_absent(rel_path, "Claude Cowork")
        check_relative_markdown_links(rel_path)

    expect_contains("README.md", "# Academic Research Skills for Codex")
    expect_contains("README.md", "AGENTS.md")
    expect_contains("README.md", ".agents/skills/")
    expect_contains("README.md", ".agents/shared/")

    expect_contains("README.zh-TW.md", "# Academic Research Skills for Codex")
    expect_contains("README.zh-TW.md", "AGENTS.md")
    expect_contains("README.zh-TW.md", ".agents/skills/")
    expect_contains("README.zh-TW.md", ".agents/shared/")


def check_path_audit() -> None:
    expect_contains(
        ".agents/skills/academic-pipeline/references/reproducibility_audit.md",
        "../../../shared/artifact_reproducibility_pattern.md",
    )
    check_relative_markdown_links(".agents/skills/academic-pipeline/references/reproducibility_audit.md")
    check_relative_markdown_links(".agents/shared/handoff_schemas.md")


def main() -> int:
    check_project_root()
    check_codex_layout()
    check_agents_md()
    check_mode_registry()
    check_review_skill_version_block()
    check_pipeline_docs()
    check_docx_contract()
    check_codex_docs()
    check_path_audit()

    if ERRORS:
        print("Spec consistency check failed:")
        for error in ERRORS:
            print(f"- {error}")
        return 1

    print("Spec consistency check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Validate skill frontmatter required for Codex discovery."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from _skill_lint import FrontmatterError, iter_skill_files, parse_frontmatter


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--path",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
    )
    args = parser.parse_args()

    violations: list[str] = []
    seen_names: dict[str, Path] = {}
    seen_descriptions: dict[str, Path] = {}

    skills = iter_skill_files(args.path)
    if not skills:
        print("ERROR: no discoverable SKILL.md files found.")
        return 1

    for path in skills:
        try:
            fm = parse_frontmatter(path)
        except FrontmatterError as exc:
            violations.append(str(exc))
            continue
        if fm is None:
            violations.append(f"{path}: missing YAML frontmatter")
            continue

        name = fm.get("name")
        description = fm.get("description")

        if not isinstance(name, str) or not name.strip():
            violations.append(f"{path}: top-level name is missing or empty")
        else:
            clean_name = name.strip()
            if clean_name in seen_names:
                violations.append(
                    f"{path}: duplicate skill name {clean_name!r} "
                    f"(already used by {seen_names[clean_name]})"
                )
            seen_names[clean_name] = path

        if not isinstance(description, str) or not description.strip():
            violations.append(f"{path}: top-level description is missing or empty")
        else:
            clean_description = description.strip()
            if len(clean_description) < 40:
                violations.append(f"{path}: description is too short to be usefully specific")
            if clean_description in seen_descriptions:
                violations.append(
                    f"{path}: duplicate description reused from {seen_descriptions[clean_description]}"
                )
            seen_descriptions[clean_description] = path

    if violations:
        for violation in violations:
            print(f"ERROR: {violation}")
        print(f"\n{len(violations)} violation(s) found.", file=sys.stderr)
        return 1

    print("OK: all discoverable SKILL.md files have valid frontmatter.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

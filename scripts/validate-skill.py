#!/usr/bin/env python3
"""Validate the standalone apparel-design-day skill without external packages."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_MD = ROOT / "SKILL.md"
REQUIRED_REFERENCES = [
    ROOT / "references" / "workflow-and-gates.md",
    ROOT / "references" / "agent-catalog.md",
    ROOT / "references" / "templates.md",
]


def fail(message: str) -> int:
    print(f"FAIL: {message}")
    return 1


def parse_frontmatter(text: str) -> dict[str, str] | None:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None

    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line or line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields


def main() -> int:
    if not SKILL_MD.exists():
        return fail("SKILL.md not found")

    text = SKILL_MD.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(text)
    if frontmatter is None:
        return fail("SKILL.md must start with YAML frontmatter")

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if not name:
        return fail("frontmatter is missing name")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        return fail("name must be lower hyphen-case and no more than 64 chars")
    if not description:
        return fail("frontmatter is missing description")
    if len(description) > 1024:
        return fail("description is longer than 1024 chars")
    if "references/" not in text:
        return fail("SKILL.md should point to references for progressive disclosure")

    for path in REQUIRED_REFERENCES:
        if not path.exists():
            return fail(f"required reference missing: {path.relative_to(ROOT)}")
        if path.stat().st_size == 0:
            return fail(f"required reference is empty: {path.relative_to(ROOT)}")

    openai_yaml = ROOT / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        return fail("agents/openai.yaml not found")

    print("Standalone skill validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

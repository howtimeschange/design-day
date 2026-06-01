#!/usr/bin/env python3
"""Small maintenance app for the apparel-design-day skill repository."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_AGENTS = ROOT / "source-agents"
TEMPLATES = {
    "brief": ROOT / "templates" / "task-brief-template.md",
    "handoff": ROOT / "templates" / "handoff-template.md",
    "qa": ROOT / "templates" / "qa-report-template.md",
}


def parse_frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path} missing frontmatter")
    lines = text.split("---\n", 2)[1].splitlines()
    data: dict[str, object] = {}
    current_key: str | None = None
    for raw in lines:
        line = raw.rstrip()
        if not line:
            continue
        if line.startswith("  - ") and current_key:
            values = data.setdefault(current_key, [])
            if isinstance(values, list):
                values.append(line[4:])
            continue
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            if value:
                data[key] = value
                current_key = None
            else:
                data[key] = []
                current_key = key
    return data


def iter_agent_cards() -> list[tuple[Path, dict[str, object]]]:
    cards: list[tuple[Path, dict[str, object]]] = []
    for path in sorted(SOURCE_AGENTS.glob("**/*.md")):
        cards.append((path, parse_frontmatter(path)))
    return cards


def command_roles(_: argparse.Namespace) -> int:
    rows = []
    for path, card in iter_agent_cards():
        outputs = card.get("outputs", [])
        output_text = ", ".join(outputs) if isinstance(outputs, list) else str(outputs)
        rows.append(
            [
                str(card.get("stage", "")),
                str(card.get("name", "")),
                str(card.get("human_gate", "")),
                output_text,
                str(path.relative_to(ROOT)),
            ]
        )

    print("| Stage | Role | Human Gate | Outputs | Source |")
    print("|---|---|---|---|---|")
    for row in rows:
        print("| " + " | ".join(cell.replace("|", "/") for cell in row) + " |")
    return 0


def command_template(args: argparse.Namespace) -> int:
    path = TEMPLATES[args.kind]
    print(path.read_text(encoding="utf-8"))
    return 0


def command_check(_: argparse.Namespace) -> int:
    commands = [
        [sys.executable, "scripts/validate-skill.py"],
        ["bash", "scripts/lint-agents.sh"],
    ]
    for command in commands:
        print("+ " + " ".join(command))
        subprocess.run(command, cwd=ROOT, check=True)
    print("Design-day repository checks passed.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    roles = subparsers.add_parser("roles", help="Print the source agent role table")
    roles.set_defaults(func=command_roles)

    template = subparsers.add_parser("template", help="Print a workflow template")
    template.add_argument("kind", choices=sorted(TEMPLATES))
    template.set_defaults(func=command_template)

    check = subparsers.add_parser("check", help="Run repository checks")
    check.set_defaults(func=command_check)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

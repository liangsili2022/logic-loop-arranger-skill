#!/usr/bin/env python3

from __future__ import annotations

import argparse
from pathlib import Path


# Stable user-facing order. Optional References is appended only when present.
BRIEF_FIELDS = (
    "style",
    "mood",
    "tempo",
    "key",
    "harmony",
    "palette",
    "finish",
    "deliverable",
)

FIELD_LABELS = {
    "style": "Style",
    "mood": "Mood",
    "tempo": "Tempo",
    "key": "Key",
    "harmony": "Harmony",
    "palette": "Palette",
    "finish": "Finish level",
    "deliverable": "Deliverable",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create a compact producer brief for accompaniment-focused sessions."
    )
    parser.add_argument("--title", default="Untitled Session")
    parser.add_argument("--style", required=True, help="Genre or substyle")
    parser.add_argument("--mood", required=True, help="Emotional direction")
    parser.add_argument(
        "--references",
        default="",
        help="Comma-separated artist or song references",
    )
    parser.add_argument("--tempo", required=True, help="Tempo or tempo range")
    parser.add_argument("--key", default="TBD", help="Key center")
    parser.add_argument("--harmony", default="TBD", help="Harmonic direction")
    parser.add_argument("--palette", required=True, help="Primary production palette")
    parser.add_argument("--finish", default="songwriting demo", help="Expected polish level")
    parser.add_argument("--deliverable", required=True, help="Requested output package")
    parser.add_argument("--out", default="producer-brief.txt", help="Output file path")
    return parser


def clean_line(value: str) -> str:
    """Collapse whitespace and line breaks into one display line."""
    return " ".join(value.replace("\r", "\n").split())


def require_line(label: str, value: str) -> str:
    cleaned = clean_line(value)
    if not cleaned:
        raise SystemExit(f"error: {label} must not be empty")
    return cleaned


def parse_references(value: str) -> list[str]:
    return [item for item in (clean_line(part) for part in value.split(",")) if item]


def build_brief(args: argparse.Namespace) -> str:
    title = require_line("title", args.title)
    fields = {
        "style": require_line("style", args.style),
        "mood": require_line("mood", args.mood),
        "tempo": require_line("tempo", args.tempo),
        "key": require_line("key", args.key),
        "harmony": require_line("harmony", args.harmony),
        "palette": require_line("palette", args.palette),
        "finish": require_line("finish", args.finish),
        "deliverable": require_line("deliverable", args.deliverable),
    }
    lines = [f"Title: {title}", "Brief:"]
    for name in BRIEF_FIELDS:
        lines.append(f"- {FIELD_LABELS[name]}: {fields[name]}")

    references = parse_references(args.references)
    if references:
        lines.append(f"- References: {', '.join(references)}")

    return "\n".join(lines) + "\n"


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    out_path = Path(args.out)
    write_text(out_path, build_brief(args))
    print(out_path)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3

from __future__ import annotations

import argparse
from pathlib import Path


DEFAULT_AUTOMATION_BOUNDARIES = [
    "Use Logic Pro for listening, editing, arranging, and finishing.",
    "Prefer clean asset preparation and imports over brittle UI scripting.",
    "Do not promise deterministic chord-track, plugin, or deep region editing from outside Logic.",
]

# Heading order is part of the handoff contract.
NOTE_HEADINGS = (
    "Session",
    "Section Map",
    "Stem Naming",
    "Logic Import Notes",
    "Automation Boundaries",
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create Logic Pro delivery notes for accompaniment handoff packages."
    )
    parser.add_argument("--title", required=True, help="Session or song title")
    parser.add_argument("--tempo", required=True, help="Tempo or tempo range")
    parser.add_argument("--key", required=True, help="Key center")
    parser.add_argument(
        "--section",
        action="append",
        default=None,
        help="Section map entry. Repeat for each section.",
    )
    parser.add_argument(
        "--stem",
        action="append",
        default=None,
        help="Expected stem filename or stem group. Repeat for each stem.",
    )
    parser.add_argument("--sample-rate", default="48 kHz", help="Expected sample rate")
    parser.add_argument("--bit-depth", default="24-bit", help="Expected bit depth")
    parser.add_argument(
        "--note",
        action="append",
        default=None,
        help="Additional Logic import note. Repeat as needed.",
    )
    parser.add_argument("--out", default="logic-delivery-notes.md", help="Output file path")
    return parser


def clean_line(value: str) -> str:
    """Collapse whitespace and line breaks into one display line."""
    return " ".join(value.replace("\r", "\n").split())


def require_line(label: str, value: str) -> str:
    cleaned = clean_line(value)
    if not cleaned:
        raise SystemExit(f"error: {label} must not be empty")
    return cleaned


def clean_items(items: list[str] | None) -> list[str]:
    """Keep caller order, including duplicates, and drop blank entries.

    ``default=None`` avoids argparse's mutable ``default=[]`` leak: an omitted
    append option must not share a list that later callers can mutate.
    """
    if not items:
        return []
    return [cleaned for cleaned in (clean_line(item) for item in items) if cleaned]


def bullet_list(items: list[str], fallback: str) -> list[str]:
    if not items:
        return [f"- {fallback}"]
    return [f"- {item}" for item in items]


def build_notes(args: argparse.Namespace) -> str:
    title = require_line("title", args.title)
    tempo = require_line("tempo", args.tempo)
    key = require_line("key", args.key)
    sample_rate = require_line("sample rate", args.sample_rate)
    bit_depth = require_line("bit depth", args.bit_depth)
    sections = clean_items(args.section)
    stems = clean_items(args.stem)
    notes = clean_items(args.note)

    lines = [
        f"# Logic Delivery Notes: {title}",
        "",
        f"## {NOTE_HEADINGS[0]}",
        f"- Title: {title}",
        f"- Tempo: {tempo}",
        f"- Key: {key}",
        f"- Sample rate: {sample_rate}",
        f"- Bit depth: {bit_depth}",
        "",
        f"## {NOTE_HEADINGS[1]}",
        *bullet_list(sections, "TBD - add section names, timings, and energy notes."),
        "",
        f"## {NOTE_HEADINGS[2]}",
        "- Export stems from 0:00 and keep them full song length.",
        "- Use consistent title prefixes so files sort together in Finder and Logic.",
        *bullet_list(stems, "TBD - list expected stem filenames before export."),
        "",
        f"## {NOTE_HEADINGS[3]}",
        f"- Create or open a Logic Pro project at {sample_rate} / {bit_depth}.",
        f"- Set the project tempo to {tempo} and key center to {key}.",
        "- Import all stems at bar 1 / 0:00 so they stay aligned.",
        "- Keep the stereo bounce or rough mix as a muted reference track.",
        "- Color-code drums, bass, harmony, and texture groups before editing.",
        *bullet_list(notes, "No extra import notes provided."),
        "",
        f"## {NOTE_HEADINGS[4]}",
        *[f"- {item}" for item in DEFAULT_AUTOMATION_BOUNDARIES],
        "",
    ]
    return "\n".join(lines)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    out_path = Path(args.out)
    write_text(out_path, build_notes(args))
    print(out_path)


if __name__ == "__main__":
    main()

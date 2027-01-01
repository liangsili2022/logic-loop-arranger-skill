from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
SKILL = ROOT / "SKILL.md"


class ReferenceDocsTest(unittest.TestCase):
    def test_prompt_library_covers_required_prompt_groups(self) -> None:
        content = (ROOT / "references" / "producer-prompt-library.md").read_text(encoding="utf-8")
        for heading in (
            "# Producer Prompt Library",
            "## Minimal intake prompts",
            "## Reference-comparison prompts",
            "## Revision prompts",
            "## Chorus-lift prompts",
            "## Sparse topline canvas prompts",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, content)
        self.assertIn("vocal synthesis", content)
        self.assertIn("[references/producer-prompt-library.md](references/producer-prompt-library.md)", README.read_text(encoding="utf-8"))
        self.assertIn("[references/producer-prompt-library.md](references/producer-prompt-library.md)", SKILL.read_text(encoding="utf-8"))

    def test_delivery_note_templates_cover_handoff_formats(self) -> None:
        content = (ROOT / "references" / "delivery-note-templates.md").read_text(encoding="utf-8")
        for heading in (
            "## Songwriting demo handoff",
            "## Producer collaboration package",
            "## Sync-bed cue handoff",
            "## Stem-review package",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, content)
        self.assertIn("create_delivery_notes.py", content)
        self.assertIn("chord tracks", content)
        self.assertIn(
            "[references/delivery-note-templates.md](references/delivery-note-templates.md)",
            README.read_text(encoding="utf-8"),
        )

    def test_stem_examples_cover_delivery_contexts(self) -> None:
        content = (ROOT / "examples" / "stem-package-examples.md").read_text(encoding="utf-8")
        for heading in (
            "## Topline writing package",
            "## Producer mix handoff",
            "## Sync cue package",
            "## Revision round package",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, content)
        self.assertIn("File names:", content)
        self.assertIn("Section map:", content)
        self.assertIn("Source loop references:", content)
        readme = README.read_text(encoding="utf-8")
        self.assertIn("[examples/stem-package-examples.md](examples/stem-package-examples.md)", readme)

    def test_energy_curves_cover_suggested_patterns(self) -> None:
        content = (ROOT / "references" / "energy-curve-patterns.md").read_text(encoding="utf-8")
        for heading in (
            "## Sparse-to-wide chorus lift",
            "## Night-drive restraint",
            "## Sync-bed gradual build",
            "## Trap-pop half-time lift",
            "## Singer-songwriter support bed",
        ):
            with self.subTest(heading=heading):
                self.assertIn(heading, content)
        self.assertIn("Section map:", content)
        self.assertIn("Loop roles:", content)
        self.assertIn(
            "[references/energy-curve-patterns.md](references/energy-curve-patterns.md)",
            README.read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "create_delivery_notes.py"
README = ROOT / "README.md"


def load_delivery_notes():
    spec = importlib.util.spec_from_file_location("create_delivery_notes", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_notes(args: list[str], out_path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--out", str(out_path)],
        capture_output=True,
        text=True,
    )


class CreateDeliveryNotesTest(unittest.TestCase):
    def test_writes_logic_delivery_notes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "delivery-notes.md"
            result = run_notes(
                [
                    "--title",
                    "Night Drive Demo",
                    "--tempo",
                    "92-98 BPM",
                    "--key",
                    "D minor",
                    "--section",
                    "Intro: 0:00-0:08, keys and texture only",
                    "--section",
                    "Hook: 0:33-0:49, wider drums and bass commitment",
                    "--stem",
                    "Night Drive Demo - Drums.wav",
                    "--stem",
                    "Night Drive Demo - Bass.wav",
                    "--stem",
                    "Night Drive Demo - Music.wav",
                ],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), str(out_path))

            content = out_path.read_text(encoding="utf-8")
            self.assertIn("# Logic Delivery Notes: Night Drive Demo", content)
            self.assertIn("- Tempo: 92-98 BPM", content)
            self.assertIn("- Key: D minor", content)
            self.assertIn("## Section Map", content)
            self.assertIn("- Intro: 0:00-0:08, keys and texture only", content)
            self.assertIn("## Stem Naming", content)
            self.assertIn("- Night Drive Demo - Drums.wav", content)
            self.assertIn("## Logic Import Notes", content)
            self.assertIn("## Automation Boundaries", content)
            self.assertTrue(content.endswith("\n"))

    def test_heading_and_session_field_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "delivery-notes.md"
            result = run_notes(
                [
                    "--title",
                    "Night Drive Demo",
                    "--tempo",
                    "92-98 BPM",
                    "--key",
                    "D minor",
                    "--sample-rate",
                    "44.1 kHz",
                    "--bit-depth",
                    "16-bit",
                ],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            content = out_path.read_text(encoding="utf-8")
            headings = [
                "# Logic Delivery Notes: Night Drive Demo",
                "## Session",
                "## Section Map",
                "## Stem Naming",
                "## Logic Import Notes",
                "## Automation Boundaries",
            ]
            positions = [content.index(heading) for heading in headings]
            self.assertEqual(positions, sorted(positions))

            session = content.split("## Section Map", 1)[0]
            session_lines = [
                "- Title: Night Drive Demo",
                "- Tempo: 92-98 BPM",
                "- Key: D minor",
                "- Sample rate: 44.1 kHz",
                "- Bit depth: 16-bit",
            ]
            session_positions = [session.index(line) for line in session_lines]
            self.assertEqual(session_positions, sorted(session_positions))
            self.assertIn("44.1 kHz / 16-bit", content)
            self.assertIn("key center to D minor", content)

    def test_repeated_sections_and_stems_keep_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "delivery-notes.md"
            result = run_notes(
                [
                    "--title",
                    "Lift Demo",
                    "--tempo",
                    "108 BPM",
                    "--key",
                    "A minor",
                    "--section",
                    "   ",
                    "--section",
                    "Verse: 0:08-0:32, restrained drums",
                    "--section",
                    "Hook: 0:32-0:48, wider drums",
                    "--section",
                    "Verse: 0:08-0:32, restrained drums",
                    "--stem",
                    "Lift Demo - Drums.wav",
                    "--stem",
                    "Lift Demo - Bass.wav",
                    "--stem",
                    "Lift Demo - Drums.wav",
                    "--note",
                    "Mute the scratch vocal before handoff.",
                    "--note",
                    "Mute the scratch vocal before handoff.",
                ],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            content = out_path.read_text(encoding="utf-8")
            self.assertNotIn("TBD - add section names", content)
            self.assertNotIn("TBD - list expected stem filenames", content)
            self.assertNotIn("No extra import notes provided.", content)

            section_block = content.split("## Section Map", 1)[1].split("## Stem Naming", 1)[0]
            self.assertEqual(
                section_block.strip().splitlines(),
                [
                    "- Verse: 0:08-0:32, restrained drums",
                    "- Hook: 0:32-0:48, wider drums",
                    "- Verse: 0:08-0:32, restrained drums",
                ],
            )
            self.assertEqual(content.count("- Lift Demo - Drums.wav"), 2)
            drums_first = content.index("- Lift Demo - Drums.wav")
            bass = content.index("- Lift Demo - Bass.wav")
            drums_second = content.index("- Lift Demo - Drums.wav", drums_first + 1)
            self.assertLess(drums_first, bass)
            self.assertLess(bass, drums_second)
            self.assertEqual(content.count("Mute the scratch vocal before handoff."), 2)

    def test_empty_optional_lists_use_fallbacks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "delivery-notes.md"
            result = run_notes(
                ["--title", "Sketch", "--tempo", "90 BPM", "--key", "C major"],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            content = out_path.read_text(encoding="utf-8")
            self.assertIn("- Sample rate: 48 kHz", content)
            self.assertIn("- Bit depth: 24-bit", content)
            self.assertIn("- TBD - add section names, timings, and energy notes.", content)
            self.assertIn("- TBD - list expected stem filenames before export.", content)
            self.assertIn("- No extra import notes provided.", content)
            self.assertIn("Do not promise deterministic chord-track", content)

    def test_rejects_blank_required_fields_and_creates_parents(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            rejected = tmp_path / "nope.md"
            bad = run_notes(
                ["--title", " \n ", "--tempo", "90 BPM", "--key", "C major"],
                rejected,
            )
            self.assertNotEqual(bad.returncode, 0)
            self.assertIn("title must not be empty", bad.stderr)
            self.assertFalse(rejected.exists())

            nested = tmp_path / "handoff" / "logic-delivery-notes.md"
            good = run_notes(
                ["--title", "Sketch", "--tempo", "90 BPM", "--key", "C major"],
                nested,
            )
            self.assertEqual(good.returncode, 0, good.stderr)
            self.assertTrue(nested.is_file())

    def test_omitted_append_defaults_are_not_shared(self) -> None:
        module = load_delivery_notes()
        parser = module.build_parser()
        required = ["--title", "Sketch", "--tempo", "90 BPM", "--key", "C major"]

        first_missing = parser.parse_args(required)
        self.assertIsNone(first_missing.section)
        self.assertIsNone(first_missing.stem)
        self.assertIsNone(first_missing.note)

        with_values = parser.parse_args([*required, "--section", "Intro", "--stem", "Drums.wav"])
        self.assertEqual(with_values.section, ["Intro"])
        self.assertEqual(with_values.stem, ["Drums.wav"])

        second_missing = parser.parse_args(required)
        self.assertIsNone(second_missing.section)
        self.assertIsNone(second_missing.stem)
        self.assertIsNone(second_missing.note)

    def test_readme_documents_basic_command(self) -> None:
        content = README.read_text(encoding="utf-8")

        self.assertIn("scripts/create_delivery_notes.py", content)
        self.assertIn("--section", content)
        self.assertIn("--stem", content)
        self.assertIn("## Section Map", content)
        self.assertIn("The References line is omitted", content)


if __name__ == "__main__":
    unittest.main()

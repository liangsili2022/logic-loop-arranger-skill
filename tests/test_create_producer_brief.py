from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "create_producer_brief.py"

BASE_ARGS = [
    "--title",
    "Night Drive Demo",
    "--style",
    "contemporary alt-R&B accompaniment",
    "--mood",
    "late-night, intimate, unresolved",
    "--tempo",
    "92-98 BPM",
    "--key",
    "D minor",
    "--harmony",
    "moody minor loop",
    "--palette",
    "soft drums, warm keys, sub bass",
    "--finish",
    "songwriting demo",
    "--deliverable",
    "stereo WAV and Logic import notes",
]


def run_brief(extra: list[str], out_path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *extra, "--out", str(out_path)],
        capture_output=True,
        text=True,
    )


class CreateProducerBriefTest(unittest.TestCase):
    def test_writes_expected_brief_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "brief.txt"
            result = run_brief(
                [*BASE_ARGS[:6], "--references", "SZA, Brent Faiyaz", *BASE_ARGS[6:]],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), str(out_path))
            content = out_path.read_text(encoding="utf-8")
            self.assertIn("Title: Night Drive Demo", content)
            self.assertIn("- Style: contemporary alt-R&B accompaniment", content)
            self.assertIn("- Mood: late-night, intimate, unresolved", content)
            self.assertIn("- References: SZA, Brent Faiyaz", content)
            self.assertTrue(content.endswith("\n"))

    def test_field_order_with_references(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "brief.txt"
            result = run_brief(
                [
                    *BASE_ARGS[:6],
                    "--references",
                    " SZA , , Brent Faiyaz ",
                    *BASE_ARGS[6:],
                ],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                out_path.read_text(encoding="utf-8").splitlines(),
                [
                    "Title: Night Drive Demo",
                    "Brief:",
                    "- Style: contemporary alt-R&B accompaniment",
                    "- Mood: late-night, intimate, unresolved",
                    "- Tempo: 92-98 BPM",
                    "- Key: D minor",
                    "- Harmony: moody minor loop",
                    "- Palette: soft drums, warm keys, sub bass",
                    "- Finish level: songwriting demo",
                    "- Deliverable: stereo WAV and Logic import notes",
                    "- References: SZA, Brent Faiyaz",
                ],
            )

    def test_omits_references_when_missing_or_blank(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            missing = tmp_path / "missing.txt"
            blank = tmp_path / "blank.txt"

            missing_result = run_brief(BASE_ARGS, missing)
            blank_result = run_brief([*BASE_ARGS, "--references", " ,  , "], blank)

            self.assertEqual(missing_result.returncode, 0, missing_result.stderr)
            self.assertEqual(blank_result.returncode, 0, blank_result.stderr)
            for path in (missing, blank):
                content = path.read_text(encoding="utf-8")
                self.assertNotIn("References:", content)
                self.assertTrue(content.endswith("- Deliverable: stereo WAV and Logic import notes\n"))

    def test_collapses_whitespace_inside_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "brief.txt"
            result = run_brief(
                [
                    "--title",
                    "  Night   Drive \n Demo ",
                    "--style",
                    "contemporary\nalt-R&B",
                    "--mood",
                    "late-night",
                    "--tempo",
                    "92-98 BPM",
                    "--palette",
                    "soft drums",
                    "--deliverable",
                    "stems",
                ],
                out_path,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            content = out_path.read_text(encoding="utf-8")
            self.assertIn("Title: Night Drive Demo", content)
            self.assertIn("- Style: contemporary alt-R&B", content)
            self.assertNotIn("\n Demo", content)

    def test_rejects_blank_required_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "brief.txt"
            result = run_brief(
                [
                    "--title",
                    "   ",
                    "--style",
                    "alt-R&B",
                    "--mood",
                    "late-night",
                    "--tempo",
                    "90 BPM",
                    "--palette",
                    "keys",
                    "--deliverable",
                    "wav",
                ],
                out_path,
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("title must not be empty", result.stderr)
            self.assertFalse(out_path.exists())

    def test_creates_parent_directory_for_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_path = Path(tmp) / "notes" / "nested" / "brief.txt"
            result = run_brief(BASE_ARGS, out_path)

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(out_path.is_file())


if __name__ == "__main__":
    unittest.main()

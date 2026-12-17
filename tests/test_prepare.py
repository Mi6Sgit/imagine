"""Exercise the public CLI against a temporary, synthetic media set."""

from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/imagine/scripts/prepare.py"
STILLS = ("01-look.png", "02-use.png", "03-alternative.png", "04-failure.png", "05-polish.png")
NORMAL = ("0", "0.3", "0.6")
INTERACTION = ("0.1", "0.4", "0.8")


@unittest.skipUnless(shutil.which("ffmpeg"), "Requires FFmpeg on PATH")
class PrepareTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="imagine test ")
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        # Split a moving test pattern into five stills and two distinct clips.
        subprocess.run([
            "ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi",
            "-i", "testsrc=size=64x48:rate=10:duration=1",
            "-frames:v", "5", "-threads", "1", "%d.png",
            "-c:v", "mpeg4", "-threads", "1", "06-normal.mp4",
            "-vf", "hflip", "-c:v", "mpeg4", "-threads", "1", "07-interaction.mp4",
        ], cwd=self.folder, check=True, timeout=30)
        for i, name in enumerate(STILLS, 1):
            (self.folder / f"{i}.png").rename(self.folder / name)

    def prepare(self, interaction=INTERACTION):
        return subprocess.run([
            sys.executable, str(SCRIPT), str(self.folder),
            "--normal", *NORMAL, "--interaction", *interaction,
        ], capture_output=True, text=True, timeout=60)

    def test_brief_links_all_assets_and_six_frames(self):
        result = self.prepare()
        self.assertEqual(result.returncode, 0, result.stderr)
        brief = (self.folder / "visual-brief.md").read_text(encoding="utf-8")
        self.assertNotIn("{{", brief)
        expected = list(STILLS)
        for stem, times in (("06-normal", NORMAL), ("07-interaction", INTERACTION)):
            expected.append(f"{stem}.mp4")
            for i, time in enumerate(times, 1):
                frame = f"frames/{stem}-{i}-{float(time):.3f}s.png"
                expected.append(frame)
                self.assertTrue((self.folder / frame).read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(re.findall(r"\]\(([^)]+)\)", brief), expected)
        self.assertEqual(len(list((self.folder / "frames").iterdir())), 6)

    def snapshot(self):
        return {p.relative_to(self.folder): p.read_bytes() if p.is_file() else None
                for p in self.folder.rglob("*")}

    def assert_rejected(self, message, interaction=INTERACTION):
        before = self.snapshot()
        result = self.prepare(interaction)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn(message, result.stderr)
        self.assertEqual(self.snapshot(), before)

    def test_missing_still(self):
        (self.folder / STILLS[0]).unlink()
        self.assert_rejected("Expected one 01-look")

    def test_duplicate_content(self):
        shutil.copyfile(self.folder / STILLS[0], self.folder / STILLS[1])
        self.assert_rejected("02-use.png duplicates 01-look.png")

    def test_repeated_timestamp(self):
        self.assert_rejected("increasing nonnegative times", ("0", "0.1", "0.1"))

    def test_late_failure_removes_staged_frames(self):
        self.assert_rejected("No frame in 07-interaction.mp4", ("0", "0.1", "2"))

    def test_preserves_existing_brief(self):
        (self.folder / "visual-brief.md").write_text("Keep this draft", encoding="utf-8")
        self.assert_rejected("Existing brief or frames")

    def test_preserves_existing_frames(self):
        frames = self.folder / "frames"
        frames.mkdir()
        (frames / "saved.png").write_bytes(b"keep")
        self.assert_rejected("Existing brief or frames")


if __name__ == "__main__":
    unittest.main()

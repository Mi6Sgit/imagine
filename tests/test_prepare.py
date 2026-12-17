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

    def run_cli(self, *args):
        return subprocess.run([
            sys.executable, str(SCRIPT), str(self.folder), *args,
        ], capture_output=True, text=True, timeout=60)

    def prepare(self, interaction=INTERACTION):
        return self.run_cli("--normal", *NORMAL, "--interaction", *interaction)

    def read_draft(self, *args):
        result = self.run_cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return (self.folder / "visual-brief.md").read_text(encoding="utf-8")

    def test_default_report_links_five_pictures_two_videos_and_six_frames(self):
        result = self.prepare()
        self.assertEqual(result.returncode, 0, result.stderr)
        brief = (self.folder / "visual-brief.md").read_text(encoding="utf-8")
        self.assertNotIn("{{", brief)
        self.assertIn("Imagine report", brief)
        self.assertIn("## Pictures", brief)
        self.assertIn("## Video notes", brief)
        self.assertIn("## What to try next", brief)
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

    def test_stills_only_omits_video_and_unselected_roles(self):
        for name in ("06-normal.mp4", "07-interaction.mp4"):
            (self.folder / name).unlink()
        (self.folder / "01-look.prompt.txt").write_text("PRIVATE", encoding="utf-8")
        draft = self.read_draft("--only", "01", "03", "05")
        self.assertEqual(re.findall(r"\]\(([^)]+)\)", draft), list(STILLS[::2]))
        self.assertNotIn("PRIVATE", draft)
        self.assertNotIn("## Video notes", draft)
        self.assertNotIn("{{", draft)
        self.assertFalse((self.folder / "frames").exists())

    def test_one_picture_preview(self):
        draft = self.read_draft("--only", "01")
        self.assertEqual(re.findall(r"\]\(([^)]+)\)", draft), [STILLS[0]])
        self.assertNotIn("## Video notes", draft)
        self.assertNotIn("{{", draft)
        self.assertFalse((self.folder / "frames").exists())

    def test_one_motion_preview(self):
        draft = self.read_draft("--only", "06", "--normal", *NORMAL)
        self.assertNotIn("## Pictures", draft)
        self.assertNotIn("07-interaction", draft)
        self.assertNotIn("{{", draft)
        links = re.findall(r"\]\(([^)]+)\)", draft)
        self.assertEqual(links[0], "06-normal.mp4")
        self.assertEqual(len(links), 4)
        for link in links:
            self.assertTrue((self.folder / link).is_file())

    def test_single_clip_has_three_timestamp_bullets(self):
        draft = self.read_draft("--only", "07", "--interaction", *INTERACTION)
        self.assertNotIn("## Pictures", draft)
        self.assertNotIn("06-normal", draft)
        self.assertNotIn("{{", draft)
        self.assertEqual(len(list((self.folder / "frames").iterdir())), 3)
        for t in INTERACTION:
            self.assertIn(f"  - [{float(t):.3f}s](frames/07-interaction-", draft)

    def test_prompt_is_opt_in_and_literal(self):
        prompt = "A desk at sunset — שולחן\n## {{06-1}} [reference](fake.png)"
        (self.folder / "01-look.prompt.txt").write_text(prompt, encoding="utf-8")
        draft = self.read_draft("--only", "01", "05", "06", "--normal", *NORMAL, "--prompts")
        self.assertIn("        A desk at sunset — שולחן\n        ## {{06-1}}", draft)
        self.assertIn("Prompt or source", draft)
        self.assertIn("06-normal.mp4", draft)
        self.assertNotIn("07-interaction", draft)

    def test_invalid_subsets_leave_no_output(self):
        for args, expected in (
            (("--only", "02", "02"), "distinct roles"),
            (("--only", "01", "07"), "Give three times with --interaction"),
            (("--only", "04", "--normal", *NORMAL), "Remove --normal"),
            (("--only", "02", "08"), "invalid choice"),
        ):
            with self.subTest(args=args):
                before = self.snapshot()
                result = self.run_cli(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn(expected, result.stderr)
                self.assertEqual(before, self.snapshot())

    def test_prompt_symlink_refused(self):
        try:
            (self.folder / "01-look.prompt.txt").symlink_to("missing.txt")
        except (OSError, NotImplementedError):
            self.skipTest("Symlinks unavailable")
        result = self.run_cli("--only", "01", "--prompts")
        self.assertEqual(result.returncode, 2)
        self.assertIn("regular prompt file", result.stderr)
        self.assertFalse((self.folder / "visual-brief.md").exists())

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

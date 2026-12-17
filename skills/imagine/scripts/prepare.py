#!/usr/bin/env python3
"""Check seven local assets, extract chosen moments and start a linked visual brief."""
import argparse
import hashlib
import math
from pathlib import Path
import shutil
import subprocess
import tempfile

STEMS = ("01-look", "02-use", "03-alternative", "04-failure", "05-polish",
         "06-normal", "07-interaction")
STILLS = {".png", ".jpg", ".jpeg", ".webp"}
CLIPS = {".mp4", ".webm", ".mov"}


def find_assets(folder):
    seen = {}
    for i, stem in enumerate(STEMS):
        allowed = STILLS if i < 5 else CLIPS
        matches = [p for p in folder.iterdir() if p.stem == stem and
                   p.suffix.lower() in allowed and p.is_file() and not p.is_symlink()]
        if len(matches) != 1:
            raise ValueError(f"Expected one {stem} file ({', '.join(sorted(allowed))})")
        path = matches[0]
        digest = hashlib.sha256()
        with path.open("rb") as f:
            for block in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(block)
        key = digest.digest()
        if key in seen:
            raise ValueError(f"{path.name} duplicates {seen[key]}")
        seen[key] = path.name
        yield path


def decode(path, *output):
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist",
           "file,pipe", "-i", str(path), "-map", "0:v:0", *output]
    result = subprocess.run(cmd, capture_output=True, timeout=120)
    if result.returncode:
        raise ValueError(f"Cannot decode {path.name}: {result.stderr.decode(errors='replace')[:400]}")
    return result.stdout


def extract(path, times, destination):
    if any(not math.isfinite(t) or t < 0 for t in times) or not times[0] < times[1] < times[2]:
        raise ValueError(f"Give three increasing nonnegative times for {path.name}")
    frames, links = set(), []
    for i, seconds in enumerate(times, 1):
        stamp = f"{seconds:.3f}"
        png = decode(path, "-ss", stamp, "-frames:v", "1", "-c:v", "png",
                     "-f", "image2pipe", "pipe:1")
        if not png:
            raise ValueError(f"No frame in {path.name} at {stamp}s. Choose an earlier time.")
        frames.add(hashlib.sha256(png).digest())
        name = f"{path.stem}-{i}-{stamp}s.png"
        (destination / name).write_bytes(png)
        links.append(f"[{stamp}s](frames/{name})")
    if len(frames) == 1:
        raise ValueError(f"All three frames of {path.name} match. Check motion and timing.")
    return " · ".join(links)


def prepare(folder, normal, interaction):
    brief, frames = folder / "visual-brief.md", folder / "frames"
    if any(p.exists() or p.is_symlink() for p in (brief, frames)):
        raise ValueError("Existing brief or frames. Use a fresh revision folder.")
    paths = list(find_assets(folder))
    template = Path(__file__).resolve().parents[1] / "references" / "visual-brief.md"
    text = template.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        staging = Path(tmp) / "frames"
        staging.mkdir()
        for i, path in enumerate(paths, 1):
            decode(path, "-f", "null", "-")
            links = f"[{path.name}]({path.name})"
            if i >= 6:
                links += " · " + extract(path, normal if i == 6 else interaction, staging)
            text = text.replace("{{%02d}}" % i, links)
        staging.rename(frames)
        with brief.open("x", encoding="utf-8") as f:
            f.write(text)
    print(f"Inspect the six frames and complete the draft at {brief}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Fresh folder with the seven numbered media files")
    for key in ("normal", "interaction"):
        parser.add_argument("--" + key, type=float, nargs=3, required=True,
                            metavar=("BEFORE", "DURING", "AFTER"), help="Times in seconds")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("FFmpeg is required for automatic extraction.")
    try:
        prepare(args.folder.resolve(), args.normal, args.interaction)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

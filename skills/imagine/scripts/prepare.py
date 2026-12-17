#!/usr/bin/env python3
"""Check selected media, extract chosen moments and draft a linked visual brief."""
import argparse
import hashlib
import math
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

STEMS = ("01-look", "02-use", "03-alternative", "04-failure", "05-polish",
         "06-normal", "07-interaction")
STILLS = {".png", ".jpg", ".jpeg", ".webp"}
CLIPS = {".mp4", ".webm", ".mov"}
ROLES = tuple(stem[:2] for stem in STEMS)


def find_assets(folder, roles):
    seen = {}
    for i, stem in enumerate(STEMS):
        if stem[:2] not in roles:
            continue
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
    return links


def prompt_note(path, include_prompts):
    sidecar = path.with_suffix(".prompt.txt")
    if not include_prompts or (not sidecar.is_symlink() and not sidecar.exists()):
        return "**Prompt or source** — [Actual prompt and references, or source and method.]"
    if sidecar.is_symlink() or not sidecar.is_file():
        raise ValueError(f"Use a regular prompt file for {path.name}")
    value = sidecar.read_text(encoding="utf-8")
    if not value.strip():
        raise ValueError(f"Empty prompt for {path.name}")
    # Indent as literal Markdown so multi-line prompts cannot inject links or headings.
    block = "\n".join("        " + line for line in value.splitlines())
    return "**Submitted prompt**\n\n" + block + "\n"


def render_brief(template, roles, values):
    # Each template bullet owns its nested prompt or timestamp lines.
    result = []
    enabled = True
    for line in template.splitlines():
        if line.startswith("## "):
            enabled = True
            if line == "## Pictures" and not set(roles).intersection(ROLES[:5]):
                continue
            if line == "## Video notes" and not set(roles).intersection(ROLES[5:]):
                continue
        match = re.match(r"^- [*][*](\d{2}) · ", line)
        if match:
            enabled = match[1] in roles
        if enabled or not line:
            # Single pass preserves placeholder-like text inside imported prompts.
            result.append(re.sub(r"{{([0-9a-z-]+)}}", lambda m: values[m[1]], line))
    return "\n".join(result).strip() + "\n"


def prepare(folder, normal, interaction, roles=ROLES, prompts=False):
    if not roles or len(set(roles)) != len(roles) or not set(roles).issubset(ROLES):
        raise ValueError("Give distinct roles from 01 through 07")
    times = {"06": normal, "07": interaction}
    for role, option in (("06", "--normal"), ("07", "--interaction")):
        if role in roles and times[role] is None:
            raise ValueError(f"Give three times with {option} for {role}")
        if role not in roles and times[role] is not None:
            raise ValueError(f"Remove {option} or include {role} in --only")
    brief, frames = folder / "visual-brief.md", folder / "frames"
    if any(p.exists() or p.is_symlink() for p in (brief, frames)):
        raise ValueError("Existing brief or frames. Use a fresh revision folder.")
    paths = list(find_assets(folder, roles))
    template = Path(__file__).resolve().parents[1] / "references" / "visual-brief.md"
    text = template.read_text(encoding="utf-8")
    values = {}
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        staging = Path(tmp) / "frames"
        for path in paths:
            role = path.stem[:2]
            decode(path, "-f", "null", "-")
            values[role] = f"[{path.name}]({path.name})"
            if role in times:
                staging.mkdir(exist_ok=True)
                links = extract(path, times[role], staging)
                for i, link in enumerate(links, 1):
                    values[f"{role}-{i}"] = link
            else:
                values[f"{role}-prompt"] = prompt_note(path, prompts)
        draft = render_brief(text, roles, values)
        with brief.open("x", encoding="utf-8") as f:
            try:
                f.write(draft)
                f.flush()
                if staging.exists():
                    staging.rename(frames)
            except OSError:
                brief.unlink()
                raise
    print(f"Inspect the selected media and complete the draft at {brief}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Fresh folder containing the selected media")
    parser.add_argument("--only", nargs="+", choices=ROLES, default=ROLES,
                        help="Include only these role numbers, e.g. 01 03 05")
    parser.add_argument("--prompts", action="store_true",
                        help="Include reviewed UTF-8 <still-stem>.prompt.txt files if present")
    for key in ("normal", "interaction"):
        parser.add_argument("--" + key, type=float, nargs=3,
                            metavar=("BEFORE", "DURING", "AFTER"), help="Times in seconds")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("FFmpeg is required for automatic extraction.")
    try:
        prepare(args.folder.resolve(), args.normal, args.interaction, args.only, args.prompts)
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

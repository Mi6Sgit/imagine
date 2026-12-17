"""Build the Imagine plugin from a clean, explicit file list."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

FILES = (
    "plugin.json", "LICENSE", "PRIVACY.md", "assets/imagine.svg",
    "skills/imagine/LICENSE", "skills/imagine/SKILL.md",
    "skills/imagine/agents/openai.yaml", "skills/imagine/references/visual-brief.md",
    "skills/imagine/scripts/prepare.py",
)


def build(root):
    manifest = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    if len(version.split(".")) != 3 or not all(n.isdigit() for n in version.split(".")):
        raise ValueError("Expected a numeric major.minor.patch version")
    destination = root / "dist" / f"Imagine-Visual-Briefs-{version}.zip"
    destination.parent.mkdir(exist_ok=True)
    with ZipFile(destination, "w") as bundle:
        for name in FILES:
            path = root / name
            if not path.is_file() or path.is_symlink() or root not in path.resolve().parents:
                raise ValueError(f"Expected a regular file in the project: {name}")
            info = ZipInfo(name, date_time=(2026, 12, 17, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(destination) as bundle:
        if bundle.testzip() or tuple(bundle.namelist()) != FILES:
            raise ValueError("Archive failed integrity checks")
    return destination


if __name__ == "__main__":
    print(build(Path(__file__).resolve().parents[1]))

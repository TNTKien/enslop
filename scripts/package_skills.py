#!/usr/bin/env python3
"""Build one portable ZIP per Enslop skill (no dependencies required)."""

import argparse
from pathlib import Path
import zipfile

from validate_skills import check

ROOT = Path(__file__).resolve().parents[1]


def package(output_dir: Path) -> list[Path]:
    problems = check()
    if problems:
        raise ValueError("Cannot package invalid skills: " + "; ".join(problems))
    results = []
    for skill_dir in sorted((ROOT / "skills").iterdir()):
        if not skill_dir.is_dir():
            continue
        output_file = output_dir / skill_dir.name / "skill.zip"
        output_file.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output_file, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(skill_dir.rglob("*")):
                if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                    archive.write(path, arcname=(Path(skill_dir.name) / path.relative_to(skill_dir)).as_posix())
        results.append(output_file)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist", help="Output directory (default: dist/)")
    args = parser.parse_args()
    for result in package(args.output):
        print(result)

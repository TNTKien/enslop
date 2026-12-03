#!/usr/bin/env python3
"""Assemble local release artifacts and checksums; never publish or tag."""

import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import zipfile

from build_showcase import build
from package_skills import package

ROOT = Path(__file__).resolve().parents[1]


def zip_tree(source, output):
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo(path.relative_to(source).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes())


def main():
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    output = ROOT / "dist/release" / version
    output.mkdir(parents=True, exist_ok=True)
    artifacts = []
    with tempfile.TemporaryDirectory(prefix="enslop-release-") as folder:
        staging = Path(folder).resolve()
        for archive in package(staging / "skills"):
            destination = output / f"{archive.parent.name}-{version}.zip"
            shutil.copy2(archive, destination)
            artifacts.append(destination)
        build(staging / "site")
        website = output / f"enslop-website-{version}.zip"
        zip_tree(staging / "site", website)
        artifacts.append(website)
        source = staging / "source"
        source.mkdir()
        for name in ("pyproject.toml", "README.md"):
            shutil.copy2(ROOT / name, source / name)
        shutil.copytree(ROOT / "skills/enslop-max", source / "skills/enslop-max", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        subprocess.run([sys.executable, "-m", "pip", "wheel", str(source), "--no-deps", "--no-build-isolation", "--wheel-dir", str(staging / "wheels")], check=True)
        wheel, = (staging / "wheels").glob("enslop-*.whl")
        target = output / wheel.name
        shutil.copy2(wheel, target)
        artifacts.append(target)
    checksums = "".join(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n" for path in sorted(artifacts))
    (output / "SHA256SUMS").write_text(checksums, encoding="utf-8", newline="\n")
    print(f"OK: {len(artifacts)} release artifacts plus SHA256SUMS: {output}")


if __name__ == "__main__":
    main()

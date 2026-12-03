#!/usr/bin/env python3
"""Build a wheel and exercise the installed CLI outside its source checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import venv
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def run(command, cwd):
    result = subprocess.run(list(map(str, command)), cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if result.returncode:
        raise RuntimeError(result.stdout + result.stderr)
    return result.stdout


def main():
    version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    with tempfile.TemporaryDirectory(prefix="enslop-wheel-") as temporary:
        root = Path(temporary).resolve()
        source = root / "source"
        source.mkdir()
        for name in ("pyproject.toml", "README.md"):
            shutil.copy2(ROOT / name, source / name)
        shutil.copytree(ROOT / "skills/enslop-max", source / "skills/enslop-max",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        wheels = root / "wheels"
        run([sys.executable, "-m", "pip", "wheel", source, "--no-deps", "--no-build-isolation", "--wheel-dir", wheels], root)
        wheel, = wheels.glob("enslop-*.whl")
        with zipfile.ZipFile(wheel) as archive:
            assert archive.testzip() is None
            assert "enslop/references/slop-catalog.json" in archive.namelist()
            assert "enslop/references/transformation-engine.md" in archive.namelist()
        environment = root / "venv"
        venv.EnvBuilder(with_pip=True).create(environment)
        binary_dir = environment / ("Scripts" if os.name == "nt" else "bin")
        python = binary_dir / ("python.exe" if os.name == "nt" else "python")
        cli = binary_dir / ("enslop.exe" if os.name == "nt" else "enslop")
        run([python, "-m", "pip", "install", "--no-deps", wheel], root)
        assert run([cli, "--version"], root).strip() == f"enslop {version}"
        assert run([python, "-m", "enslop", "--version"], root).strip() == f"enslop {version}"
        app = root / "app"
        app.mkdir()
        page = app / "index.html"
        original = "<h1>Browse notes</h1>"
        page.write_text(original, encoding="utf-8")
        plan = root / "plan.json"
        run([cli, "plan", app, "--output", plan], root)
        handoff = json.loads(run([cli, "apply", app, "--plan", plan, "--json"], root))
        assert handoff["status"] == "awaiting-agent" and handoff["source_modified"] is False
        assert page.read_text(encoding="utf-8") == original
        page.write_text('<h1 class="text-6xl">Unlock your potential</h1>', encoding="utf-8")
        report = json.loads(run([cli, "report", app, "--plan", plan, "--json"], root))
        assert report["comparison"]["score_delta"] > 0
        assert report["certification"]["quality_status"] == "not-reviewed"
        badge = root / "badge.svg"
        run([cli, "report", app, "--plan", plan, "--format", "svg", "--output", badge], root)
        assert "static" in badge.read_text(encoding="utf-8")
        preset = root / "preset.json"
        # Obtain the example from the installed wheel rather than the source checkout.
        with zipfile.ZipFile(wheel) as archive:
            preset.write_bytes(archive.read("enslop/references/community-preset.example.json"))
        run([cli, "validate-preset", preset], root)
        custom = json.loads(run([cli, "plan", app, "--preset-file", preset], root))
        assert custom["selection"]["archetype"] == "paperclip-productivity"
    print(f"OK: wheel {version}, both entrypoints, plan/apply/report, SVG and community presets work in isolation")


if __name__ == "__main__":
    main()

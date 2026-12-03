#!/usr/bin/env python3
"""The Slop Meter: a deliberately unserious, read-only static source heuristic.

Usage:
    python slop_meter.py path/to/app
    python slop_meter.py path/to/app --json

No dependencies. Does NOT measure real design quality, code quality, or accessibility.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

EXCLUDED_DIRS = {
    ".git", ".next", ".nuxt", ".svelte-kit", ".turbo", ".cache",
    "node_modules", "vendor", "dist", "build", "coverage", "out",
    "target", "venv", ".venv", "__pycache__", ".idea", ".vscode",
}
EXTENSIONS = {
    ".html", ".css", ".scss", ".less", ".js", ".jsx", ".ts",
    ".tsx", ".vue", ".svelte", ".astro", ".mdx",
}
MAX_FILE_BYTES = 2_000_000
MAX_FILES = 1500

# A small, explicit inventory of cliches. More matches = more trophies.
PATTERNS = {
    "visual": [
        ("obligatory gradients", r"bg-gradient-to-|linear-gradient\(|radial-gradient\(|from-(?:violet|purple|fuchsia)-", 4),
        ("purple/cyan industrial complex", r"#(?:8b5cf6|6366f1|06b6d4|d946ef)\b|(?:bg|text|border)-(?:violet|purple|indigo|cyan)-", 3),
        ("glassmorphism", r"backdrop-blur|backdrop-filter|glassmorphism", 5),
        ("round everything", r"rounded-(?:2xl|3xl|full)|border-radius\s*:\s*(?:2[4-9]|[3-9][0-9])px", 3),
        ("bento/feature tiles", r"\bbento\b|feature-card|featureCard|stat-card|statCard", 3),
        ("glowing cards", r"shadow-(?:xl|2xl)|drop-shadow|box-shadow", 2),
    ],
    "copy": [
        ("sparkles/rockets", r"✨|🚀|💫|✦", 5),
        ("AI buzzwords", r"\b(?:seamless|supercharge|unleash|unlock|effortless|next-level|revolutionary)\b", 4),
        ("Vietnamese buzzwords", r"nâng tầm|mở khóa|khai phá|đột phá|trải nghiệm khác biệt", 4),
        ("AI-powered flex", r"AI[- ]powered|powered by AI", 4),
    ],
    "motion": [
        ("animated everything", r"@keyframes|animate-(?:pulse|bounce|spin)|animation-iteration-count", 4),
        ("hover theater", r"hover:(?:scale-|\-translate-y-|shadow-)|transition-all", 3),
        ("floating backgrounds", r"\b(?:float|floating|orb|shimmer|glow)\b", 2),
    ],
}
COMPILED = {
    category: [(label, re.compile(pattern, re.I), weight) for label, pattern, weight in rules]
    for category, rules in PATTERNS.items()
}


def iter_sources(path: Path):
    if path.is_file():
        if path.suffix.lower() in EXTENSIONS and not path.is_symlink():
            yield path
        return
    count = 0
    for root, dirs, files in os.walk(path, followlinks=False):
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED_DIRS and not d.startswith("."))
        for name in sorted(files):
            if name.startswith(".") or Path(name).suffix.lower() not in EXTENSIONS:
                continue
            file_path = Path(root) / name
            if file_path.is_symlink() or not file_path.is_file():
                continue
            yield file_path
            count += 1
            if count >= MAX_FILES:
                return


def analyze(path: Path) -> dict:
    by_category = {category: 0 for category in COMPILED}
    findings = []
    scanned = 0
    for file_path in iter_sources(path):
        try:
            if file_path.stat().st_size > MAX_FILE_BYTES:
                continue
            source = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        scanned += 1
        display_path = file_path.name if path.is_file() else str(file_path.relative_to(path))
        for category, rules in COMPILED.items():
            for label, regex, weight in rules:
                count = len(regex.findall(source))
                if not count:
                    continue
                contribution = weight * min(count, 3)
                by_category[category] += contribution
                findings.append({
                    "category": category,
                    "signal": label,
                    "file": display_path,
                    "matches": count,
                    "points": contribution,
                })
    # Scores saturate intentionally; this is a meme meter, not a statistical model.
    score = min(100, sum(by_category.values()))
    label = (
        "Almost human" if score < 15 else
        "Suspiciously polished" if score < 35 else
        "Certified AI Slop" if score < 65 else
        "Nuclear Slop Singularity"
    )
    findings.sort(key=lambda item: (-item["points"], item["file"], item["signal"]))
    return {
        "slop_score": score,
        "max_score": 100,
        "label": label,
        "scanned_files": scanned,
        "dimensions": by_category,
        "signals": findings[:12],
        "disclaimer": "Comedic, non-normative source-pattern heuristic; not a design, accessibility, security, or code-quality score.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Comedic static AI Slop Meter (read-only).")
    parser.add_argument("path", type=Path, help="Source project directory or supported source file")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()
    path = args.path.expanduser().resolve()
    if not path.exists():
        parser.error(f"path does not exist: {path}")
    result = analyze(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    print(f"Slop Score: {result['slop_score']}/100 — {result['label']}")
    print(f"Scanned: {result['scanned_files']} source files")
    for category, points in result["dimensions"].items():
        print(f"  {category.title():7s} {points} raw slop points")
    if result["signals"]:
        print("Most incriminating evidence:")
        for item in result["signals"][:6]:
            print(f"  +{item['points']:2d} {item['signal']} ({item['file']})")
    print("Disclaimer: a joke heuristic, not a real quality metric.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

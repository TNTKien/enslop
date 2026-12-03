# Enslop — the anti-unslop skill collection

**Make your app look as if an AI made it. On purpose.**

A satirical suite of reusable AI Agent Skills for turning bland, carefully-designed web apps into stereotypical AI-generated SaaS experiences — glowing violet gradients, bento grids, glassy cards, breathless marketing copy and gratuitous motion.

> **Designed to look cursed, not to become broken.** The skills preserve behavior, accessibility, factual claims and app security.

## The four installable skills

| Skill | Job | Say this |
| --- | --- | --- |
| **Enslop UI** | Add AI-template visuals, hero sections, bento grids, purple gradients, round-everything cards | `Enslop this React UI, intensity 2.` |
| **Enslop Copy** | Inject generic startup copy into headings and noncritical microcopy | `Biến phần headline này thành AI slop cấp độ 3.` |
| **Enslop Motion** | Add ambient orbs, shimmer, hover lift and entrances | `Make the dashboard animations look painfully AI-generated.` |
| **Enslop Max** | Do all three; includes standalone static Slop Meter | `Enslop this app, level 3, preset cosmic-ai. Don't break anything.` |

## Slop levels

- `1` — **Suspiciously polished:** just enough generic aesthetic to raise an eyebrow.
- `2` — **Certified AI Slop:** maximal recognizable startup-template energy. Default.
- `3` — **Nuclear Slop Singularity:** shocking density of coherent tropes; still functional.

## Presets (Enslop Max)

`generic-ai-saas`, `glassy-startup`, `violet-dashboard`, `cosmic-ai`, `enterprise-template`.

## Installation

Each skill is a standalone folder under `skills/`. Install only the skill(s) you want using your agent's skill-loader instructions. For a ZIP-based installer, package each skill **separately** as `skill.zip`; do not upload a ZIP containing multiple skills.

For tools that load Skills from a local directory, use one `skills/<skill-name>/` directory at a time as the skill root, following that tool's instructions.

## The Slop Meter

In `skills/enslop-max/scripts/slop_meter.py`:

```bash
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --json
```

Read-only Python, stdlib only. Scans common frontend source files while ignoring build and dependency folders. `0–100` is a **humorous, heuristic trope score**, not a scientifically valid design assessment.

## Suggested prompt

```text
Enslop this app at intensity 3 with the generic-ai-saas preset.
Make it look like an AI vibe-coded it in one prompt:
- violet-to-cyan gradients, giant glass cards and too many pills
- pompous but factually accurate marketing copy
- overproduced but reduced-motion-safe microinteractions
Preserve all routes, forms, APIs, data, and responsiveness.
Run available checks, then tell me the before/after Slop Score.
```

## How to work on it

1. Add or refine visual cues in `enslop-ui/references`.
2. Add a new copy trope in `enslop-copy/references`.
3. Add a dependency-free motion recipe in `enslop-motion/references`.
4. Expose presets and workflows through `enslop-max/`.
5. Run the validator and package each skill separately.

This is a parody/design exercise, not a recommendation to fabricate trust signals or intentionally degrade production software.

## Packaging and testing

```bash
python -m unittest discover -s tests -v
python /home/oai/skills/skill-creator/scripts/package_skill.py skills/enslop-ui dist/enslop-ui
```

The packaging script is part of the local ChatGPT skill-creator environment; use your platform's equivalent validator/packager if unavailable.

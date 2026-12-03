# Enslop ✨

**Because your app doesn't look AI-generated enough.**

Enslop is a satirical collection of four portable **Agent Skills** that deliberately give existing apps the unmistakable look of a one-prompt AI-generated SaaS: violet gradients, glass cards, bento grids, excessive pills, inflated startup copy, and overly enthusiastic motion.

> **Make it look AI-generated. Keep it actually usable.** The joke targets visual clichés, not users, security, functionality, or accessibility.

[Tiếng Việt](README.vi.md) · [Installation guide & compatibility](docs/INSTALL.md) · [Agent Skills open specification](https://agentskills.io/specification)

## Install with the Skills CLI (recommended)

The project uses the open Agent Skills layout (`skills/<name>/SKILL.md`), discoverable by the [Skills CLI](https://skills.sh/docs). Run from **your app's directory**:

```bash
# Discover all available skills before installing
npx skills add TNTKien/enslop --list

# Install interactively (choose skills + supported agents)
npx skills add TNTKien/enslop

# Install one skill for specific coding agents
npx skills add TNTKien/enslop --skill enslop-max -a claude-code -a codex

# Install globally instead of into the current project
npx skills add TNTKien/enslop --skill enslop-max -g
```

`npx skills` currently requires **Node.js 22.20+**. The CLI can target Claude Code, Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot and other supported agents; installed skills are read by the **agent**, so availability is not guaranteed in every chat interface that uses a similarly named model. See [compatibility / manual installation](docs/INSTALL.md).

### Claude Code plugin marketplace (alternative)

Install all four skills as one Claude Code plugin:

```bash
claude plugin marketplace add TNTKien/enslop
claude plugin install enslop@enslop
```

This route uses the checked-in `.claude-plugin/` manifests and the **same** canonical `skills/` directories, with no duplicate instructions. Individual skills can also be installed through `npx skills` instead. Do not install the same skills twice in a workspace unless you intend to maintain two copies.

### Gemini CLI native installer (alternative)

```bash
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-max --scope workspace
```

Run once per desired skill directory (`enslop-ui`, `enslop-copy`, `enslop-motion`, or `enslop-max`).

## Pick your poison

| Skill | What it does | Try asking |
| --- | --- | --- |
| [`enslop-ui`](skills/enslop-ui/SKILL.md) | AI-template visuals, glass cards, gradient hero, giant rounded corners | `Enslop this React UI, intensity 2.` |
| [`enslop-copy`](skills/enslop-copy/SKILL.md) | Comically generic but factually correct startup copy | `Make these landing-page headlines sound AI-written.` |
| [`enslop-motion`](skills/enslop-motion/SKILL.md) | Floating orbs, shimmer, hover lift, reduced-motion-safe entrances | `Make the animations painfully AI-generated.` |
| [`enslop-max`](skills/enslop-max/SKILL.md) | Full makeover + optional read-only Slop Meter | `Enslop this app, level 3, preset cosmic-ai. Keep it working.` |

**Intensity:** `1` suspiciously polished · `2` certified AI slop (default) · `3` nuclear slop, still usable.

**Presets:** `generic-ai-saas`, `glassy-startup`, `violet-dashboard`, `cosmic-ai`, `enterprise-template`.

## Slop Meter

`enslop-max` ships an optional, dependency-free, read-only Python tool:

```bash
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --json
```

These paths apply **when running from this repository**. After installing a skill elsewhere, resolve the `scripts/` directory relative to the installed skill's `SKILL.md`, not relative to the app. The `0–100` score is a humorous count of recurring tropes, **not** a design-quality or AI-authorship detector.

## Distribute / contribute

```bash
# Validate portable metadata, relative resources and Claude marketplace manifests
python scripts/validate_skills.py

# Run regression tests
python -m unittest discover -s tests -v

# Build four independent ZIP files, each containing one complete skill
python scripts/package_skills.py
```

Outputs: `dist/enslop-ui/skill.zip`, `dist/enslop-copy/skill.zip`, etc. ZIPs can be uploaded *individually* to compatible ZIP-based skill importers (for example, supported ChatGPT and Claude interfaces). Do not upload a multi-skill source archive as a single skill.

GitHub Actions checks skill metadata, scripts, ZIP packages, and `npx skills` discovery on push / pull request. Enslop works without a required runtime dependency or mandatory AI vendor. Different agents may follow the same skill instructions differently.

This is a parody/design exercise. Never fabricate testimonials, performance claims, integrations, statistics, or real AI capabilities. Do not make the app technically broken on purpose.

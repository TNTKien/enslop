# Enslop ✨

**Making artificial intelligence look artificial again.**

Enslop is an agent-assisted parody framework with four portable **Agent Skills**, an optional CLI, and a React-powered experimental Slop Laboratory. It deliberately gives existing apps the unmistakable look of a one-prompt AI-generated SaaS: violet gradients, glass cards, bento grids, excessive pills, inflated startup copy, and overly enthusiastic motion.

> **Make it look AI-generated. Keep it actually usable.** The joke targets visual clichés, not users, security, functionality, or accessibility.

[Installation guide](docs/INSTALL.md) · [Demo & gallery](docs/SHOWCASE.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Slop-Driven Development

Reusable archetypes, deliberate aesthetic excess, and honest evidence:

- A [React/Vite Slop Laboratory](docs/SHOWCASE.md): three shared-state interactive specimens, five independently composed archetypes, three intensity levels and responsive preview controls. The legacy 45 source-measured v1.0 archives remain available separately; their scores are not presented as measurements of the new React designs.
- Shareable Markdown/JSON reports and **SVG README badges**, with static analysis kept separate from reviewer-reported quality checks. [Certification contract](spec/certification.md).
- Data-only **community presets**, an example to adapt and a validator. Each of the four skills can use a supplied preset independently. [Contribution guide](CONTRIBUTING.md).
- Regression checks for configuration, plan freshness, review results, isolated skill/CLI installation, gallery/source consistency and demo behavior. CI covers Windows/Linux and Python 3.11/3.13; rendered browser checks remain a separate release check.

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
| [`enslop-max`](skills/enslop-max/SKILL.md) | Full makeover + optional Transformation Engine and Slop Meter | `Enslop this app, level 3, preset cosmic-ai. Keep it working.` |

**Intensity:** `1` suspiciously polished · `2` certified AI slop (default) · `3` nuclear slop, still usable.

**Archetypes (also accepted as presets):** `generic-ai-saas`, `glassy-startup`, `violet-dashboard`, `cosmic-ai`, `enterprise-template`.

## Archetypes, rules & intensity

All four skills use the same [Slop Specification](spec/slop-specification.md) and [structured catalog](spec/slop-catalog.json): **five archetypes, fourteen rules, three intensity levels**.

- **Archetypes** define a coherent visual direction, copy voice, motion style and candidate rules. `preset` is an alias for `archetype`.
- **Rules** have stable IDs, a module (`ui`, `copy`, `motion`), applicable page types and an observable acceptance criterion. Override individual rules with `on` / `off`.
- **Intensity** controls UI treatment density, copy buzzword limits, visible animation loops and hover displacement. It never expands the requested scope or relaxes preservation constraints.

Try: `Use enslop-copy with archetype enterprise-template, intensity 1. Keep functional labels literal.` Or: `Enslop this dashboard with archetype violet-dashboard, intensity 2; turn prefer-glass-panels off.` An optional project `enslop.config.json` can hold these choices; see the [example](skills/enslop-max/assets/enslop.config.example.json). Agents can read the config directly; the optional engine also resolves it automatically.

Each skill carries a complete local copy of the shared contract. Install just one skill and it still works without sibling skills, a repository checkout, a network fetch or Python.

## The Transformation Engine

The optional CLI connects configuration, the shared rule catalog and source analysis through **audit → plan → apply → report**. Plans contain source candidates, byte hashes, archetype direction, rule acceptance criteria, intensity budgets and a before-score baseline. Configuration loads automatically from `enslop.config.json`; explicit CLI options take precedence.

```bash
# From this checkout, install the optional CLI (Python 3.11+)
python -m pip install .

enslop audit /path/to/app
enslop plan /path/to/app --archetype cosmic-ai --intensity 2 --output plan.json
enslop apply /path/to/app --plan plan.json --output handoff.md
# Let your coding agent implement the authorized tasks and run project checks
enslop report /path/to/app --plan plan.json --format markdown --output report.md
```

`apply` checks that the saved plan still matches the source, configuration and catalog, then prepares an agent handoff. **The agent implements the changes** and runs the app's checks; the CLI does not rewrite source or launch an AI provider. See the [engine guide](skills/enslop-max/references/transformation-engine.md).

Without installing a Python package, replace `enslop` with `python skills/enslop-max/scripts/enslop.py` from this checkout, or use the script inside an installed Max skill. The runtime uses only Python's standard library. Output files must be new; JSON plans can be reused, while Markdown/text plans are previews.

## Community presets

Define your own archetype with a local JSON file containing visual, copy and motion direction plus an ordered list of existing rules. Start from the [Paperclip Productivity example](presets/paperclip-productivity.json).

```bash
enslop validate-preset presets/paperclip-productivity.json
enslop plan /path/to/app --preset-file presets/paperclip-productivity.json --output plan.json
enslop apply /path/to/app --preset-file presets/paperclip-productivity.json --plan plan.json
```

Repeat `--preset-file` when reporting against that plan, or set `presetFile` in project configuration. Presets share the same intensity budgets and preservation constraints. See the [preset contract](spec/community-presets.md) and [contribution guide](CONTRIBUTING.md).

## Slop Meter

`enslop-max` ships an optional, dependency-free, read-only Python tool:

```bash
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --json

# Save a baseline, make your app changes, then compare the same target
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --json --output before.json
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --baseline before.json --format markdown --output after.md

# Scope the suggestions without changing how source is scored
python skills/enslop-max/scripts/slop_meter.py /path/to/your/web-app --archetype violet-dashboard --page-type dashboard --scope ui copy --rule prefer-glass-panels=off
```

These paths apply **when running from this repository**. After installing a skill elsewhere, resolve the `scripts/` directory relative to the installed skill's `SKILL.md`, not relative to the app. The `0–100` score is a humorous count of recurring tropes, **not** a design-quality or AI-authorship detector.

Reports include file/line evidence, visual/copy/motion scores, before/after comparisons and archetype-aware suggestions. Rule points are capped across the whole scan. Incomplete scans disclose omissions and cannot produce comparisons or recommendations.

`--output` refuses to overwrite existing files. Baselines must use compatible scoring and catalog versions, the same target and the same selection. The direct `slop_meter.py` script does not load project configuration; use `enslop audit` for that. See the [meter guide](skills/enslop-max/references/slop-meter.md) for scoring, compatibility and limitations.

## Certified Slop reports & badges

Export a report and a README badge after the agent's edits:

```bash
enslop report /path/to/app --plan plan.json --format markdown --output report.md
enslop report /path/to/app --plan plan.json --format svg --output badge.svg
```

Link the badge to its report: `[![Certified AI Slop, static source score](badge.svg)](report.md)`. The label is a parody designation, not independent quality assurance. Static analysis stays separate from visual checks and reviewer assertions.

Attach a reviewer result with `report --plan plan.json --result result.json`; unchecked work remains `not-reviewed` or `incomplete`. See the [certification contract](spec/certification.md).

## React Slop Laboratory & source archives

The interactive v1.1 demo uses **React, TypeScript, Vite, Tailwind v4, Motion and archetype-specific CSS Modules**. Styles have distinct component hierarchies (marketing canvas, glass workspace, analytics console, orbital stage and enterprise suite), not just different palettes. Level 1/2/3 progressively changes layout density, content and decorative motion, while the same notebook, checklist and copy behaviors remain functional.

```bash
# Developer preview (Python/CLI is not required)
cd website
npm install
npm run dev

# Full static distribution: React site + legacy source-evidence archive
cd ..
python scripts/build_showcase.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist/site
```

The old v1.0 prepared source snapshots, reports and badges remain available as historical reference, **not** as measurement of the React composition. A React variant must have its own reproducible rendered/source snapshot before it can claim a Slop Meter score. Run the browser tests with `cd website && npx playwright install chromium && npm run test:e2e`. See [showcase notes](docs/SHOWCASE.md).

## Distribute / contribute

```bash
# After editing the canonical spec/ files, refresh checked-in skill bundles
python scripts/sync_spec.py

# Validate specification, bundle freshness, references and distribution metadata
python scripts/validate_skills.py

# Run regression tests
python -m unittest discover -s tests -v
node --test tests/test_website.mjs
cd website && npm run build && cd ..

# Build four independent ZIP files, each containing one complete skill
python scripts/package_skills.py

# Build a wheel, install it into an isolated environment and exercise the CLI
python -m pip install "setuptools>=68" wheel
python scripts/check_cli_distribution.py

 # Build the React demo, legacy source archive and local release bundle
# First run: cd website && npm install && cd ..
python scripts/build_showcase.py
python scripts/package_release.py
```

Outputs: `dist/enslop-ui/skill.zip`, `dist/enslop-copy/skill.zip`, etc. ZIPs can be uploaded *individually* to compatible ZIP-based skill importers (for example, supported ChatGPT and Claude interfaces). Do not upload a multi-skill source archive as a single skill.

Edit shared definitions only in `spec/`, then run the sync command and commit both the sources and generated `skills/*/references/slop-{specification.md,catalog.json}` files. They are regular files so Git-based installers and ZIP importers get the same self-contained skill. `python scripts/sync_spec.py --check` checks without writing; validation and packaging fail on missing or stale bundles. No build step is needed when installing from Git.

GitHub Actions checks skill metadata, scripts, isolated ZIP and wheel workflows, and `npx skills` discovery on push / pull request. Enslop works without a mandatory AI vendor. Different agents may follow the same skill instructions differently.

See [contributing](CONTRIBUTING.md) for development guidance, [releasing](docs/RELEASING.md) for compatibility and artifacts, and the [changelog](CHANGELOG.md) for release history.

This is a parody/design exercise. Never fabricate testimonials, performance claims, integrations, statistics, or real AI capabilities. Do not make the app technically broken on purpose.

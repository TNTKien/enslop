# Installing Enslop across AI coding agents

Enslop follows the [Agent Skills open specification](https://agentskills.io/specification): **each skill is one folder containing `SKILL.md`**, plus optional `references/`, `scripts/`, `assets/`, and `agents/` metadata. There is one canonical copy of each skill in [`../skills`](../skills/).

Every skill includes the shared specification, catalog, community-preset and certification guidance. These checked-in copies share the same archetypes, rules and intensity contract. A specialist can be installed alone, and Max contains enough guidance for all three modules without the specialists. Copy the entire skill folder; there is no dependency on the repository's `spec/` directory or on symlinks to another installation. Enslop 1.0 uses specification version 0.2; Max's optional meter and report format remain version 0.3.

Existing preset names continue to work as archetype IDs. Configuration is optional and agent-readable; it does not require a CLI. Skills with different bundled specification versions use the initiating skill's contract for a workstream and report the mismatch; update complete skill folders together when convenient.

## Option A: Skills CLI (recommended for most coding agents)

The [Skills CLI](https://skills.sh/docs) discovers Enslop directly from GitHub; you don't need to download ZIPs or copy files manually.

```bash
npx skills add TNTKien/enslop --list
npx skills add TNTKien/enslop
npx skills add TNTKien/enslop --skill enslop-ui --skill enslop-copy -a cursor
npx skills add TNTKien/enslop --skill enslop-max -a claude-code -a codex
npx skills add TNTKien/enslop --skill enslop-max -a gemini-cli -a opencode -a github-copilot
npx skills add TNTKien/enslop --skill enslop-max -g
```

Run from the **app** directory for project installation (default); `-g` targets your user-wide skill directory. Current Skills CLI versions require Node.js 22.20+. Run `npx skills list` to inspect installed skills and `npx skills update` to check for updates. The CLI's `-a` flags only name targets; having a supported target doesn't necessarily imply the associated app is installed/configured.

Supported targets are maintained by the Skills CLI, not by Enslop. Examples here include Claude Code (`claude-code`), OpenAI Codex (`codex`), Cursor (`cursor`), Gemini CLI (`gemini-cli`), OpenCode (`opencode`), and GitHub Copilot (`github-copilot`). New target IDs and directories may vary with CLI releases.

## Option B: Claude Code native plugin marketplace

Use the [`../.claude-plugin/marketplace.json`](../.claude-plugin/marketplace.json) and [`../.claude-plugin/plugin.json`](../.claude-plugin/plugin.json) bundled in this repo:

```bash
claude plugin marketplace add TNTKien/enslop
claude plugin install enslop@enslop
```

Or use `/plugin marketplace add TNTKien/enslop` and `/plugin install enslop@enslop` inside Claude Code. This installs the four canonical skills together; Claude Code exposes namespaced slash commands such as `/enslop:enslop-max`. Do **not** also install the same skills with `npx skills` in the same scope unless you explicitly want both copies.

## Option C: Gemini CLI native skill manager

Install individual skills from the GitHub repository:

```bash
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-ui --scope workspace
gemini skills install https://github.com/TNTKien/enslop.git --path skills/enslop-max --scope workspace
```

`--scope workspace` installs to the current project (Gemini defaults to user scope). Verify with `gemini skills list --all` or `/skills list` in Gemini CLI. Gemini can also read compatible skills in `.agents/skills/`.

## Option D: Native directories / manual install

If your preferred manager isn't available, copy any *complete* Enslop skill directory (not just its `SKILL.md`) into one of the supported skill directories for your agent:

| Coding agent | Example project skill directory | Project or user docs |
| --- | --- | --- |
| Claude Code | `.claude/skills/<skill-name>/` | [Claude Code Skills](https://code.claude.com/docs/en/skills) |
| Codex | `.agents/skills/<skill-name>/` | [OpenAI Skills](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | `.cursor/skills/<skill-name>/` | [Skills CLI](https://skills.sh/docs) |
| Gemini CLI | `.gemini/skills/<skill-name>/` or `.agents/skills/<skill-name>/` | [Gemini Skills](https://geminicli.com/docs/cli/skills/) |
| OpenCode | `.opencode/skills/<skill-name>/` or `.agents/skills/<skill-name>/` | [OpenCode Skills](https://opencode.ai/docs/skills/) |
| GitHub Copilot | `.github/skills/<skill-name>/` or `.agents/skills/<skill-name>/` | [Copilot Agent Skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |

`<skill-name>` is one of `enslop-ui`, `enslop-copy`, `enslop-motion`, or `enslop-max`. `.agents/skills/` is a convenient shared path for some agents, but not an interchangeable path for *every* agent. Avoid copying the same skill into several discovery locations for a single agent, to prevent duplicates.

## Option E: ZIP importer (ChatGPT, Claude, others)

Build standalone archives:

```bash
python scripts/package_skills.py
```

Each output archive at `dist/<skill-name>/skill.zip` includes exactly one skill folder and all supporting files. Upload **one archive per skill** using the target product's own skill import UI; don't upload the multi-skill source ZIP as if it were one skill. ChatGPT/Claude feature availability depends on product, plan and surface. `npx skills` is intended for coding-agent filesystem installation, not direct ChatGPT web installation.

## Optional Transformation Engine CLI

The four skills do not require a Python package. To get the `enslop` console command, install this checkout with Python 3.11+ (a virtual environment is recommended):

```bash
python -m pip install .
enslop --version
python -m enslop --version
```

This installs the engine and its bundled references from the same Max sources, with no third-party runtime dependencies. It does not register skills with coding agents; use one of the routes above for skill installation. The package is installed from this checkout, not assumed to be published on PyPI.

```bash
enslop plan /path/to/app --only ui copy --output plan.json
enslop apply /path/to/app --plan plan.json --output handoff.md
# Your agent implements the authorized tasks and runs project checks
enslop report /path/to/app --plan plan.json --format markdown --output after.md
```

For a standalone Max installation, replace `enslop` with `python <installed-skill-root>/scripts/enslop.py`; no package install is necessary. `apply` validates the plan and emits instructions for the agent; it does not edit application source. Configuration, exclusions, precedence and plan freshness are documented in the bundled [engine guide](../skills/enslop-max/references/transformation-engine.md).

For v1.0 community presets and badges, see the bundled [preset contract](../skills/enslop-max/references/community-presets.md) and [certification contract](../skills/enslop-max/references/certification.md). Use `--preset-file path.json` or config `presetFile`; use `report --format svg --output badge.svg` for a static-score badge. [Migration and release details](RELEASING.md) cover retained v0.4 plans and versioned contracts. The [showcase](SHOWCASE.md) is a separate static website, not a required skill dependency.

## Troubleshooting

- No skill appears: check the install target, trust settings, version, and skill directory. Test discovery with `npx skills add TNTKien/enslop --list`.
- Skill triggers on unrelated requests: Enslop descriptions intentionally only trigger for deliberate parody/enslop requests.
- Script is missing when installed: resolve `scripts/enslop.py` or `scripts/slop_meter.py` from the installed Max skill root, not from your app directory.
- Engine/meter catalog is missing: reinstall the complete Max folder, including `references/`; copying a Python script alone is insufficient.
- `apply` rejects a stale plan: inspect the changes and generate a new JSON plan. Repeat any original `--config` or `--no-config` option. Use `report --plan` after intended source edits.
- Baseline comparison is rejected: use a v0.3 JSON baseline from the same target, selection and detector/catalog versions, with complete nonempty scans. See the [meter guide](../skills/enslop-max/references/slop-meter.md).
- No command-line tool available: skills still provide an instruction-only workflow; running the engine or Slop Meter is optional and should be reported as not run.
- Update a native Claude marketplace install through Claude's plugin update mechanism; use the Skills CLI update commands only for Skills CLI installations.

## Develop and validate

```bash
# Only needed after changing shared definitions under spec/
python scripts/sync_spec.py

python scripts/validate_skills.py
python -m unittest discover -s tests -v
node --test tests/test_website.mjs
python scripts/package_skills.py
python -m pip install "setuptools>=68" wheel
python scripts/check_cli_distribution.py
python scripts/build_showcase.py
```

Shared definitions are maintained in `spec/`; the sync script copies them into each skill's `references/` directory. Commit those copies with the source change so direct Git installation needs no build. `python scripts/sync_spec.py --check` detects missing or stale bundles without modifying them, and both validation and packaging enforce this check.

CI checks specification integrity, bundle freshness, standard layout, transitive local references, isolated standalone ZIPs and CLI wheels, Claude plugin manifests and Skills CLI discovery. These checks validate packaging and discoverability; **they cannot guarantee identical output or behavior across models and products**.

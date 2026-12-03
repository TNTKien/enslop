# Version 1.0 compatibility and release

The package and Claude plugin are version `1.0.0`. The following independently versioned contracts are retained:

| Contract | Version | Compatibility |
| --- | --- | --- |
| Slop Specification / built-in catalog | 0.2 | Existing IDs, aliases, rule on/off choices and intensity budgets |
| Meter report / scoring | 0.3 | Existing scores and compatible baselines; certification is additive metadata |
| Plan manifest | 0.4 | Saved 0.4.0 plans are accepted if source/config/catalog still match |
| Community preset | 1.0 | New data-only external archetypes |
| Reviewer result / certification metadata | 1.0 | New, snapshot-bound, explicitly attributed outcomes |

Existing `audit`, `plan`, `apply` and `report` commands retain their defaults. `apply` still emits an agent handoff without editing source. JSON configuration remains optional. New options are `--preset-file`, config `presetFile`, `report --result`, `report --format svg`, and the `validate-preset` command. Old `slop_meter.py` invocations still work without config auto-loading.

External preset changes alter the extended catalog fingerprint and/or preset file fingerprint. Regenerate a plan after those changes. Reusing a custom preset plan requires the same `--preset-file` or config. Existing local artifact files are not overwritten by CLI commands. Static badges should be regenerated together with their reports after source changes.

All skills bundle the shared contracts and a preset example, so a specialist continues to work independently without Python or Max. Reinstall the entire skill folder to update. A CLI package installation does not register skills with an agent.

## Build local release artifacts

```bash
python -m pip install "setuptools>=68" wheel
python scripts/validate_skills.py
python -m unittest discover -s tests -v
node --test tests/test_website.mjs
node --check website/app.mjs
python scripts/check_cli_distribution.py
python scripts/package_release.py
```

The last command writes `dist/release/1.0.0/`: four individual skill ZIPs, a CLI wheel, a static website ZIP and `SHA256SUMS`. These are local artifacts; the command does not tag, push, publish to PyPI, create a GitHub release or deploy a website. Website archives contain `index.html` at the root and can be served by an ordinary static host. Install a built wheel with `python -m pip install path/to/enslop-1.0.0-py3-none-any.whl`.

GitHub Actions runs checks on Windows/Linux with Python 3.11/3.13. The Linux 3.11 job uploads the release bundle as a workflow artifact. Source-workflow fixtures cover HTML, React TSX, Vue SFC, Svelte and Astro; they test scanning/planning/reporting, not compilation or rendered behavior of those frameworks.

Before publishing 1.0, review the complete diff and changelog, inspect the demo on desktop/mobile and with keyboard/reduced motion, review the measured example reports, and verify fresh-install workflows. Keep any unperformed rendered checks visible. Choose the hosting destination and package/release publication separately; this repository does not assume ownership of a PyPI name or a live demo domain.

## Showcase 1.1 release notes

The website is now a Vite/React static bundle. Install Node dependencies with `cd website && npm install && cd ..` before running `python scripts/build_showcase.py` or `python scripts/package_release.py`. The release packager calls the Python showcase builder, which invokes Vite and bundles both the interactive application and the historical source-evidence archive. The website's frontend version is 1.1.0, while the Python CLI/skill contracts retain 1.0.0 and earlier compatibility versions. Do not promote archived HTML/CSS scores to measurements of the new React previews.

Browser-level Playwright checks run only in the Ubuntu/Python 3.11 CI job to avoid repeating Chromium installation across the full matrix. A public demo still requires deployment; the repository does not claim a hosted URL.

# Contribute to Enterprise-Grade Gradient Engineering

Enslop is serious about the implementation and unserious about the aesthetic. Contributions should make a recognizable parody while preserving a usable application.

## Submit a community preset

1. Copy [paperclip-productivity.json](presets/paperclip-productivity.json) to a new file in `presets/`, with a matching unique kebab-case ID. The shipped example is maintained by this project; it is not a claim of external adoption.
2. Define a coherent visual direction, copy voice and motion style. Select existing rule IDs from [the catalog](spec/slop-catalog.json), ordered by priority. Follow the [preset contract](spec/community-presets.md).
3. Validate with `python skills/enslop-max/scripts/enslop.py validate-preset presets/your-id.json`. Unknown fields, rule IDs, duplicate keys and built-in ID collisions fail.
4. Exercise it on a small app with `--preset-file`. Include before/after source or images, the configuration, selected rule outcomes and actual checks in your pull request. Clearly identify demo-only content and checks not run.
5. Run repository validation and relevant tests. Submit the preset and evidence through a normal pull request.

Presets are local JSON, never executable hooks or auto-downloaded dependencies. Reuse the existing intensity budgets. Do not invent customer logos, AI features, testimonials, integrations or performance claims to fill an archetype. Motion must honor reduced-motion preferences; functional copy stays literal. Review submissions for these properties as well as schema validity.

Built-in archetypes stay in `spec/slop-catalog.json`; external presets do not replace their IDs. New rules or scoring changes need their own design and tests, rather than being smuggled into a preset. Custom weighting, mixed-archetype composition and a remote registry are outside the 1.0 contract.

## Work on the framework

Runtime code is shared by the Python package and standalone Max skill in `skills/enslop-max/scripts/`. Keep it standard-library-only. The other skills remain usable without that runtime. Shared documents and the preset example are copied into every skill with `python scripts/sync_spec.py`; commit the generated copies alongside their sources.

```bash
python scripts/sync_spec.py
python scripts/validate_skills.py
python -m unittest discover -s tests -v
node --test tests/test_website.mjs
node --check website/app.mjs
python -m pip install "setuptools>=68" wheel
python scripts/check_cli_distribution.py
```

The [showcase guide](docs/SHOWCASE.md) explains prepared examples and evidence. If you change their sources or generation, run `python scripts/build_showcase.py --sync-examples` and commit the updated archives. `--check` detects drift without writing.

Tests verify deterministic behavior and source contracts. A passing regex detector is not proof of appearance or accessibility; a successful fixture workflow is not a compiled React/Vue/Svelte compatibility test. Record rendered checks and project-specific test output separately.

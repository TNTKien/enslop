# The Certified Slop laboratory

The website is buildless HTML/CSS/JavaScript under `website/`. A standard-library Python builder assembles it with prepared examples and measured reports; no provider SDK, account, tracking or user-code upload is involved.

```bash
python scripts/build_showcase.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist/site
```

Open `http://localhost:8000`. Serve the built folder over HTTP, because the selector loads `gallery.json`; opening the source HTML directly is not supported. The static output can be hosted at a domain root or a subpath. All gallery assets use relative URLs. Building does not deploy it or change hosting settings.

## What the gallery shows

Three specimens are checked in under `examples/before-after/`:

- **Landing / Margin:** a local notebook with the same save behavior before and after.
- **Dashboard / Queue:** three illustrative tasks, with counts derived from actual checkbox state.
- **Copy-only / Margin:** just the heading and introductory sentence change; styles and functional markup remain identical.

The builder prepares each specimen for all five built-in archetypes at three intensity levels. Selections swap to those existing files; there is no live AI transformation. Styling treatments are selected from each engine plan, so page applicability, module scope and intensity budgets still constrain the examples. Some planned motion treatments are skipped; outcomes state that explicitly. Small examples may fall short of full-screen intensity targets.

Each variant includes before/after source, configuration, plan, reviewer-result record, JSON/Markdown report and SVG badge. Scores and hashes are computed from the exact published source. The builder verifies unchanged executable scripts, identical functional markup except the two presentation strings, and unchanged styles for copy-only. Node tests exercise note storage/fallback/text rendering and dashboard count logic with small DOM doubles.

These are source checks, not rendered browser tests. The reports retain `not-run` for journeys, responsive layout and accessibility, and quality status `incomplete`. No screenshot, independent certification, or cross-browser pass is fabricated. Iframes are sandboxed with scripts allowed but an opaque origin, so notebook storage can fall back to memory; opening a demo separately permits normal origin storage when available.

## Reproduce an example

See [the example instructions](../examples/before-after/README.md). Published plans replace a machine-specific target with `$EXAMPLE_APP` and recompute their digest. They are inspectable archives, not plans you should feed to `apply` on another path. Generate a new plan in your own workspace.

After editing prepared source or the builder:

```bash
python scripts/build_showcase.py --sync-examples
python scripts/build_showcase.py --check
python -m unittest discover -s tests -p test_showcase.py -v
node --test tests/test_website.mjs
python scripts/build_showcase.py
```

Before publicly releasing a visually reviewed gallery, exercise the built website on desktop/mobile, use selectors and links with the keyboard, test the notebook/checklist, inspect narrow widths and enlarged text, and check reduced motion. Record only what was actually reviewed; updating reviewer claims requires new results tied to the corresponding snapshots.

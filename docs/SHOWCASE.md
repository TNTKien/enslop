# The Slop Laboratory (interactive showcase 1.1)

The live showcase is now a React + TypeScript application built with Vite. It uses Tailwind CSS v4 for lightweight layout utilities, five deliberately separate CSS Modules for archetype identity, and Motion for optional entrance effects. All frontend controls and specimens run locally in the browser; no account, AI vendor, API key, remote processing or code upload is required.

## Develop

Requirements: Node.js compatible with Vite 7 (Node 22.20+ recommended) and npm.

```bash
cd website
npm install
npm run dev
```

## Build the standalone, static deployment

```bash
npm install --prefix website
python scripts/build_showcase.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist/site
```

Open http://localhost:8000. The Python build script invokes the Vite build and packages the legacy source-archive alongside it. To deploy only the interactive React frontend, run `npm run build --prefix website` and publish `website/dist`; Vite uses relative asset URLs so it can be hosted at a domain root or a subpath. For GitHub Pages, Vercel and Netlify, publish the generated static directory and configure static fallback only if adding path-based routing (the current application only uses query parameters).

## Why the new archetypes are deliberately different

| Archetype | Dedicated composition | Intensity 1 → 3 |
| --- | --- | --- |
| Purple SaaS Syndrome | Centered marketing hero, pill CTA, bento content | One work card → supporting card → additional ridiculous feature strip |
| Glassmorphism Overdose | Dark translucent window stack | A single pane → left glass rail → extra translucent insight pane |
| Everything Is an Insight | Dashboard console with sidebar, KPIs and chart | Compact overview → metric tiles and ring → extra KPIs and faux insight decorations |
| The Future Has a Gradient | Orbital/space stage with asymmetrical hero | Plain cosmic hero → decorative orbit → more satellites and ambient motion |
| Enterprise-Grade Sameness | White corporate console, structured admin chrome | Main workspace → sidebar and summaries → information-dense ribbon and uniform widgets |

All specimens share a single state model across before/after previews: notes can be added, tasks checked and copy disclosures opened. No invented AI capability, fake engagement metric or synthetic testimonials are added. Decorative displays are labeled as such; task counts reflect real interaction state. Reduced-motion preferences turn off optional animation.

## Source-scoring integrity

The 45 v1.0 source examples under `examples/before-after/` still have their reproducible static-source reports and SVG badges. They remain packaged under `dist/site/gallery/` for backward compatibility with the Python reporting tests. **These are legacy HTML/CSS specimens and are not the same source as the new React components.** The React laboratory deliberately does not attach the legacy scores to its new previews. Future visual/source scoring of React variants must use deterministic variant-specific snapshots (e.g. serialized DOM and corresponding styles) and distinguish DOM-derived scores from real source-code scans.

## Checks

```bash
npm install --prefix website
npm run build --prefix website
node --test tests/test_website.mjs
cd website && npx playwright install chromium && npm run test:e2e
```

Playwright runs real Chromium interaction, narrow-viewport, keyboard, reduced-motion and screenshot-differentiation tests. Screenshot-differentiation checks that archetypes and levels produce visibly different pixels; it is **not** a golden-baseline visual regression suite until stable screenshot baselines are reviewed and checked in. Keep this distinction explicit.

CI tests the React build and archived evidence alongside the unchanged Python CLI and skill distribution. See `docs/RELEASING.md` for release packaging.

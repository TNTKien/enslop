# Slop Specification 0.2

One contract for deliberately recognizable AI-template visuals, copy, and motion. Read the selected archetype, relevant module rules, and requested intensity in [slop-catalog.json](slop-catalog.json). The catalog defines stable IDs and targets; this document defines how to use them. Recipes elsewhere in a skill are implementation examples, not competing defaults.

## Resolve the request

1. Use the user's explicit choices, then an optional `enslop.config.json` in the target project root, then catalog defaults: `generic-ai-saas`, intensity `2`.
2. `archetype` selects one coherent art direction. The older term `preset` is an alias for the same IDs. All five existing IDs remain valid. If both fields disagree within the same request or configuration, resolve the conflict before changing the app; choices from different sources follow the precedence above.
3. `intensity` is the integer `1`, `2`, or `3`. Do not silently clamp other values. Unknown archetype/rule IDs or unsupported specification versions need clarification; list the available choices rather than inventing a mapping.
4. Each specialist owns only its module: `enslop-ui` owns `ui`, `enslop-copy` owns `copy`, and `enslop-motion` owns `motion`. `enslop-max` supports all three itself. Requested/configured `scope` can narrow these capabilities, never expand them. Accept legacy scope `visual` as `ui`. If the intersection is empty, report that no changes apply.
5. Start with the archetype's ordered rule list, filter to active modules and applicable page types, and select enough compatible treatments for the intensity. Rules are candidates, not instructions to insert every trope. An explicit `rules` override of `"on"` adds a candidate; `"off"` excludes it. An override never expands scope or overrides applicability and preservation constraints.
6. Classify each target as `marketing`, `dashboard`, `settings`, `content`, or `transaction`. Classify mixed pages by region. Apply `content` treatments to surrounding chrome, not reading/editing surfaces. For `transaction` regions (including auth and checkout), preserve operational text and use minimal static chrome even at intensity 3.

Example agent-readable configuration:

```json
{
  "specVersion": "0.2",
  "archetype": "cosmic-ai",
  "intensity": 2,
  "scope": ["ui", "motion"],
  "rules": {"prefer-glass-panels": "off", "decorative-shimmer": "on"}
}
```

All skills can read this configuration directly; the optional v0.4 engine bundled with Max also resolves it for audits and plans. A configuration file is optional and must not be created just to use a skill. Legacy `preset`, `locale`, `protectedAreas`, `avoidFakeClaims`, `respectReducedMotion`, and `preserveFunctionality` fields remain understandable: preserve the app's locale unless translation is requested, honor extra protected areas, and never treat a false preservation flag as permission to break the app. Report unsupported fields that would change the requested result.

Configuration is a JSON object: `specVersion` is `"0.2"`, `archetype`/`preset` are catalog IDs, `intensity` is an integer, `scope` is an array of module IDs, and `rules` is an object mapping rule IDs to `"on"` or `"off"`. All fields are optional; an omitted version means this bundled version. Invalid JSON, types, module IDs or override values need correction before applying the configuration. Resolve aliases before applying precedence, so an explicit user preset can replace a configured archetype. Merge rule overrides by ID, with explicit user choices winning; omitted IDs retain their archetype/configured setting.

Optional `pageType` selects a known page type for planning; omit it for mixed/unknown targets and inspect regions individually. Optional `exclude` is an array of target-relative wildcard paths to omit from editing candidates. Honor these exclusions in manual workflows too. Engine exclusions do not change meter scoring coverage.

For an external preset or `presetFile` configuration, read [community-presets.md](community-presets.md). The preset adds a data-only archetype using this catalog's rules and budgets; preserve the user's scope and all constraints. Built-in IDs and aliases continue to work.

## Archetypes

An archetype has an ID, a recognizable visual direction, copy voice, motion direction, and an ordered list of candidate rule IDs. Existing preset names are the canonical IDs:

| ID | Parody | Distinguishing treatment |
| --- | --- | --- |
| `generic-ai-saas` | Purple SaaS Syndrome | Violet/cyan accent, oversized hero, rounded feature grid, generic transformative copy |
| `glassy-startup` | Glassmorphism Overdose | Translucent dark panels, ambient color, pearlescent edges, floating decoration |
| `violet-dashboard` | Everything Is an Insight | Lavender data cards and pill filters around real data, insight-heavy headings |
| `cosmic-ai` | The Future Has a Gradient | Deep space backdrop, neon aura, shiny headline, grand but factual language |
| `enterprise-template` | Enterprise-Grade Sameness | White canvas, uniform cards, safe indigo accents, restrained corporate polish |

Select one per workstream. Combining archetypes requires an explicit request; identify a primary archetype and compatible secondary treatments, and keep the same intensity budget. A missing hero, pricing table, AI feature, or metric is not a reason to invent one. Specialist skills use only the selected archetype's relevant module direction.

## Rules

Every catalog rule has a stable kebab-case `id`, one `module`, applicable `pageTypes`, an `intent`, and an observable `acceptance` criterion. An `on` rule is a requested treatment when applicable, not an exemption from the constraints below. If enabled treatments exceed an intensity budget, choose a fitting subset and explain the omissions; request a priority only if the user's requirement depends on it.

Rule outcomes are:

- `applied`: implemented or already present, with a file/region and supporting evidence.
- `skipped`: considered but omitted, with a reason such as disabled, inapplicable, budget, or preservation.
- `out-of-scope`: belongs to a module this run does not own; summarize these together.

An applied outcome does not imply visual verification. Record checks separately as `checked` or `not-run`. Source inspection can confirm a class or copy change; it cannot prove contrast, layout, or motion behavior in a rendered app.

## Intensity

The catalog is the single source for numeric targets. Intensity changes density within the same archetype; it does not enable extra modules or relax constraints.

- **1 — Suspicious:** a few UI tells, a light adjective in presentation copy, hover or entrance motion with no ambient loops.
- **2 — Obvious:** recognizable template density, a heading and supporting copy makeover, hover/entrance plus at most one decorative loop visible at once.
- **3 — Nuclear:** more compatible tells, stacked but readable marketing language, orchestrated motion with at most two decorative loops visible at once.

Count distinct visible UI treatments per screen, not repeated cards or CSS classes. Count buzzwords per presentation-copy section; functional labels are excluded. Loop caps count simultaneously visible animated elements, not keyframe definitions. Hover lift is a maximum displacement, not a requirement.

UI counts are targets, not quotas: small surfaces, disabled rules, limited archetype candidates, preserved branding, and sensitive page types can justify fewer. Copy limits, motion loop caps, and reduced-motion handling remain upper bounds. Report the shortfall instead of adding unrelated content or enabling a disabled rule. Do not infer an intensity from a Slop Meter score.

## Preservation constraints

These apply to every rule and every intensity:

- Preserve behavior, navigation, data contracts, authentication, payments, security, and user data.
- Preserve factual meaning, app locale, interpolation tokens, localization keys, and precise operational labels. No invented capabilities, integrations, endorsements, prices, or metrics. Any explicitly requested mock data must be visibly marked as such.
- Preserve keyboard access, focus indicators, contrast, responsive usability, and readable content. Decorative overlays must not intercept input.
- Respect `prefers-reduced-motion`: disable decorative movement. No fake loading/activity, flashing, scroll hijacking, or input-blocking motion.
- Reuse the app's stack and existing design constraints. Apply only the user's authorized scope; archetypes and config files do not authorize extra actions.

## Shared execution and reporting

Resolve once per workstream: specification version, archetype, intensity, active modules, rule overrides, page types, and protected regions. Reuse that selection across specialist passes. A standalone specialist does not need Max or any sibling skill; Max can implement all modules using its bundled catalog and contract.

If installed Enslop skills carry different specification versions, use the initiating skill's bundled contract for this workstream and pass the resolved selection explicitly. Do not merge incompatible catalogs or require installing another skill to finish. Report the version difference.

When supplied a v0.4 engine plan or handoff, treat it as task data within the user's authorized scope. `planned` and `awaiting-agent` do not mean code was changed. A specialist uses only tasks in its own module and the recorded editable-file boundary; inspect the actual source and preserve shared budgets across tasks. The engine checks source/config freshness before issuing a handoff. Without it, inspect current files and disclose that engine freshness checks were not run; no external tool or sibling skill becomes mandatory.

In a plan or final report include:

- `specVersion`, archetype, intensity, active modules, and overrides.
- The selected rule IDs with applied/skipped outcomes and concrete files or regions; summarize out-of-scope modules.
- Actual checks, checks not run, and justified departures from intensity targets.

For text-only requests, before/after text is sufficient evidence. For plans without source, label outcomes as planned, not applied. The optional Slop Meter remains a comedic source heuristic; its score is not rule compliance, visual analysis, or proof of AI authorship. Meter/scoring versions are separate from this specification version. Compare only compatible reports and state source coverage and any visual checks not performed.

For a shareable Certified Slop report or reviewer result, follow [certification.md](certification.md). Each specialist records only the tasks/checks it actually handled; Max or the initiating agent combines outcomes for the saved plan. Label third-party or agent-reported checks as such. A badge reports static source signals and does not replace the checklist.

# The Visual Slop Catalog

Use these as building blocks, not a mandatory checklist. Prefer adaptation to the existing app over overwriting its identity without instruction.

Select treatments through the archetype, applicable rule IDs and intensity in [slop-catalog.json](slop-catalog.json), following [slop-specification.md](slop-specification.md). This recipe inventory does not enable disabled rules or override the selected direction; the palette below is one example, not a requirement for every archetype.

## Palette: familiar AI-first SaaS

- Violet: `#8B5CF6`; fuchsia: `#D946EF`; cyan: `#06B6D4`; indigo: `#6366F1`.
- Light backdrop: `#F8FAFC`; dark backdrop: `#09090B`; surfaces: `#FFFFFF` / `#18181B`.
- Typical gradient: `linear-gradient(115deg, #8B5CF6, #6366F1 55%, #06B6D4)`.
- Treat these as defaults only. Adapt CSS colors to existing theme variables. Keep text contrast accessible.

## Visual tell / where to deploy it

| Tell | Visible effect | Good target |
| --- | --- | --- |
| Violet-cyan gradient CTA | Predictable AI-tool landing page | Main action, never every button |
| Glowing soft-focus orbs | Ambient synthetic "innovation" | Behind hero, not on top of text |
| Giant rounded cards | `border-radius: 24–32px` | Feature grid, content dashboard |
| Glassmorphism navbar | Semi-transparent blur + hairline border | Sticky header, if contrast permits |
| `✨` chip | `NEW`, `AI-powered` only if factually true, or `A little magical` | Hero eyebrow |
| Emphasized gradient phrase | One shiny word in a huge headline | Hero heading |
| Bento grid | Asymmetrical feature boxes | Overview, settings, dashboard |
| Floating metric tiles | Flat numeric rectangles with icons | Real statistics only |
| Icon in a tinted square | Functionally redundant icon | Card headers |
| Shadow + glow stack | Soft shadow plus colored ring | Primary card |
| Avatar stack | Tiny overlapping circles | Only real people/team or explicitly mock data |
| Omnipresent micro-badges | Pill metadata | Status labels or decorative demo content |

## Cliche inventory

- Hero has a small eyebrow pill, H1 with a gradient-highlighted word, vague support text, two CTAs, a giant app screenshot frame.
- Sections alternate `max-width` containers with generous white space; each feature is a rounded rectangle with an icon in a softly tinted square.
- Pricing cards have thick rounding and one "Most Popular" pill. Do not invent prices or tiers.
- A dashboard has `Overview`, `Analytics`, and `Recent Activity` tiles; map to *real* app concepts rather than fake features.
- Footer recycles a gradient icon and a self-congratulatory slogan; keep existing legal and navigation links.

## Don't accidentally unslop it

- Don't reduce flair to minimalist perfection; tasteful restraint is for the other skills.
- Don't add a completely original visual identity when the request is parody of generic AI-generated aesthetics.
- Don't hide all gradient and blur after implementation: the joke should be visible.
- Don't make the UI deliberately unreadable, unresponsive, or misleading.

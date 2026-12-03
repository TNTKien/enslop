export type Specimen = "notebook" | "dashboard" | "copy";
export type Archetype = "generic-ai-saas" | "glassy-startup" | "violet-dashboard" | "cosmic-ai" | "enterprise-template";
export type Intensity = 1 | 2 | 3;
export type Viewport = "desktop" | "mobile";

export const specimens: ReadonlyArray<{ id: Specimen; name: string; description: string }> = [
  { id: "notebook", name: "The Notebook", description: "Write and save notes; the same state drives both previews." },
  { id: "dashboard", name: "The Checklist", description: "Three real tasks, with counts derived from checked items." },
  { id: "copy", name: "The Copy Desk", description: "A short article with a working disclosure and unchanged facts." },
];

export const archetypes: ReadonlyArray<{ id: Archetype; name: string; alias: string; signature: string; layout: string }> = [
  { id: "generic-ai-saas", name: "Purple SaaS Syndrome", alias: "AI startup", signature: "Iridescent marketing, bento cards, endless CTAs", layout: "marketing-canvas" },
  { id: "glassy-startup", name: "Glassmorphism Overdose", alias: "Frosted OS", signature: "Layered panes, blur, translucent workspaces", layout: "glass-workspace" },
  { id: "violet-dashboard", name: "Everything Is an Insight", alias: "Insights", signature: "Sidebars, KPIs, charts and excessive analysis", layout: "analytics-console" },
  { id: "cosmic-ai", name: "The Future Has a Gradient", alias: "Cosmic", signature: "Orbital composition, neon, gigantic typography", layout: "orbital-stage" },
  { id: "enterprise-template", name: "Enterprise-Grade Sameness", alias: "Corporate", signature: "Conservative navigation, structured panels, uniform tiles", layout: "enterprise-suite" },
];

export const levels: Record<Intensity, { name: string; label: string; description: string }> = {
  1: { name: "Suspicious", label: "01 / Slightly artificial", description: "One recognizable style cue, a restrained layout and no ambient motion." },
  2: { name: "Obvious", label: "02 / Certified template", description: "More panels, more badges, an exaggerated heading and ambient effects." },
  3: { name: "Nuclear", label: "03 / Maximum slop", description: "Layered hero compositions, extra chrome and proudly unnecessary decorations." },
};

export function isArchetype(value: string | null): value is Archetype {
  return archetypes.some((item) => item.id === value);
}
export function isSpecimen(value: string | null): value is Specimen {
  return specimens.some((item) => item.id === value);
}

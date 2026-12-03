import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { test } from "node:test";

const fromWebsite = path => readFileSync(new URL(`../website/${path}`, import.meta.url), "utf8");
test("Vite entrypoint mounts a real React laboratory", () => {
  const html = fromWebsite("index.html");
  assert.match(html, /id="root"/);
  assert.match(html, /src="\/src\/main\.tsx"/);
  assert.match(fromWebsite("src/main.tsx"), /createRoot/);
});
test("five independently composed archetype branches, not a shared CSS colourway", () => {
  const source = fromWebsite("src/variants/ArchetypePreview.tsx");
  for (const name of ["marketing-canvas", "glass-workspace", "analytics-console", "orbital-stage", "enterprise-suite"]) {
    assert.match(source, new RegExp(name));
  }
  for (const folder of ["purple","glass","insight","cosmic","enterprise"]) {
    assert.ok(existsSync(new URL(`../website/src/variants/${folder}.module.css`, import.meta.url)));
  }
  assert.match(source, /intensity === 3/);
  assert.match(source, /intensity >= 2/);
});
test("both previews share actual notebook/checklist functions", () => {
  const source = fromWebsite("src/App.tsx");
  assert.match(source, /<PlainPreview/);
  assert.match(source, /<ArchetypePreview/);
  assert.match(source, /state=\{state\}/);
  assert.match(fromWebsite("src/components/Workspace.tsx"), /state\.toggleTask/);
  assert.match(fromWebsite("src/components/Workspace.tsx"), /state\.addNote/);
});
test("archive reports are explicitly not presented as measurements of React previews", () => {
  const source = fromWebsite("src/App.tsx");
  assert.match(source, /archived Slop Meter scores are intentionally not displayed/);
  assert.doesNotMatch(source, /measurement\.after/);
});

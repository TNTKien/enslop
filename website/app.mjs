import { selectVariant } from "./gallery.mjs";

const byId = id => document.getElementById(id);
const controls = ["specimen", "archetype", "intensity"].map(byId);
const names = ["Suspicious", "Obvious", "Nuclear"];

function show(data) {
  const intensity = Number(byId("intensity").value);
  const { specimen, style, measurement, base, before } = selectVariant(data, byId("specimen").value, byId("archetype").value, intensity);
  byId("intensity-label").textContent = `0${intensity} / ${names[intensity - 1]}`;
  byId("before-frame").src = `${before}/index.html`;
  byId("before-frame").title = `Before: ${specimen.name}`;
  byId("after-frame").src = `${base}/after/index.html`;
  byId("after-frame").title = `After: ${specimen.name}, ${style.name}, intensity ${intensity}`;
  byId("after-caption").textContent = `${style.name} · Level ${intensity}`;
  byId("gallery-status").textContent = `${specimen.description} Scope: ${specimen.scope.join(", ")}. Quality review: ${measurement.quality}.`;
  for (const id of ["hero-score", "after-score"]) byId(id).textContent = String(measurement.after);
  byId("before-score").textContent = String(measurement.before);
  byId("hero-badge").src = `${base}/badge.svg`;
  byId("hero-badge").alt = `Static source score ${measurement.after}/100; rendered checks unverified`;
  const links = { "before-link": `${before}/index.html`, "after-link": `${base}/after/index.html`, "report-link": `${base}/report.md`, "json-link": `${base}/report.json`, "badge-link": `${base}/badge.svg`, "plan-link": `${base}/plan.json`, "result-link": `${base}/result.json`, "config-link": `${base}/enslop.config.json`, "before-source": `${before}/index.html`, "after-source": `${base}/after/index.html`, "css-source": `${base}/after/style.css` };
  for (const [id, path] of Object.entries(links)) byId(id).href = path;
}

controls.forEach(control => { control.disabled = true; });
try {
  const response = await fetch("./gallery.json");
  if (!response.ok) throw new Error("Could not load gallery data");
  const data = await response.json();
  show(data);
  controls.forEach(control => {
    control.disabled = false;
    control.addEventListener("change", () => show(data));
  });
} catch {
  byId("gallery-status").textContent = "The gallery data could not be loaded. Serve the built dist/site folder over HTTP; the default demo and report links remain available.";
}

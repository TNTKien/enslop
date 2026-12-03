// Pure selection logic, shared by the browser and Node regression checks.
export function selectVariant(data, caseId, archetype, intensity) {
  if (!Number.isInteger(intensity) || intensity < 1 || intensity > 3) throw new Error("Unknown intensity");
  const specimen = data.cases.find(item => item.id === caseId);
  const style = data.archetypes.find(item => item.id === archetype);
  if (!specimen || !style) throw new Error("Unknown specimen or archetype");
  const key = `${style.id}-${intensity}`;
  const measurement = specimen.variants[key];
  if (!measurement) throw new Error("This prepared variant is unavailable");
  return { specimen, style, measurement, base: `gallery/${specimen.id}/${key}`, before: `gallery/${specimen.id}/before` };
}

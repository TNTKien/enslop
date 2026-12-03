import { expect, test } from "@playwright/test";

const styles = [
  ["generic-ai-saas", "marketing-canvas"],
  ["glassy-startup", "glass-workspace"],
  ["violet-dashboard", "analytics-console"],
  ["cosmic-ai", "orbital-stage"],
  ["enterprise-template", "enterprise-suite"],
] as const;

test("all five archetypes have independent visual compositions", async ({ page }) => {
  await page.goto("/");
  const hashes = new Set<string>();
  for (const [style, layout] of styles) {
    await page.getByTestId("archetype-select").selectOption(style);
    const preview = page.getByTestId("after-preview").locator("[data-layout]");
    await expect(preview).toHaveAttribute("data-layout", layout);
    const screenshot = await preview.screenshot({ animations: "disabled" });
    hashes.add(screenshot.toString("base64"));
  }
  // Screenshot comparison is a differentiation check, not a golden-baseline visual regression.
  expect(hashes.size).toBe(5);
});

test("intensity changes real content and ornamental density", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("archetype-select").selectOption("cosmic-ai");
  await page.getByTestId("level-1").click();
  const preview = page.getByTestId("after-preview");
  await expect(preview.locator("[data-layout]")).toHaveAttribute("data-level", "1");
  const mild = await preview.screenshot({ animations: "disabled" });
  const mildCount = await preview.locator("[data-slop-decoration]").count();
  await page.getByTestId("level-3").click();
  await expect(preview.locator("[data-layout]")).toHaveAttribute("data-level", "3");
  const nuclear = await preview.screenshot({ animations: "disabled" });
  const nuclearCount = await preview.locator("[data-slop-decoration]").count();
  expect(nuclearCount).toBeGreaterThan(mildCount);
  expect(nuclear.equals(mild)).toBe(false);
});

test("notes and tasks work and share state with the baseline", async ({ page }) => {
  await page.goto("/");
  const before = page.getByTestId("before-preview");
  const after = page.getByTestId("after-preview");
  await after.getByLabel("Write a note").fill("A real note from the future");
  await after.getByRole("button", { name: "Save" }).click();
  await expect(before.getByText("A real note from the future")).toBeVisible();
  await page.getByTestId("specimen-select").selectOption("dashboard");
  const task = after.getByRole("checkbox", { name: "Draft the interface" });
  await expect(task).not.toBeChecked();
  await task.check();
  await expect(before.getByRole("checkbox", { name: "Draft the interface" })).toBeChecked();
  await expect(after.getByTestId("completion-count")).toHaveText("2/3 done");
  await page.getByTestId("archetype-select").selectOption("enterprise-template");
  await expect(after.getByTestId("completion-count")).toHaveText("2/3 done");
});

test("narrow viewport stays within the document and allows editing", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto("/");
  await page.getByTestId("viewport-mobile").click();
  await page.getByTestId("archetype-select").selectOption("glassy-startup");
  await expect(page.getByTestId("after-preview").locator('[data-layout="glass-workspace"]')).toBeVisible();
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
  expect(overflow).toBeLessThanOrEqual(1);
  await page.getByTestId("after-preview").getByLabel("Write a note").fill("Mobile note");
  await page.getByTestId("after-preview").getByRole("button", { name: "Save" }).click();
  await expect(page.getByTestId("before-preview").getByText("Mobile note")).toBeVisible();
});

test("reduced motion disables decorative looping effects", async ({ page }) => {
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.goto("/");
  await page.getByTestId("level-3").click();
  await page.getByTestId("archetype-select").selectOption("cosmic-ai");
  const ring = page.locator('[data-layout="orbital-stage"] [class*="orbitOuter"]');
  await expect(ring).toBeVisible();
  const duration = await ring.evaluate((node) => getComputedStyle(node).animationDuration);
  expect(duration).not.toContain("16s");
});

test("controls are keyboard reachable and expose selected states", async ({ page }) => {
  await page.goto("/");
  await page.getByTestId("level-1").focus();
  await page.keyboard.press("Enter");
  await expect(page.getByTestId("level-1")).toHaveAttribute("aria-pressed", "true");
  await page.getByTestId("viewport-mobile").click();
  await expect(page.getByTestId("viewport-mobile")).toHaveAttribute("aria-pressed", "true");
});

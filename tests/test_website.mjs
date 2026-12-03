import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import vm from "node:vm";
import { selectVariant } from "../website/gallery.mjs";

const source = name => readFileSync(new URL(`../examples/before-after/${name}/before/app.js`, import.meta.url), "utf8");

test("gallery selection keeps source/report paths and measurements paired", () => {
  const data = { archetypes: [{ id: "cosmic-ai", name: "Cosmic" }], cases: [{ id: "landing", variants: { "cosmic-ai-2": { after: 27.5 } } }] };
  const selected = selectVariant(data, "landing", "cosmic-ai", 2);
  assert.equal(selected.base, "gallery/landing/cosmic-ai-2");
  assert.equal(selected.before, "gallery/landing/before");
  assert.equal(selected.measurement.after, 27.5);
  for (const level of [0, 4, 1.5, "2"]) assert.throws(() => selectVariant(data, "landing", "cosmic-ai", level));
  assert.throws(() => selectVariant(data, "../escape", "cosmic-ai", 2));
  assert.throws(() => selectVariant(data, "landing", "missing", 2));
  assert.throws(() => selectVariant(data, "landing", "cosmic-ai", 1));
});

test("website controls update the displayed demo and its matching report; failed loads retain fallback links", async () => {
  const html = readFileSync(new URL("../website/index.html", import.meta.url), "utf8");
  const elements = new Map([...html.matchAll(/\bid="([^"]+)"/g)].map(([, id]) => [id, {
    value: "", textContent: "", href: "", src: "", disabled: false,
    addEventListener(type, callback) { this[type] = callback; }
  }]));
  elements.get("specimen").value = "landing";
  elements.get("archetype").value = "cosmic-ai";
  elements.get("intensity").value = "2";
  const data = { archetypes: [{ id: "cosmic-ai", name: "Cosmic" }], cases: [{ id: "landing", name: "Notebook", description: "Prepared example", scope: ["ui"], variants: {
    "cosmic-ai-2": { before: 1, after: 20, quality: "incomplete" },
    "cosmic-ai-3": { before: 1, after: 30, quality: "incomplete" }
  } }] };
  const oldDocument = globalThis.document, oldFetch = globalThis.fetch;
  try {
    globalThis.document = { getElementById: id => elements.get(id) };
    globalThis.fetch = async () => ({ ok: true, json: async () => data });
    await import("../website/app.mjs?success");
    assert.equal(elements.get("after-score").textContent, "20");
    assert.equal(elements.get("intensity").disabled, false);
    elements.get("intensity").value = "3";
    elements.get("intensity").change();
    assert.equal(elements.get("after-score").textContent, "30");
    assert.equal(elements.get("after-frame").src, "gallery/landing/cosmic-ai-3/after/index.html");
    assert.equal(elements.get("report-link").href, "gallery/landing/cosmic-ai-3/report.md");
    assert.equal(elements.get("hero-badge").src, "gallery/landing/cosmic-ai-3/badge.svg");
    const fallback = elements.get("report-link").href;
    globalThis.fetch = async () => ({ ok: false });
    await import("../website/app.mjs?failure");
    assert.equal(elements.get("intensity").disabled, true);
    assert.equal(elements.get("report-link").href, fallback);
    assert.match(elements.get("gallery-status").textContent, /could not be loaded/);
  } finally {
    globalThis.document = oldDocument;
    globalThis.fetch = oldFetch;
  }
});

function notebook(storage) {
  let submit;
  const list = { children: [], replaceChildren(...children) { this.children = children; } };
  const input = { value: "", focused: false, focus() { this.focused = true; } };
  const status = { textContent: "" };
  const nodes = { "#notes": list, "#note": input, "#status": status, form: { addEventListener(type, callback) { submit = callback; } } };
  vm.runInNewContext(source("landing"), { localStorage: storage, document: { querySelector: selector => nodes[selector], createElement: () => ({ textContent: "" }) } });
  return { list, input, status, save(value) { input.value = value; submit({ preventDefault() {} }); } };
}

test("notebook preserves labels/data, renders user text literally and bounds storage", () => {
  let saved = JSON.stringify(["existing note", 123]);
  const app = notebook({ getItem: () => saved, setItem(key, value) { saved = value; } });
  assert.equal(app.list.children[0].textContent, "existing note");
  app.save("   ");
  assert.equal(app.list.children.length, 1);
  app.save('<img src=x onerror="alert(1)">');
  assert.equal(app.list.children[1].textContent, '<img src=x onerror="alert(1)">');
  assert.equal(app.input.value, "");
  assert.equal(app.input.focused, true);
  assert.match(app.status.textContent, /saved on this device/);
  for (let index = 0; index < 40; index++) app.save(`note ${index}`);
  assert.equal(app.list.children.length, 30);
  assert.equal(JSON.parse(saved).length, 30);
});

test("notebook still works when local storage is denied or malformed", () => {
  const denied = notebook({ getItem() { throw Error("denied"); }, setItem() { throw Error("denied"); } });
  denied.save("memory note");
  assert.equal(denied.list.children[0].textContent, "memory note");
  assert.match(denied.status.textContent, /Storage is unavailable/);
  const malformed = notebook({ getItem: () => "{broken", setItem() {} });
  malformed.save("recovered");
  assert.equal(malformed.list.children[0].textContent, "recovered");
});

test("dashboard count follows the actual sample checkboxes in both directions", () => {
  const boxes = Array.from({ length: 3 }, () => ({ checked: false, addEventListener(type, callback) { this.change = callback; } }));
  const count = { textContent: "" }, status = { textContent: "" };
  vm.runInNewContext(source("dashboard"), { document: { querySelectorAll: () => boxes, querySelector: selector => selector === "#count" ? count : status } });
  assert.equal(count.textContent, "0");
  boxes[0].checked = true;
  boxes[0].change();
  assert.equal(status.textContent, "1 of 3 tasks complete.");
  boxes[0].checked = false;
  boxes[0].change();
  assert.equal(count.textContent, "0");
});

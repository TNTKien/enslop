"use strict";
const key = "enslop-margin-demo-v1";
const list = document.querySelector("#notes");
const status = document.querySelector("#status");
let notes = [];
try {
  const saved = JSON.parse(localStorage.getItem(key) || "[]");
  if (Array.isArray(saved)) notes = saved.filter(value => typeof value === "string").slice(-30);
} catch { status.textContent = "Storage is unavailable. Notes will last for this visit."; }
function render() {
  list.replaceChildren(...notes.map(note => {
    const item = document.createElement("li");
    item.textContent = note;
    return item;
  }));
}
render();
document.querySelector("form").addEventListener("submit", event => {
  event.preventDefault();
  const input = document.querySelector("#note");
  const note = input.value.trim();
  if (!note) { input.focus(); return; }
  notes = [...notes, note].slice(-30);
  render();
  input.value = "";
  try {
    localStorage.setItem(key, JSON.stringify(notes));
    status.textContent = "Note saved on this device.";
  } catch { status.textContent = "Note added for this visit. Storage is unavailable."; }
  input.focus();
});

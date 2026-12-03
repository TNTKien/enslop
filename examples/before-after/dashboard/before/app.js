"use strict";
const boxes = [...document.querySelectorAll('input[type="checkbox"]')];
function update() {
  const count = boxes.filter(box => box.checked).length;
  document.querySelector("#count").textContent = String(count);
  document.querySelector("#status").textContent = `${count} of ${boxes.length} tasks complete.`;
}
boxes.forEach(box => box.addEventListener("change", update));
update();

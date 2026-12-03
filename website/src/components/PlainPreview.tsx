import type { Specimen } from "../model";
import type { SpecimenState } from "../hooks/useSpecimenState";
import { Workspace } from "./Workspace";
export function PlainPreview({ specimen, state }: { specimen: Specimen; state: SpecimenState }) {
  return (
    <div className="plain-preview" data-testid="before-preview">
      <header className="plain-header"><span className="plain-logo">◫</span><span>Ordinary App</span><span className="plain-status">LOCAL</span></header>
      <div className="plain-description">
        <span>BEFORE / FUNCTIONAL BASELINE</span>
        <h2>{specimen === "notebook" ? "A place for your notes." : specimen === "dashboard" ? "Your project at a glance." : "A small copy example."}</h2>
        <p>{specimen === "notebook" ? "Write a thought. Keep it here. Find it when you need it." : specimen === "dashboard" ? "A small checklist. Updates last for this visit." : "Straightforward words. No magic required."}</p>
      </div>
      <Workspace specimen={specimen} state={state} />
      <footer className="plain-footer">A working app, with zero unnecessary sparkle.</footer>
    </div>
  );
}

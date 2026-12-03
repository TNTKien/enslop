import { useId } from "react";
import type { FormEvent } from "react";
import type { Specimen } from "../model";
import type { SpecimenState } from "../hooks/useSpecimenState";

type Props = { specimen: Specimen; state: SpecimenState };

export function Workspace({ specimen, state }: Props) {
  const inputId = useId();
  if (specimen === "notebook") {
    function submit(event: FormEvent<HTMLFormElement>) {
      event.preventDefault();
      state.addNote();
    }
    return (
      <section className="workbench" aria-label="Notebook workspace" data-testid="functional-notebook">
        <div className="workbench-heading">
          <div><span className="workbench-kicker">MY WORKSPACE</span><h3>Notes</h3></div>
          <span className="workbench-count">{state.notes.length} saved</span>
        </div>
        <form onSubmit={submit} className="workbench-form">
          <label htmlFor={inputId}>Write a note</label>
          <div className="workbench-inputline">
            <input id={inputId} name="note" value={state.draft} onChange={(e) => state.setDraft(e.target.value)}
              placeholder="A thought worth keeping..." maxLength={200} />
            <button type="submit" disabled={!state.draft.trim()}>Save</button>
          </div>
        </form>
        <ul className="workbench-list" aria-label="Saved notes">
          {state.notes.map((note, index) => <li key={index}><span className="workbench-index">{String(index + 1).padStart(2, "0")}</span>{note}</li>)}
        </ul>
      </section>
    );
  }
  if (specimen === "dashboard") {
    return (
      <section className="workbench" aria-label="Task workspace" data-testid="functional-dashboard">
        <div className="workbench-heading">
          <div><span className="workbench-kicker">TODAY'S WORK</span><h3>Project checklist</h3></div>
          <span className="workbench-count" data-testid="completion-count">{state.completed}/{state.tasks.length} done</span>
        </div>
        <div className="workbench-meter" role="progressbar" aria-label="Task completion" aria-valuemin={0} aria-valuemax={state.tasks.length} aria-valuenow={state.completed}>
          <div style={{ width: `${(state.completed / state.tasks.length) * 100}%` }} />
        </div>
        <ul className="workbench-tasks">
          {state.tasks.map((task) => (
            <li key={task.id}><label><input type="checkbox" checked={task.complete} onChange={() => state.toggleTask(task.id)} />
              <span className={task.complete ? "done" : ""}>{task.title}</span></label></li>
          ))}
        </ul>
      </section>
    );
  }
  return (
    <section className="workbench" aria-label="Editorial workspace" data-testid="functional-copy">
      <div className="workbench-heading"><div><span className="workbench-kicker">EDITOR'S DESK</span><h3>The small print matters.</h3></div><span className="workbench-count">3 min read</span></div>
      <p className="workbench-paragraph">This is a tiny reading example. Every variation keeps the same article, link and disclosure. Only the surrounding presentation is intentionally inflated.</p>
      <details className="workbench-details">
        <summary>Read the editing note</summary>
        <p>Clarity, accuracy and useful buttons survive even the most enthusiastic design makeover.</p>
      </details>
    </section>
  );
}

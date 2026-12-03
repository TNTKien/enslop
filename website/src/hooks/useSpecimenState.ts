import { useState } from "react";

export type Task = { id: number; title: string; complete: boolean };
export type SpecimenState = {
  draft: string;
  setDraft: (value: string) => void;
  notes: string[];
  addNote: () => void;
  tasks: Task[];
  toggleTask: (id: number) => void;
  completed: number;
};

export function useSpecimenState(): SpecimenState {
  const [draft, setDraft] = useState("");
  const [notes, setNotes] = useState<string[]>(["Remember to keep it simple."]);
  const [tasks, setTasks] = useState<Task[]>([
    { id: 1, title: "Review the outline", complete: true },
    { id: 2, title: "Draft the interface", complete: false },
    { id: 3, title: "Share the update", complete: false },
  ]);
  const addNote = () => {
    const text = draft.trim();
    if (text) {
      setNotes((items) => [...items, text]);
      setDraft("");
    }
  };
  const toggleTask = (id: number) => {
    setTasks((items) => items.map((item) => item.id === id ? { ...item, complete: !item.complete } : item));
  };
  return { draft, setDraft, notes, addNote, tasks, toggleTask, completed: tasks.filter((task) => task.complete).length };
}

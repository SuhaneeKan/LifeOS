export interface Task {
  id: number;

  title: string;

  description: string;

  priority: "High" | "Medium" | "Low";

  category: string;

  due_date: string | null;

  due_time: string | null;

  estimated_duration: number | null;

  reminder_before: number | null;

  recurrence: string | null;

  location: string | null;

  notes: string | null;

  status: "To Do" | "Doing" | "Done";

  created_at: string;

  updated_at: string;
}
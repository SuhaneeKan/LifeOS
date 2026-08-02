import { api } from "@/services/api/client";
import type { Task } from "../types/task";


export const TaskAPI = {
  async getAll(): Promise<Task[]> {
    const res = await api.get("/tasks");
    return res.data;
  },

  async getToday(): Promise<Task[]> {
    const res = await api.get("/tasks/today");
    return res.data;
  },

  async getTomorrow(): Promise<Task[]> {
    const res = await api.get("/tasks/tomorrow");
    return res.data;
  },

  async getPending(): Promise<Task[]> {
    const res = await api.get("/tasks/pending");
    return res.data;
  },

  async getById(id: number): Promise<Task> {
    const res = await api.get(`/tasks/${id}`);
    return res.data;
  },

  async update(id: number, task: Partial<Task>): Promise<Task> {
    const res = await api.patch(`/tasks/${id}`, task);
    return res.data;
  },
  async aiUpdate(
    currentTask: Task,
    editedTask: Task,
  ): Promise<Task> {
    const res = await api.post("/ai/update-task", {
      current_task: currentTask,
      edited_task: editedTask,
    });

    return res.data.data;
  },

  async delete(id: number): Promise<void> {
    await api.delete(`/tasks/${id}`);
  },
};
console.log("TaskAPI =", TaskAPI);
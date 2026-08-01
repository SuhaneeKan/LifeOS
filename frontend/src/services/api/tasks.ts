import { api } from "./client";

export const TaskAPI = {
  getToday() {
    return api.post("/ai/chat", {
      message: "What do I have today?"
    });
  },

  getTomorrow() {
    return api.post("/ai/chat", {
      message: "What do I have tomorrow?"
    });
  },

  getPending() {
    return api.post("/ai/chat", {
      message: "Show pending tasks"
    });
  }
};
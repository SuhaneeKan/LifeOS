import { api } from "@/services/api/client";

export const DashboardAPI = {
  async getToday() {
    const res = await api.get("/tasks/today");

    console.log("✅ Today's Tasks:", res.data);

    return res.data;
  },

  async getTomorrow() {
    const res = await api.get("/tasks/tomorrow");

    return res.data;
  },

  async getPending() {
    const res = await api.get("/tasks/pending");

    return res.data;
  },
};
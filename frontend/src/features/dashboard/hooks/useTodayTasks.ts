import { useQuery } from "@tanstack/react-query";
import { DashboardAPI } from "../services/dashboard.api";

export function useTodayTasks() {
  return useQuery({
    queryKey: ["todayTasks"],
    queryFn: async () => {
      const data = await DashboardAPI.getToday();

      console.log("🟣 React Query Data:", data);

      return data;
    },
  });
}
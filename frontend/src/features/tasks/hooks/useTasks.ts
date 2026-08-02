import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";

import { TaskAPI } from "../services/task.api";
import type { Task } from "../types/task";

export function useTodayTasks() {
  return useQuery({
    queryKey: ["todayTasks"],
    queryFn: TaskAPI.getToday,
  });
}

export function useTomorrowTasks() {
  return useQuery({
    queryKey: ["tomorrowTasks"],
    queryFn: TaskAPI.getTomorrow,
  });
}

export function usePendingTasks() {
  return useQuery({
    queryKey: ["pendingTasks"],
    queryFn: TaskAPI.getPending,
  });
}

export function useUpdateTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({
      currentTask,
      editedTask,
    }: {
      currentTask: Task;
      editedTask: Task;
    }) =>
      TaskAPI.aiUpdate(
        currentTask,
        editedTask,
      ),

    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["todayTasks"],
      });

      queryClient.invalidateQueries({
        queryKey: ["tomorrowTasks"],
      });

      queryClient.invalidateQueries({
        queryKey: ["pendingTasks"],
      });
    },
  });
}

export function useDeleteTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (id: number) => TaskAPI.delete(id),

    onSuccess: () => {
      queryClient.invalidateQueries({
        queryKey: ["todayTasks"],
      });

      queryClient.invalidateQueries({
        queryKey: ["tomorrowTasks"],
      });

      queryClient.invalidateQueries({
        queryKey: ["pendingTasks"],
      });
    },
  });
}
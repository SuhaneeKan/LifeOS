import { useState } from "react";

import AppLayout from "@/app/layouts/AppLayout";
import AICommandBar from "@/features/ai/components/AICommandBar";
import InfoCard from "@/components/dashboard/InfoCard";

import { useTodayTasks } from "@/features/tasks/hooks/useTasks";
import type { Task } from "@/features/tasks/types/task";

import TaskDetailsDrawer from "@/features/tasks/drawer/TaskDetailsDrawer";

export default function App() {
  const { data: todayTasks = [] } = useTodayTasks();

  const [selectedTask, setSelectedTask] = useState<Task | null>(null);

  return (
    <AppLayout>
      <div className="space-y-8">

        <AICommandBar />

        <InfoCard
          title="Today's Priorities"
          icon="🔥"
          tasks={todayTasks}
          onTaskClick={setSelectedTask}
        />

        <TaskDetailsDrawer
          task={selectedTask}
          open={selectedTask !== null}
          onClose={() => setSelectedTask(null)}
        />

      </div>
    </AppLayout>
  );
}